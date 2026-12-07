from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TleProgramTrackSettings(SdkBaseModel):
    ephemeris_id: str = Field(alias="ephemerisId")
    """Unique identifier of the TLE ephemeris."""


class TleProgramTrackSettingsDict(TypedDict):
    ephemeris_id: str
