from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .iso8601_time_range import Iso8601TimeRange, Iso8601TimeRangeDict
from .time_az_el import TimeAzEl, TimeAzElDict


class AzElSegment(SdkBaseModel):
    reference_epoch: str = Field(alias="referenceEpoch")
    """The reference time for this segment in ISO 8601 format in Coordinated Universal Time (UTC). All time values
    within the segment's AzElSegment$azElList are specified as offsets in atomic seconds from this reference epoch.
    Example: 2024-01-15T12:00:00.000Z"""

    valid_time_range: Iso8601TimeRange = Field(alias="validTimeRange")
    az_el_list: list[TimeAzEl] = Field(alias="azElList")
    """List of time-tagged azimuth elevation data points. Must contain at least five points to support 4th order
    Lagrange interpolation. Points must be in chronological order with no duplicates."""


class AzElSegmentDict(TypedDict):
    reference_epoch: str
    valid_time_range: Iso8601TimeRangeDict
    az_el_list: list[TimeAzElDict]
