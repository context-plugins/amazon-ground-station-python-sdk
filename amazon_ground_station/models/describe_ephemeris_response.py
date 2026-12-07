from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.invalid_reason import InvalidReasonOrStr
from .enums.status_aws_ground_station_ephemerides_api import StatusAwsGroundStationEphemeridesApiOrStr
from .ephemeris_error_reason import EphemerisErrorReason, EphemerisErrorReasonDict
from .ephemeris_type_description import EphemerisTypeDescription, EphemerisTypeDescriptionDict


class DescribeEphemerisResponse(SdkBaseModel):
    ephemeris_id: Optional[str] = Field(default=UNSET, alias="ephemerisId")
    """The AWS Ground Station ephemeris ID."""

    satellite_id: Optional[str] = Field(default=UNSET, alias="satelliteId")
    """The AWS Ground Station satellite ID associated with ephemeris."""

    status: Optional[StatusAwsGroundStationEphemeridesApiOrStr] = UNSET
    """The status of the ephemeris."""

    priority: Optional[int] = UNSET
    """A priority score that determines which ephemeris to use when multiple ephemerides overlap. Higher numbers take
    precedence. The default is 1. Must be 1 or greater."""

    creation_time: Optional[str] = Field(default=UNSET, alias="creationTime")
    """The time the ephemeris was uploaded in UTC."""

    enabled: Optional[bool] = UNSET
    """Whether or not the ephemeris is enabled."""

    name: Optional[str] = UNSET
    """A name that you can use to identify the ephemeris."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to an ephemeris."""

    supplied_data: Optional[EphemerisTypeDescription] = Field(default=UNSET, alias="suppliedData")
    """Exactly one member is set."""

    invalid_reason: Optional[InvalidReasonOrStr] = Field(default=UNSET, alias="invalidReason")
    """Reason that an ephemeris failed validation. Appears only when the status is INVALID."""

    error_reasons: Optional[list[EphemerisErrorReason]] = Field(default=UNSET, alias="errorReasons")
    """Detailed error information for ephemerides with INVALID status. Provides specific error codes and messages to
    help diagnose validation failures."""


class DescribeEphemerisResponseDict(TypedDict):
    ephemeris_id: NotRequired[str]
    satellite_id: NotRequired[str]
    status: NotRequired[StatusAwsGroundStationEphemeridesApiOrStr]
    priority: NotRequired[int]
    creation_time: NotRequired[str]
    enabled: NotRequired[bool]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    supplied_data: NotRequired[EphemerisTypeDescriptionDict]
    invalid_reason: NotRequired[InvalidReasonOrStr]
    error_reasons: NotRequired[list[EphemerisErrorReasonDict]]
