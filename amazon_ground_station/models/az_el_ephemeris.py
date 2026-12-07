from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .az_el_segments_data import AzElSegmentsData, AzElSegmentsDataDict


class AzElEphemeris(SdkBaseModel):
    ground_station: str = Field(alias="groundStation")
    """The ground station name for which you're providing azimuth elevation data. This ephemeris is specific to this
    ground station and can't be used at other locations."""

    data: AzElSegmentsData
    """Exactly one member is set."""


class AzElEphemerisDict(TypedDict):
    ground_station: str
    data: AzElSegmentsDataDict
