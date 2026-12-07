from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .program_track_settings import ProgramTrackSettings, ProgramTrackSettingsDict


class TrackingOverrides(SdkBaseModel):
    program_track_settings: Optional[ProgramTrackSettings] = Field(default=UNSET, alias="programTrackSettings")
    """Exactly one member is set."""


class TrackingOverridesDict(TypedDict):
    program_track_settings: NotRequired[ProgramTrackSettingsDict]
