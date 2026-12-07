from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ephemeris_type import EphemerisTypeOrStr


class EphemerisResponseData(SdkBaseModel):
    ephemeris_id: Optional[str] = Field(default=UNSET, alias="ephemerisId")
    """Unique identifier of the ephemeris. Appears only for custom ephemerides."""

    ephemeris_type: EphemerisTypeOrStr = Field(alias="ephemerisType")
    """Type of ephemeris."""


class EphemerisResponseDataDict(TypedDict):
    ephemeris_id: NotRequired[str]
    ephemeris_type: EphemerisTypeOrStr
