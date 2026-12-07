from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_object import S3Object, S3ObjectDict
from .tle_data import TleData, TleDataDict


class TleEphemeris(SdkBaseModel):
    s3_object: Optional[S3Object] = Field(default=UNSET, alias="s3Object")
    tle_data: Optional[list[TleData]] = Field(default=UNSET, alias="tleData")
    """TLE data that you provide directly instead of using an Amazon S3 object."""


class TleEphemerisDict(TypedDict):
    s3_object: NotRequired[S3ObjectDict]
    tle_data: NotRequired[list[TleDataDict]]
