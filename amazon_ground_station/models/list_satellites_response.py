from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .satellite_list_item import SatelliteListItem, SatelliteListItemDict


class ListSatellitesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token that can be supplied in the next call to get the next page of satellites."""

    satellites: Optional[list[SatelliteListItem]] = UNSET
    """List of satellites."""


class ListSatellitesResponseDict(TypedDict):
    next_token: NotRequired[str]
    satellites: NotRequired[list[SatelliteListItemDict]]
