from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AntennaListItem(SdkBaseModel):
    ground_station_name: str = Field(alias="groundStationName")
    """Name of the ground station the antenna is associated with."""

    antenna_name: str = Field(alias="antennaName")
    """Name of the antenna."""

    region: str
    """Region of the antenna."""


class AntennaListItemDict(TypedDict):
    ground_station_name: str
    antenna_name: str
    region: str
