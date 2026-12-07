from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ground_station_data import GroundStationData, GroundStationDataDict


class ListGroundStationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token that can be supplied in the next call to get the next page of ground stations."""

    ground_station_list: Optional[list[GroundStationData]] = Field(default=UNSET, alias="groundStationList")
    """List of ground stations."""


class ListGroundStationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    ground_station_list: NotRequired[list[GroundStationDataDict]]
