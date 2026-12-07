from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ephemeris_type_aws_ground_station_ephemerides_api import EphemerisTypeAwsGroundStationEphemeridesApiOrStr
from .enums.status_aws_ground_station_ephemerides_api import StatusAwsGroundStationEphemeridesApiOrStr
from .s3_object import S3Object, S3ObjectDict


class EphemerisItem(SdkBaseModel):
    ephemeris_id: Optional[str] = Field(default=UNSET, alias="ephemerisId")
    """The AWS Ground Station ephemeris ID."""

    ephemeris_type: Optional[EphemerisTypeAwsGroundStationEphemeridesApiOrStr] = Field(
        default=UNSET, alias="ephemerisType"
    )
    """The type of ephemeris."""

    status: Optional[StatusAwsGroundStationEphemeridesApiOrStr] = UNSET
    """The status of the ephemeris."""

    priority: Optional[int] = UNSET
    """A priority score that determines which ephemeris to use when multiple ephemerides overlap. Higher numbers take
    precedence. The default is 1. Must be 1 or greater."""

    enabled: Optional[bool] = UNSET
    """Whether or not the ephemeris is enabled."""

    creation_time: Optional[str] = Field(default=UNSET, alias="creationTime")
    """The time the ephemeris was uploaded in UTC."""

    name: Optional[str] = UNSET
    """A name that you can use to identify the ephemeris."""

    source_s3_object: Optional[S3Object] = Field(default=UNSET, alias="sourceS3Object")


class EphemerisItemDict(TypedDict):
    ephemeris_id: NotRequired[str]
    ephemeris_type: NotRequired[EphemerisTypeAwsGroundStationEphemeridesApiOrStr]
    status: NotRequired[StatusAwsGroundStationEphemeridesApiOrStr]
    priority: NotRequired[int]
    enabled: NotRequired[bool]
    creation_time: NotRequired[str]
    name: NotRequired[str]
    source_s3_object: NotRequired[S3ObjectDict]
