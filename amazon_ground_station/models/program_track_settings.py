from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .az_el_program_track_settings import AzElProgramTrackSettings, AzElProgramTrackSettingsDict
from .oem_program_track_settings import OemProgramTrackSettings, OemProgramTrackSettingsDict
from .tle_program_track_settings import TleProgramTrackSettings, TleProgramTrackSettingsDict


class ProgramTrackSettings(SdkBaseModel):
    """Exactly one member is set."""

    az_el: Optional[AzElProgramTrackSettings] = Field(default=UNSET, alias="azEl")
    oem: Optional[OemProgramTrackSettings] = UNSET
    tle: Optional[TleProgramTrackSettings] = UNSET


class ProgramTrackSettingsDict(TypedDict):
    az_el: NotRequired[AzElProgramTrackSettingsDict]
    oem: NotRequired[OemProgramTrackSettingsDict]
    tle: NotRequired[TleProgramTrackSettingsDict]
