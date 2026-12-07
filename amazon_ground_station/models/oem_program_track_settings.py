from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OemProgramTrackSettings(SdkBaseModel):
    ephemeris_id: str = Field(alias="ephemerisId")
    """Unique identifier of the OEM ephemeris."""


class OemProgramTrackSettingsDict(TypedDict):
    ephemeris_id: str
