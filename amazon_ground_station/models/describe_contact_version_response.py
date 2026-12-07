from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_version import ContactVersion, ContactVersionDict
from .dataflow_detail import DataflowDetail, DataflowDetailDict
from .elevation import Elevation, ElevationDict
from .enums.contact_status import ContactStatusOrStr
from .ephemeris_response_data import EphemerisResponseData, EphemerisResponseDataDict
from .tracking_overrides import TrackingOverrides, TrackingOverridesDict


class DescribeContactVersionResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="contactId")
    """UUID of a contact."""

    mission_profile_arn: Optional[str] = Field(default=UNSET, alias="missionProfileArn")
    """ARN of the contact's mission profile."""

    satellite_arn: Optional[str] = Field(default=UNSET, alias="satelliteArn")
    """ARN of a satellite."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """Start time of a contact in UTC."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """End time of a contact in UTC."""

    pre_pass_start_time: Optional[str] = Field(default=UNSET, alias="prePassStartTime")
    """Start time in UTC of the pre-pass period, at which you receive a CloudWatch event indicating an upcoming pass."""

    post_pass_end_time: Optional[str] = Field(default=UNSET, alias="postPassEndTime")
    """End time in UTC of the post-pass period, at which you receive a CloudWatch event indicating the pass has
    finished."""

    ground_station: Optional[str] = Field(default=UNSET, alias="groundStation")
    """Ground station for a contact."""

    contact_status: Optional[ContactStatusOrStr] = Field(default=UNSET, alias="contactStatus")
    """Status of a contact."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message for a contact."""

    maximum_elevation: Optional[Elevation] = Field(default=UNSET, alias="maximumElevation")
    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a contact."""

    region: Optional[str] = UNSET
    """Region where the ReserveContact API was called to schedule this contact."""

    dataflow_list: Optional[list[DataflowDetail]] = Field(default=UNSET, alias="dataflowList")
    """List describing source and destination details for each dataflow edge."""

    visibility_start_time: Optional[str] = Field(default=UNSET, alias="visibilityStartTime")
    """Projected time in UTC your satellite will rise above the receive mask. This time is based on the satellite's
    current active ephemeris for future contacts and the ephemeris that was active during contact execution for
    completed contacts."""

    visibility_end_time: Optional[str] = Field(default=UNSET, alias="visibilityEndTime")
    """Projected time in UTC your satellite will set below the receive mask. This time is based on the satellite's
    current active ephemeris for future contacts and the ephemeris that was active during contact execution for
    completed contacts."""

    tracking_overrides: Optional[TrackingOverrides] = Field(default=UNSET, alias="trackingOverrides")
    ephemeris: Optional[EphemerisResponseData] = UNSET
    version: Optional[ContactVersion] = UNSET


class DescribeContactVersionResponseDict(TypedDict):
    contact_id: NotRequired[str]
    mission_profile_arn: NotRequired[str]
    satellite_arn: NotRequired[str]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    pre_pass_start_time: NotRequired[str]
    post_pass_end_time: NotRequired[str]
    ground_station: NotRequired[str]
    contact_status: NotRequired[ContactStatusOrStr]
    error_message: NotRequired[str]
    maximum_elevation: NotRequired[ElevationDict]
    tags: NotRequired[dict[str, str]]
    region: NotRequired[str]
    dataflow_list: NotRequired[list[DataflowDetailDict]]
    visibility_start_time: NotRequired[str]
    visibility_end_time: NotRequired[str]
    tracking_overrides: NotRequired[TrackingOverridesDict]
    ephemeris: NotRequired[EphemerisResponseDataDict]
    version: NotRequired[ContactVersionDict]
