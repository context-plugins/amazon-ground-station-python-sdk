from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3RecordingDetails(SdkBaseModel):
    bucket_arn: Optional[str] = Field(default=UNSET, alias="bucketArn")
    """ARN of the bucket used."""

    key_template: Optional[str] = Field(default=UNSET, alias="keyTemplate")
    """Key template used for the S3 Recording Configuration"""


class S3RecordingDetailsDict(TypedDict):
    bucket_arn: NotRequired[str]
    key_template: NotRequired[str]
