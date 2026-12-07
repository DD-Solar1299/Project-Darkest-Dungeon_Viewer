"""HS-01 committed inventory projection; no file I/O, game rules or build authorization."""
from dataclasses import dataclass
from uuid import UUID
from dd_viewer.shared.models.identity import RecordRef,SourceRef
from dd_viewer.shared.models.file_ref import FileRef
from dd_viewer.shared.models.hero_images import HeroImage

@dataclass(frozen=True,slots=True)
class SkinResourceCandidate:
    ref: FileRef
    role: str

@dataclass(frozen=True,slots=True)
class SkinCandidate:
    candidate_id: UUID
    target_hero: RecordRef
    source: SourceRef
    hero_folder: str
    relative_folder: str
    original_slot: str
    prefix: str
    association: str
    files: tuple[SkinResourceCandidate,...]
    portrait_ref: FileRef|None=None
    portrait_status: str="UNKNOWN"
    observed_default: bool=False
    effective_files_status: str="UNVERIFIED_MANIFEST_OR_RULES"
    classification: str="UNKNOWN"
    runtime_status: str="UNVERIFIED"
    merge_allowed: bool=False

@dataclass(frozen=True,slots=True)
class SkinSourceObservation:
    source: SourceRef
    inventory_status: str
    complete: bool
    candidates: tuple[SkinCandidate,...]=()
    shared_resources: tuple[SkinResourceCandidate,...]=()
    diagnostics: tuple[str,...]=()

@dataclass(frozen=True,slots=True)
class SkinScanResult:
    hero_ref: RecordRef
    index_revision: int
    sources: tuple[SkinSourceObservation,...]
    default_skin_id: str|None
    default_reason: str
    coverage: str
    @property
    def candidates(self):
        return tuple(c for source in self.sources for c in source.candidates)


@dataclass(frozen=True,slots=True)
class SkinPreview:
    hero_ref: RecordRef
    index_revision: int
    candidate_id: UUID
    source: SourceRef
    file: FileRef
    status: str
    image: "HeroImage|None"=None
    atlas_pages: tuple[tuple[str,tuple[int,int],str],...]=()
    reason: str=""
    preview_kind: str="ORIGINAL_CANDIDATE"
    runtime_status: str="BLOCKED_A03"
