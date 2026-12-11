"""I09 selected-file staging experiment, never a product export adapter.

Owns a fresh private temporary root; no caller paths, native package metadata,
installation, destination publication or approval authority. The existing A17
review stays blocked. Synthetic confirmation only permits fixture byte copies.
"""
from dataclasses import dataclass
from hashlib import sha256
import os
from pathlib import Path
import stat
from tempfile import TemporaryDirectory
from threading import Lock
from uuid import uuid4

from dd_viewer.backend.services.common.export_reservation import IsolatedExportReservations
from dd_viewer.shared.models.export import ExportDestinationCandidate, require_export_review
from dd_viewer.shared.models.export_publication import (
    TemporaryOutputObservation, compare_inventory, review_temporary_output,
)
from dd_viewer.shared.models.export_replacement import (
    OutputFileStamp, PriorOutputObservation, review_replacement, inspect_new_output_approval,
)
from dd_viewer.shared.models.identity import Fingerprint
from dd_viewer.shared.models.workspace import WorkspaceSnapshot

_MAX_FILES = 1000
_MAX_BYTES = 64 * 1024 * 1024
_MAX_NODES = 4096


@dataclass(frozen=True, slots=True)
class FixtureStageResult:
    observation: TemporaryOutputObservation
    review: object

    @property
    def export_allowed(self):
        return False

    @property
    def output_status(self):
        return "NOT_RUN"


class IsolatedExportStaging:
    """Local single-process fixture, not safe against hostile OS mutation."""

    def __init__(self, *, store, authorize, observe_context):
        self._temporary = TemporaryDirectory(prefix="dd-i09-isolated-")
        self._root = Path(self._temporary.name)
        st = self._root.lstat()
        self._identity = (st.st_dev, st.st_ino)
        self.destination = ExportDestinationCandidate(uuid4(), 0, "fixture-output")
        self._prior = PriorOutputObservation(uuid4(), self.destination, "OBSERVED_ABSENT")
        self._store = store
        self._authorize = authorize
        self._observe_context = observe_context
        self._reservations = IsolatedExportReservations(authorize=authorize)
        self._lock = Lock()
        self._closed = False
        self._stages = {}

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("fixture busy")
        try:
            if not self._closed:
                self._closed = True
                self._temporary.cleanup()
        finally:
            self._lock.release()

    def _guard(self):
        if self._closed:
            raise RuntimeError("fixture closed")
        st = self._root.lstat()
        if (not stat.S_ISDIR(st.st_mode) or getattr(st, "st_file_attributes", 0) & 0x400
                or (st.st_dev, st.st_ino) != self._identity):
            raise ValueError("fixture root identity changed")

    def _absent(self, path):
        self._guard()
        try:
            path.lstat()
        except FileNotFoundError:
            return
        raise ValueError("fixture location is not absent")

    def prior_observation(self):
        self._absent(self._root / self.destination.folder)
        return self._prior

    def _regular(self, path, *, directory=False):
        self._guard()
        st = path.lstat()
        if (getattr(st, "st_file_attributes", 0) & 0x400
                or st.st_dev != self._identity[0]
                or (not stat.S_ISDIR(st.st_mode) if directory else
                    not stat.S_ISREG(st.st_mode) or st.st_nlink != 1)):
            raise ValueError("unsafe fixture artifact")
        return st

    def _inventory(self, root):
        rows, nodes, total = [], 0, 0
        self._regular(root, directory=True)
        pending = [root]
        directories = set()
        while pending:
            parent = pending.pop()
            self._regular(parent, directory=True)
            for path in parent.iterdir():
                nodes += 1
                if nodes > _MAX_NODES:
                    raise ValueError("fixture inventory limit")
                st = path.lstat()
                relative = path.relative_to(root).as_posix()
                if stat.S_ISDIR(st.st_mode):
                    self._regular(path, directory=True)
                    directories.add(relative)
                    pending.append(path)
                else:
                    st = self._regular(path)
                    if st.st_size > _MAX_BYTES - total or len(rows) >= _MAX_FILES:
                        raise ValueError("fixture inventory size limit")
                    with path.open("rb") as stream:
                        data = stream.read(_MAX_BYTES - total + 1)
                    if len(data) != st.st_size:
                        raise ValueError("fixture read changed")
                    total += len(data)
                    rows.append(OutputFileStamp(relative, Fingerprint(sha256(data).hexdigest()), len(data)))
        required = {"/".join(row.path.split("/")[:i]) for row in rows
                    for i in range(1, len(row.path.split("/")))}
        if directories != required:
            raise ValueError("unexpected empty fixture directory")
        return tuple(sorted(rows, key=lambda r: r.path))

    def _context(self, proposal):
        review = proposal.export_review
        require_export_review(review)
        context = proposal.context
        if (proposal.prior != self.prior_observation()
                or review.request.destination != self.destination
                or proposal != review_replacement(review, proposal.prior, context)
                or proposal.status != "NEW_OUTPUT_CANDIDATE_ONLY"
                or context.capability != "export.create"
                or self._authorize(context) is not True
                or self._authorize(review.preview_context) is not True):
            raise PermissionError("exact authorized fixture review required")
        req = review.request
        current = self._store.current(req.committed_ref.workspace_id)
        if (current is None or current.ref != req.committed_ref
                or current.manifest_fingerprint != req.snapshot_fingerprint
                or self._store.maintenance_blocked(req.committed_ref.workspace_id)
                or self._observe_context() != (req.index_revision, review.validation.context.ruleset_version)):
            raise ValueError("fixture review context changed")
        return current

    def stage_fixture(self, proposal, *, approval, confirm, checkpoint=lambda _: None):
        """Copy selected immutable bytes only, regardless of product blockers.

        Explicitly a synthetic staging experiment, not validation approval.
        Never publishes even a complete stage to the logical destination.
        A failed attempt retains its bytes and consumes its operation ID.
        """
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("fixture busy")
        reservation = lease = None
        try:
            current = self._context(proposal)
            review, context = proposal.export_review, proposal.context
            if inspect_new_output_approval(proposal, current_review=review,
                    current_prior=proposal.prior, context=context, approval=approval
                    ) != "BINDING_MATCH_TOKEN_UNVERIFIED":
                raise PermissionError("fixture approval binding required")
            stage_id = uuid4()
            location = ExportDestinationCandidate(self.destination.root_ref, 0, f"stage-{stage_id}")
            root = self._root / location.folder
            self._absent(root)
            reservation = self._reservations.reserve(context, proposal.fingerprint,
                                                       (self.destination, location))
            lease = self._store.acquire_reader(current.ref.workspace_id, ref=current.ref)
            snapshot = self._store.read(lease)
            if not isinstance(snapshot, WorkspaceSnapshot) or snapshot.fingerprint != current.manifest_fingerprint:
                raise ValueError("fixture snapshot mismatch")
            by_id = {f.file_id: f for f in snapshot.files}
            selected = tuple(by_id[fid] for fid in review.request.file_ids if fid in by_id)
            expected = tuple(OutputFileStamp(f.path, f.fingerprint, f.byte_count) for f in review.files)
            actual = tuple(OutputFileStamp(f.path, f.fingerprint, len(f.content)) for f in selected)
            if (len(selected) != len(review.request.file_ids) or len(selected) > _MAX_FILES
                    or sum(len(f.content) for f in selected) > _MAX_BYTES
                    or not compare_inventory(expected, actual).matches
                    or any(by_id[o.file_id].path != o.path or
                           by_id[o.file_id].fingerprint != o.fingerprint for o in review.files)):
                raise ValueError("fixture selection mismatch or limit")
            if confirm(proposal, current, approval) is not True:
                raise PermissionError("explicit synthetic staging confirmation required")
            if self._context(proposal) != current or self._store.read(lease) != snapshot:
                raise ValueError("fixture confirmation context changed")
            root.mkdir()
            self._regular(root, directory=True)
            for f in selected:
                path = root
                for part in f.path.split("/")[:-1]:
                    path = path / part
                    try:
                        path.mkdir()
                    except FileExistsError:
                        pass
                    self._regular(path, directory=True)
                path = path / f.path.split("/")[-1]
                self._absent(path)
                checkpoint("stage:before_write")
                with path.open("xb") as stream:
                    if stream.write(f.content) != len(f.content):
                        raise OSError("short fixture write")
                    stream.flush()
                    os.fsync(stream.fileno())
                checkpoint("stage:after_write")
            checkpoint("stage:before_verify")
            files = self._inventory(root)
            if not compare_inventory(expected, files).matches:
                raise ValueError("fixture staged inventory mismatch")
            if self._context(proposal) != current or self._store.read(lease) != snapshot:
                raise ValueError("fixture stage context changed")
            observation = TemporaryOutputObservation(stage_id, location, proposal.fingerprint, files)
            checked = review_temporary_output(proposal, observation, current_review=review,
                      current_prior=proposal.prior, context=context, approval=approval,
                      expected_temporary_fingerprint=observation.fingerprint)
            if checked.status != "SELECTED_FILE_OBSERVATIONS_MATCH_ONLY":
                raise ValueError("fixture stage review blocked")
            self._stages[stage_id] = observation
            return FixtureStageResult(observation, checked)
        finally:
            try:
                if lease is not None:
                    self._store.release_reader(lease)
            finally:
                try:
                    if reservation is not None:
                        self._reservations.release(reservation)
                finally:
                    self._lock.release()

    def verify_stage(self, observation):
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("fixture busy")
        try:
            if (not isinstance(observation, TemporaryOutputObservation)
                    or self._stages.get(observation.temporary_id) != observation):
                raise ValueError("unknown exact fixture stage")
            self._guard()
            return compare_inventory(observation.files,
                                      self._inventory(self._root / observation.location.folder))
        finally:
            self._lock.release()
