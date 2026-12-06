"""Source-bound static hero image projection, no runtime playback claim."""
from dataclasses import dataclass,field
from dd_viewer.shared.models.file_ref import FileRef

@dataclass(frozen=True,slots=True)
class HeroImage:
    role: str
    status: str
    ref: FileRef|None=None
    dimensions: tuple[int,int]|None=None
    png: bytes|None=field(default=None,repr=False)
    reason: str=""
    palette: str|None=None

@dataclass(frozen=True,slots=True)
class HeroImages:
    standing: HeroImage
    guild_header: HeroImage
    roster: tuple[HeroImage,...]=()
    roster_complete: bool=False
    render_status: str="BLOCKED_A03"
