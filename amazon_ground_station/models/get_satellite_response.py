from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ephemeris_meta_data import EphemerisMetaData, EphemerisMetaDataDict


class GetSatelliteResponse(SdkBaseModel):
    satellite_id: Optional[str] = Field(default=UNSET, alias="satelliteId")
    """UUID of a satellite."""

    satellite_arn: Optional[str] = Field(default=UNSET, alias="satelliteArn")
    """ARN of a satellite."""

    norad_satellite_id: Optional[int] = Field(default=UNSET, alias="noradSatelliteID")
    """NORAD satellite ID number."""

    ground_stations: Optional[list[str]] = Field(default=UNSET, alias="groundStations")
    """A list of ground stations to which the satellite is on-boarded."""

    current_ephemeris: Optional[EphemerisMetaData] = Field(default=UNSET, alias="currentEphemeris")


class GetSatelliteResponseDict(TypedDict):
    satellite_id: NotRequired[str]
    satellite_arn: NotRequired[str]
    norad_satellite_id: NotRequired[int]
    ground_stations: NotRequired[list[str]]
    current_ephemeris: NotRequired[EphemerisMetaDataDict]
