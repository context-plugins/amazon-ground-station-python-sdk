from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_object import S3Object, S3ObjectDict


class OemEphemeris(SdkBaseModel):
    s3_object: Optional[S3Object] = Field(default=UNSET, alias="s3Object")
    oem_data: Optional[str] = Field(default=UNSET, alias="oemData")
    """OEM data that you provide directly instead of using an Amazon S3 object."""


class OemEphemerisDict(TypedDict):
    s3_object: NotRequired[S3ObjectDict]
    oem_data: NotRequired[str]
