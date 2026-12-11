"""I08 native coordination integration on isolated Windows NTFS fixtures only.

Reuses PR66's exact held-handle LockFileEx primitive and PR86's disk protocol.
Coarse shared-reader/exclusive-writer gate for cooperating fixture processes:
a live reader blocks writers, including recovery. Not a production path,
durable root registry, authorization mechanism, or proof of safe mutations.
No runtime wiring or cleanup of transaction history.
"""
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock, get_ident
from uuid import uuid4

from dd_viewer.backend.workspace.durable_staging import IsolatedDiskStaging
from dd_viewer.backend.workspace.windows_path_guard import (
    guard_existing, hold_coordination, observe_root,
)
from dd_viewer.shared.models.transaction import ReaderLease, JournalState
from dd_viewer.shared.models.workspace import WorkspaceRef
from dd_viewer.shared.models.identity import require_uuid

_ANCHOR = "coordination.bin"
_CONFIRMED = (JournalState.COMMITTED, JournalState.INDEX_PENDING, JournalState.COMPLETED)


class NativeFixtureCoordinator:
    """Owns two fresh scratch directories; children attach with exact observations.

    The coordination file is separate from the transaction ledger and remains
    unchanged. The fixture owner must join all children before closing.
    All participating processes must use this coordinator, not the raw harness.
    """

    def __init__(self):
        self._disk = IsolatedDiskStaging()
        self._coord = TemporaryDirectory(prefix="dd-i08-lock-")
        try:
            root = Path(self._coord.name)
            with (root / _ANCHOR).open("xb") as stream:
                stream.write(b"\x00")
            self._root = observe_root(str(root))
            self._protected = (observe_root(str(self._disk._root)),)
            with guard_existing(self._root, _ANCHOR, protected=self._protected) as held:
                self._expected = held.observation
            self._init_local()
        except BaseException:
            self._coord.cleanup()
            self._disk.close()
            raise

    def _init_local(self):
        self._gate = Lock()
        self._active = None
        self._closed = False

    def _fixture_locator(self):
        if self._closed:
            raise RuntimeError("fixture closed")
        return (self._disk._fixture_locator(), self._root, self._protected, self._expected)

    @classmethod
    def _attach_fixture(cls, locator):
        disk_locator, root, protected, expected = locator
        result = cls.__new__(cls)
        result._disk = IsolatedDiskStaging._attach_fixture(disk_locator)
        result._coord = None
        result._root, result._protected, result._expected = root, protected, expected
        result._init_local()
        if (not Path(root.path).name.startswith("dd-i08-lock-")
                or protected != (observe_root(str(result._disk._root)),)
                or expected.root != root or expected.protected != protected
                or expected.relative != _ANCHOR):
            raise ValueError("fixture coordination identity mismatch")
        # Actual held-handle identity is revalidated on every operation.
        return result

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        if not self._gate.acquire(blocking=False):
            raise RuntimeError("fixture lease active")
        try:
            if not self._closed:
                self._closed = True
                self._disk.close()
                if self._coord is not None:
                    self._coord.cleanup()
        finally:
            self._gate.release()

    @contextmanager
    def _access(self, *, exclusive):
        if not self._gate.acquire(blocking=False):
            raise RuntimeError("local fixture operation busy")
        try:
            if self._closed:
                raise RuntimeError("fixture closed")
            with hold_coordination(self._root, _ANCHOR, protected=self._protected,
                                   expected=self._expected, exclusive=exclusive):
                self._disk._guard()
                yield
        finally:
            self._gate.release()

    def publish_fixture(self, prepared, snapshot, *, checkpoint=lambda _: None):
        # Under the native lock PR86 rechecks exact prior pointer, entire
        # ledger and proposed manifest before any publication.
        with self._access(exclusive=True):
            return self._disk.publish_fixture(prepared, snapshot, checkpoint=checkpoint)

    def reconcile_fixture(self, tx, *, confirm, checkpoint=lambda _: None):
        with self._access(exclusive=True):
            return self._disk.reconcile_fixture(tx, confirm=confirm, checkpoint=checkpoint)

    def preserve_fixture_temporary(self, tx, *, confirm, checkpoint=lambda _: None):
        with self._access(exclusive=True):
            return self._disk.preserve_fixture_temporary(tx, confirm=confirm, checkpoint=checkpoint)

    def inspect(self, tx):
        with self._access(exclusive=False):
            return self._disk.inspect(tx)

    def retained_receipt_fixture(self, tx):
        with self._access(exclusive=False):
            return self._disk.retained_receipt_fixture(tx)

    def _verified_pointer(self, workspace_id, ref=None):
        require_uuid(workspace_id, "workspace_id")
        current, _, _ = self._disk._observed_current()
        if current is None or current.ref.workspace_id != workspace_id:
            raise LookupError("no current workspace")
        rows = self._disk._journals()
        self._disk._audit_retention(rows, current, workspace_id)
        if ref is None:
            return current
        if not isinstance(ref, WorkspaceRef) or ref.workspace_id != workspace_id:
            raise ValueError("exact same-workspace revision required")
        matches = tuple(row.plan.proposed for row in rows
                        if row.state in _CONFIRMED and row.plan.proposed.ref == ref)
        if len(matches) != 1:
            raise LookupError("unknown committed revision")
        return matches[0]

    @contextmanager
    def reader(self, workspace_id, *, ref=None):
        """Bind a live local token to exact persisted pointer and native lock.

        Multiple cooperating processes may acquire shared locks. For this
        conservative candidate, writers wait by retrying explicitly after
        all readers release; no hidden wait or retry. Production policy for
        concurrent immutable readers is not changed by this fixture.
        """
        with self._access(exclusive=False):
            pointer = self._verified_pointer(workspace_id, ref)
            lease = ReaderLease(uuid4(), pointer)
            self._active = (lease, get_ident())
            try:
                yield lease
            finally:
                self._active = None

    def read(self, lease):
        if not isinstance(lease, ReaderLease) or self._active != (lease, get_ident()):
            raise PermissionError("inactive or foreign reader lease")
        pointer = self._verified_pointer(lease.pointer.ref.workspace_id, lease.pointer.ref)
        if pointer != lease.pointer:
            raise ValueError("leased revision changed")
        snapshot, _, _ = self._disk._previous_evidence(pointer)
        return snapshot
