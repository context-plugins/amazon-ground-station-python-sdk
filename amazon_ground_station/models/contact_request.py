from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tracking_overrides import TrackingOverrides, TrackingOverridesDict


class ContactRequest(SdkBaseModel):
    mission_profile_arn: str = Field(alias="missionProfileArn")
    """ARN of a mission profile."""

    satellite_arn: Optional[str] = Field(default=UNSET, alias="satelliteArn")
    """ARN of a satellite"""

    start_time: str = Field(alias="startTime")
    """Start time of a contact in UTC."""

    end_time: str = Field(alias="endTime")
    """End time of a contact in UTC."""

    ground_station: str = Field(alias="groundStation")
    """Name of a ground station."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a contact."""

    tracking_overrides: Optional[TrackingOverrides] = Field(default=UNSET, alias="trackingOverrides")


class ContactRequestDict(TypedDict):
    mission_profile_arn: str
    satellite_arn: NotRequired[str]
    start_time: str
    end_time: str
    ground_station: str
    tags: NotRequired[dict[str, str]]
    tracking_overrides: NotRequired[TrackingOverridesDict]
