from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EphemerisIdResponse(SdkBaseModel):
    ephemeris_id: Optional[str] = Field(default=UNSET, alias="ephemerisId")
    """The AWS Ground Station ephemeris ID."""


class EphemerisIdResponseDict(TypedDict):
    ephemeris_id: NotRequired[str]
