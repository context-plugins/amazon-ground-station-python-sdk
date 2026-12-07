from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisDataStreamData(SdkBaseModel):
    kinesis_role_arn: str = Field(alias="kinesisRoleArn")
    """ARN of the IAM Role used by AWS Ground Station to deliver telemetry."""

    kinesis_data_stream_arn: str = Field(alias="kinesisDataStreamArn")
    """ARN of the Kinesis Data Stream to deliver telemetry to."""


class KinesisDataStreamDataDict(TypedDict):
    kinesis_role_arn: str
    kinesis_data_stream_arn: str
