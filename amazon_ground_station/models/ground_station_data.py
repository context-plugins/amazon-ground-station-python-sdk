from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroundStationData(SdkBaseModel):
    ground_station_id: Optional[str] = Field(default=UNSET, alias="groundStationId")
    """ID of a ground station."""

    ground_station_name: Optional[str] = Field(default=UNSET, alias="groundStationName")
    """Name of a ground station."""

    region: Optional[str] = UNSET
    """Ground station Region."""


class GroundStationDataDict(TypedDict):
    ground_station_id: NotRequired[str]
    ground_station_name: NotRequired[str]
    region: NotRequired[str]
