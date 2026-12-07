from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .az_el_segments import AzElSegments, AzElSegmentsDict
from .s3_object import S3Object, S3ObjectDict


class AzElSegmentsData(SdkBaseModel):
    """Exactly one member is set."""

    s3_object: Optional[S3Object] = Field(default=UNSET, alias="s3Object")
    az_el_data: Optional[AzElSegments] = Field(default=UNSET, alias="azElData")


class AzElSegmentsDataDict(TypedDict):
    s3_object: NotRequired[S3ObjectDict]
    az_el_data: NotRequired[AzElSegmentsDict]
