from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kinesis_data_stream_data import KinesisDataStreamData, KinesisDataStreamDataDict


class TelemetrySinkData(SdkBaseModel):
    """Exactly one member is set."""

    kinesis_data_stream_data: Optional[KinesisDataStreamData] = Field(default=UNSET, alias="kinesisDataStreamData")


class TelemetrySinkDataDict(TypedDict):
    kinesis_data_stream_data: NotRequired[KinesisDataStreamDataDict]
