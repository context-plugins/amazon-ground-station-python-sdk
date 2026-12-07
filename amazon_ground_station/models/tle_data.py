from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .time_range import TimeRange, TimeRangeDict


class TleData(SdkBaseModel):
    tle_line1: str = Field(alias="tleLine1")
    """First line of two-line element set (TLE) data."""

    tle_line2: str = Field(alias="tleLine2")
    """Second line of two-line element set (TLE) data."""

    valid_time_range: TimeRange = Field(alias="validTimeRange")


class TleDataDict(TypedDict):
    tle_line1: str
    tle_line2: str
    valid_time_range: TimeRangeDict
