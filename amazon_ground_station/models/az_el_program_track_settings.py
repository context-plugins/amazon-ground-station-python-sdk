from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AzElProgramTrackSettings(SdkBaseModel):
    ephemeris_id: str = Field(alias="ephemerisId")
    """Unique identifier of the azimuth elevation ephemeris."""


class AzElProgramTrackSettingsDict(TypedDict):
    ephemeris_id: str
