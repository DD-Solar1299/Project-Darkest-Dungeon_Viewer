"""I08 isolated disk protocol candidate, NOT a production storage adapter.

Only a newly allocated private temporary directory, one workspace, sequential
single-process writer. No caller path, original-file writes, runtime wiring,
native handle protection, cross-process lease, directory flush/power-loss
guarantee or actual approval. Faults leave evidence for read-only inspection.
"""
import os
import stat
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock
from uuid import uuid4

from dd_viewer.backend.workspace.durable_metadata import (
    MAX_ENVELOPE, encode_metadata, decode_metadata, inspect_restart,
)
from dd_viewer.shared.models.identity import require_uuid
from dd_viewer.shared.models.transaction import (
    CurrentPointer, JournalEntry, JournalState as S, CommitReceipt,
)
from dd_viewer.shared.models.workspace import WorkspaceSnapshot

_CONFIRMED = (S.COMMITTED, S.INDEX_PENDING, S.COMPLETED)
_MAX_JOURNALS = 128


class IsolatedDiskStaging:
    """Synthetic protocol harness. No production path/authority input.

    A fresh object allocates its own temp directory. Inspection rereads disk,
    never a cached pointer or receipt. Tests may simulate interruption inside
    this lifetime; an actual restart locator and durable lease remain separate.
    """

    def __init__(self):
        self._temporary = TemporaryDirectory(prefix="dd-i08-isolated-")
        self._root = Path(self._temporary.name)
        st = self._root.lstat()
        self._identity = (st.st_dev, st.st_ino)
        self._lock = Lock()
        self._closed = False

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        with self._lock:
            if not self._closed:
                self._closed = True
                self._temporary.cleanup()

    def _guard(self):
        if self._closed:
            raise RuntimeError("isolated staging closed")
        st = self._root.lstat()
        if (not stat.S_ISDIR(st.st_mode)
                or (st.st_dev, st.st_ino) != self._identity
                or getattr(st, "st_file_attributes", 0) & 0x400):
            raise ValueError("scratch root identity changed")

    def _path(self, kind, tx=None):
        self._guard()
        if kind == "current":
            if tx is not None:
                raise ValueError("current is not transaction scoped")
            return self._root / "current.json"
        if kind not in ("journal", "stage", "snapshot", "receipt"):
            raise ValueError("unknown scratch record")
        require_uuid(tx, "transaction")
        return self._root / (kind + "-" + str(tx) + ".json")

    def _regular(self, path):
        self._guard()
        if path.parent != self._root:
            raise ValueError("scratch file required")
        st = path.lstat()
        if (not stat.S_ISREG(st.st_mode) or st.st_nlink != 1
                or st.st_dev != self._identity[0]
                or getattr(st, "st_file_attributes", 0) & 0x400):
            raise ValueError("unsafe scratch file")
        return st

    def _read(self, path, kind):
        self._regular(path)
        with path.open("rb") as stream:
            raw = stream.read(MAX_ENVELOPE + 1)
        return decode_metadata(raw, kind)

    def _optional(self, path, kind):
        # Only missing at lstat means absent. Failed open/decode is not absence.
        try:
            path.lstat()
        except FileNotFoundError:
            self._guard()
            return None
        return self._read(path, kind)

    def _replace(self, path, value, label, checkpoint, *, expected=None):
        """Same scratch directory, file flush, replace and exact readback.

        No directory flush on Windows here, no claim of native atomic
        durability under power loss. The private temp harness has one writer.
        """
        raw = encode_metadata(value)
        kind = type(value)
        if self._optional(path, kind) != expected:
            raise ValueError("unexpected prior metadata")
        temporary = self._root / ("write-" + str(uuid4()) + ".tmp")
        checkpoint(label + ":before_write")
        self._guard()
        with temporary.open("xb") as stream:
            if stream.write(raw) != len(raw):
                raise OSError("short metadata write")
            stream.flush()
            checkpoint(label + ":before_fsync")
            os.fsync(stream.fileno())
        if self._read(temporary, kind) != value:
            raise ValueError("temporary readback mismatch")
        checkpoint(label + ":before_replace")
        if self._optional(path, kind) != expected:
            raise ValueError("prior metadata changed")
        os.replace(temporary, path)
        checkpoint(label + ":after_replace")
        if self._read(path, kind) != value:
            raise ValueError("published metadata mismatch")

    def _observed_current(self):
        pointer = self._optional(self._path("current"), CurrentPointer)
        if pointer is None:
            return None, None, None
        snap = self._read(self._path("snapshot", pointer.transaction_id), WorkspaceSnapshot)
        journal = self._read(self._path("journal", pointer.transaction_id), JournalEntry)
        if (journal.plan.proposed != pointer or journal.state not in _CONFIRMED
                or inspect_restart(journal, pointer, snap) is S.RECOVERY_REQUIRED):
            raise ValueError("current revision not confirmed")
        return pointer, snap, journal

    def _journals(self):
        self._guard()
        rows = []
        for path in self._root.glob("journal-*.json"):
            if len(rows) >= _MAX_JOURNALS:
                raise ValueError("scratch journal limit")
            row = self._read(path, JournalEntry)
            if path != self._path("journal", row.plan.transaction_id):
                raise ValueError("journal identity mismatch")
            rows.append(row)
        return tuple(rows)

    def _preflight(self, prepared, snapshot):
        if not isinstance(prepared, JournalEntry) or prepared.state is not S.PREPARED:
            raise ValueError("synthetic prepared journal required")
        encode_metadata(prepared)
        encode_metadata(snapshot)
        plan = prepared.plan
        if (not isinstance(snapshot, WorkspaceSnapshot)
                or snapshot.ref != plan.proposed.ref
                or snapshot.transaction_id != plan.transaction_id
                or snapshot.fingerprint != plan.proposed.manifest_fingerprint):
            raise ValueError("proposed snapshot mismatch")
        current, _, _ = self._observed_current()
        if current != plan.previous:
            raise ValueError("stale current pointer")
        # A confirmed pointer is not a complete operation record. A missing
        # receipt may be recoverable, but cannot authorize the next write.
        # Unpublished temporary records likewise require separate review.
        if current is not None:
            journal = self._read(self._path("journal", current.transaction_id), JournalEntry)
            receipt = self._optional(self._path("receipt", current.transaction_id), CommitReceipt)
            if (receipt is None or receipt.plan != journal.plan
                    or receipt.state != journal.state or receipt.committed != current
                    or receipt.reason != journal.reason or not receipt.saved):
                raise ValueError("current receipt not confirmed")
        if any(self._root.glob("write-*.tmp")):
            raise ValueError("unresolved temporary record")
        rows = self._journals()
        if len(rows) >= _MAX_JOURNALS:
            raise ValueError("scratch journal limit")
        # Never retry/overwrite an operation or silently bypass unresolved work.
        for row in rows:
            if (row.plan.operation_id == plan.operation_id
                    or row.plan.transaction_id == plan.transaction_id):
                raise ValueError("operation or transaction already recorded")
            if (row.plan.workspace_id != plan.workspace_id
                    or row.state not in _CONFIRMED or current is None
                    or row.plan.proposed.ref.revision > current.ref.revision
                    or (row.plan.proposed.ref.revision == current.ref.revision
                        and row.plan.proposed != current)):
                raise ValueError("unresolved or unrelated journal")
        for kind in ("stage", "snapshot", "receipt"):
            path = self._path(kind, plan.transaction_id)
            try:
                path.lstat()
            except FileNotFoundError:
                continue
            raise ValueError("unexpected transaction artifact")
        return current

    def publish_fixture(self, prepared, snapshot, *, checkpoint=lambda _: None):
        """Exercise the physical protocol with trusted synthetic test records.

        PREPARED input is not a grant or validated product request. No refresh
        is performed; confirmed storage reports INDEX_PENDING, never COMPLETED.
        Exceptions propagate, no speculative rollback or blind retry.
        """
        if not callable(checkpoint):
            raise TypeError("fault injection callback required")
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("scratch writer busy")
        try:
            old = self._preflight(prepared, snapshot)
            plan = prepared.plan
            tx = plan.transaction_id
            journal_path = self._path("journal", tx)
            starting = replace(prepared, state=S.PREPARING, validation_report_id=None)
            self._replace(journal_path, starting, "preparing", checkpoint)
            stage = self._path("stage", tx)
            self._replace(stage, snapshot, "stage", checkpoint)
            self._replace(journal_path, prepared, "prepared", checkpoint, expected=starting)
            promoted_path = self._path("snapshot", tx)
            checkpoint("promote:before_replace")
            if (self._optional(promoted_path, WorkspaceSnapshot) is not None
                    or self._read(stage, WorkspaceSnapshot) != snapshot):
                raise ValueError("staged snapshot changed or destination exists")
            os.replace(stage, promoted_path)
            checkpoint("promote:after_replace")
            if self._read(promoted_path, WorkspaceSnapshot) != snapshot:
                raise ValueError("promoted snapshot mismatch")
            promoted = replace(prepared, state=S.PROMOTED)
            self._replace(journal_path, promoted, "promoted", checkpoint, expected=prepared)
            # Recheck exact old pointer and immutable proposed snapshot before switch.
            if (self._observed_current()[0] != old
                    or self._read(promoted_path, WorkspaceSnapshot) != snapshot):
                raise ValueError("publication context changed")
            self._replace(self._path("current"), plan.proposed, "pointer", checkpoint,
                          expected=old)
            if self._read(promoted_path, WorkspaceSnapshot) != snapshot:
                raise ValueError("post-switch manifest mismatch")
            committed = replace(prepared, state=S.COMMITTED)
            self._replace(journal_path, committed, "committed", checkpoint, expected=promoted)
            pending = replace(committed, state=S.INDEX_PENDING, reason="index_refresh_pending")
            self._replace(journal_path, pending, "index_pending", checkpoint, expected=committed)
            receipt = CommitReceipt(plan, S.INDEX_PENDING, plan.proposed, pending.reason)
            self._replace(self._path("receipt", tx), receipt, "receipt", checkpoint)
            return receipt
        finally:
            self._lock.release()

    def inspect(self, tx):
        """Read-only evidence classification for most recent attempted tx.

        A missing/corrupt/unknown observation never becomes a new empty store.
        Precommit failure before any journal publication is not reconstructible
        by transaction ID alone and returns RECOVERY_REQUIRED conservatively.
        No receipt reconstruction, replay, deletion or automatic repair.
        """
        require_uuid(tx, "transaction")
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("scratch writer busy")
        try:
            try:
                journal = self._read(self._path("journal", tx), JournalEntry)
                if journal.plan.transaction_id != tx:
                    return S.RECOVERY_REQUIRED
                pointer = self._optional(self._path("current"), CurrentPointer)
                snapshot = (None if pointer is None else
                            self._read(self._path("snapshot", pointer.transaction_id),
                                       WorkspaceSnapshot))
                previous = (self._read(self._path("journal", pointer.transaction_id), JournalEntry)
                            if pointer is not None and pointer == journal.plan.previous else None)
                state = inspect_restart(journal, pointer, snapshot, previous_journal=previous)
                receipt = self._optional(self._path("receipt", tx), CommitReceipt)
                if receipt is not None and (
                    receipt.plan != journal.plan or receipt.state != journal.state
                    or receipt.committed != pointer or receipt.reason != journal.reason
                    or state not in _CONFIRMED):
                    return S.RECOVERY_REQUIRED
                return state
            except (OSError, ValueError, TypeError, RuntimeError):
                return S.RECOVERY_REQUIRED
        finally:
            self._lock.release()
