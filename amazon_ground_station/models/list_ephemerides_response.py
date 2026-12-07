from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ephemeris_item import EphemerisItem, EphemerisItemDict


class ListEphemeridesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token."""

    ephemerides: Optional[list[EphemerisItem]] = UNSET
    """List of ephemerides."""


class ListEphemeridesResponseDict(TypedDict):
    next_token: NotRequired[str]
    ephemerides: NotRequired[list[EphemerisItemDict]]
