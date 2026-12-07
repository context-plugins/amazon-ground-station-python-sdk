from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ephemeris_type_ephemerides_request import EphemerisTypeEphemeridesRequestOrStr
from .enums.status_list_aws_ground_station_ephemerides_api import StatusListAwsGroundStationEphemeridesApiOrStr


class EphemeridesRequest(SdkBaseModel):
    satellite_id: Optional[str] = Field(default=UNSET, alias="satelliteId")
    """The AWS Ground Station satellite ID to list ephemeris for."""

    ephemeris_type: Optional[EphemerisTypeEphemeridesRequestOrStr] = Field(default=UNSET, alias="ephemerisType")
    """Filter ephemerides by type. If not specified, all ephemeris types will be returned."""

    start_time: str = Field(alias="startTime")
    """The start time for the list operation in UTC. Returns ephemerides with expiration times within your specified
    time range."""

    end_time: str = Field(alias="endTime")
    """The end time for the list operation in UTC. Returns ephemerides with expiration times within your specified time
    range."""

    status_list: Optional[list[StatusListAwsGroundStationEphemeridesApiOrStr]] = Field(
        default=UNSET, alias="statusList"
    )
    """The list of ephemeris status to return."""


class EphemeridesRequestDict(TypedDict):
    satellite_id: NotRequired[str]
    ephemeris_type: NotRequired[EphemerisTypeEphemeridesRequestOrStr]
    start_time: str
    end_time: str
    status_list: NotRequired[list[StatusListAwsGroundStationEphemeridesApiOrStr]]
