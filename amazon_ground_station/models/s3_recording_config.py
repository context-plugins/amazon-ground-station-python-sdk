from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3RecordingConfig(SdkBaseModel):
    bucket_arn: str = Field(alias="bucketArn")
    """ARN of the bucket to record to."""

    role_arn: str = Field(alias="roleArn")
    """ARN of the role Ground Station assumes to write data to the bucket."""

    prefix: Optional[str] = UNSET
    """S3 Key prefix to prefice data files."""


class S3RecordingConfigDict(TypedDict):
    bucket_arn: str
    role_arn: str
    prefix: NotRequired[str]
