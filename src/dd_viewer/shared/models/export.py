"""PLAN09 / HS20 read-only Custom Mod export review contracts.

Selection and destination observations are not a frozen PackagePlan or
approval. No physical path, package bytes, filesystem or output authority.
"""
from dataclasses import dataclass
from uuid import UUID
from dd_viewer.shared.models.identity import Fingerprint, require_uuid, require_revision
from dd_viewer.shared.models.workspace import WorkspaceRef, _digest
from dd_viewer.shared.models.file_ref import _relative_path
from dd_viewer.shared.models.validation import ValidationReport


@dataclass(frozen=True, slots=True)
class ExportDestinationCandidate:
    root_ref: UUID
    revision: int
    folder: str

    def __post_init__(self):
        require_uuid(self.root_ref, "destination root_ref")
        require_revision(self.revision, "destination revision")
        if not _relative_path(self.folder) or "/" in self.folder:
            raise ValueError("single canonical destination folder required")
        self.folder.encode("utf-8", errors="strict")

    @property
    def fingerprint(self):
        return _digest(["EXPORT_DESTINATION_CANDIDATE_V1", str(self.root_ref), self.revision, self.folder])


@dataclass(frozen=True, slots=True)
class ExportReviewRequest:
    committed_ref: WorkspaceRef
    snapshot_fingerprint: Fingerprint
    index_revision: int
    file_ids: tuple[UUID, ...]
    destination: ExportDestinationCandidate

    def __post_init__(self):
        if not isinstance(self.committed_ref, WorkspaceRef) or not isinstance(self.snapshot_fingerprint, Fingerprint):
            raise TypeError("exact committed reference and fingerprint required")
        require_revision(self.index_revision, "index_revision")
        if type(self.file_ids) is not tuple or not self.file_ids:
            raise ValueError("explicit nonempty immutable selection required")
        for uid in self.file_ids:
            require_uuid(uid, "copy file_id")
        if len(set(self.file_ids)) != len(self.file_ids):
            raise ValueError("duplicate copy identity")
        if not isinstance(self.destination, ExportDestinationCandidate):
            raise TypeError("typed destination candidate required")


@dataclass(frozen=True, slots=True)
class ExportFileObservation:
    file_id: UUID
    path: str
    fingerprint: Fingerprint
    byte_count: int


@dataclass(frozen=True, slots=True)
class ExportReview:
    request: ExportReviewRequest
    files: tuple[ExportFileObservation, ...]
    validation: ValidationReport
    blockers: tuple[str, ...]
    review_fingerprint: Fingerprint

    @property
    def export_allowed(self):
        return False

    @property
    def output_status(self):
        return "NOT_RUN"

    @property
    def game_recognition(self):
        return "NOT_RUN"

    @property
    def activation(self):
        return "NOT_RUN"

    @property
    def actual_application(self):
        return "NOT_RUN"
