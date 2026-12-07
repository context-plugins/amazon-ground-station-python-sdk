from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_aws_ground_station_satellite_api import SourceAwsGroundStationSatelliteApiOrStr


class EphemerisMetaData(SdkBaseModel):
    source: SourceAwsGroundStationSatelliteApiOrStr
    """The EphemerisSource that generated a given ephemeris."""

    ephemeris_id: Optional[str] = Field(default=UNSET, alias="ephemerisId")
    """UUID of a customer-provided ephemeris. This field is not populated for default ephemerides from Space Track."""

    epoch: Optional[str] = UNSET
    """The epoch of a default, ephemeris from Space Track in UTC. This field is not populated for customer-provided
    ephemerides."""

    name: Optional[str] = UNSET
    """A name string associated with the ephemeris. Used as a human-readable identifier for the ephemeris. A name is
    only returned for customer-provider ephemerides that have a name associated."""


class EphemerisMetaDataDict(TypedDict):
    source: SourceAwsGroundStationSatelliteApiOrStr
    ephemeris_id: NotRequired[str]
    epoch: NotRequired[str]
    name: NotRequired[str]
