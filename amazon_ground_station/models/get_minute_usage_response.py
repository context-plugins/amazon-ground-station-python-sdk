from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMinuteUsageResponse(SdkBaseModel):
    is_reserved_minutes_customer: Optional[bool] = Field(default=UNSET, alias="isReservedMinutesCustomer")
    """Returns whether or not an account has signed up for the reserved minutes pricing plan, specific to the month
    being requested."""

    total_reserved_minute_allocation: Optional[int] = Field(default=UNSET, alias="totalReservedMinuteAllocation")
    """Total number of reserved minutes allocated, specific to the month being requested."""

    upcoming_minutes_scheduled: Optional[int] = Field(default=UNSET, alias="upcomingMinutesScheduled")
    """Upcoming minutes scheduled for an account, specific to the month being requested."""

    total_scheduled_minutes: Optional[int] = Field(default=UNSET, alias="totalScheduledMinutes")
    """Total scheduled minutes for an account, specific to the month being requested."""

    estimated_minutes_remaining: Optional[int] = Field(default=UNSET, alias="estimatedMinutesRemaining")
    """Estimated number of minutes remaining for an account, specific to the month being requested."""


class GetMinuteUsageResponseDict(TypedDict):
    is_reserved_minutes_customer: NotRequired[bool]
    total_reserved_minute_allocation: NotRequired[int]
    upcoming_minutes_scheduled: NotRequired[int]
    total_scheduled_minutes: NotRequired[int]
    estimated_minutes_remaining: NotRequired[int]
