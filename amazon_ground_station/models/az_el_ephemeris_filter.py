from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AzElEphemerisFilter(SdkBaseModel):
    id: str
    """Unique identifier of the azimuth elevation ephemeris."""


class AzElEphemerisFilterDict(TypedDict):
    id: str
