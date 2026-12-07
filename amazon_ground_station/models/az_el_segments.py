from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .az_el_segment import AzElSegment, AzElSegmentDict
from .enums.angle_unit import AngleUnitOrStr


class AzElSegments(SdkBaseModel):
    angle_unit: AngleUnitOrStr = Field(alias="angleUnit")
    """The unit of measure for azimuth and elevation angles. All angles in all segments must use the same unit."""

    az_el_segment_list: list[AzElSegment] = Field(alias="azElSegmentList")
    """List of azimuth elevation segments. Must contain between 1 and 100 segments. Segments must be in chronological
    order with no overlaps."""


class AzElSegmentsDict(TypedDict):
    angle_unit: AngleUnitOrStr
    az_el_segment_list: list[AzElSegmentDict]
