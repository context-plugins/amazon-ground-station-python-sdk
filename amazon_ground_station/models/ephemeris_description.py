from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_object import S3Object, S3ObjectDict


class EphemerisDescription(SdkBaseModel):
    source_s3_object: Optional[S3Object] = Field(default=UNSET, alias="sourceS3Object")
    ephemeris_data: Optional[str] = Field(default=UNSET, alias="ephemerisData")
    """Supplied ephemeris data."""


class EphemerisDescriptionDict(TypedDict):
    source_s3_object: NotRequired[S3ObjectDict]
    ephemeris_data: NotRequired[str]
