from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Iso8601TimeRange(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """Start time in ISO 8601 format in Coordinated Universal Time (UTC). Example: 2026-11-15T10:28:48.000Z"""

    end_time: str = Field(alias="endTime")
    """End time in ISO 8601 format in Coordinated Universal Time (UTC). Example: 2024-01-15T12:00:00.000Z"""


class Iso8601TimeRangeDict(TypedDict):
    start_time: str
    end_time: str
