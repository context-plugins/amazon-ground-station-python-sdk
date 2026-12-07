from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .telemetry_sink_data import TelemetrySinkData, TelemetrySinkDataDict


class TelemetrySinkConfig(SdkBaseModel):
    telemetry_sink_type: Literal["KINESIS_DATA_STREAM"] = Field(
        default="KINESIS_DATA_STREAM", alias="telemetrySinkType"
    )
    """The type of telemetry sink."""

    telemetry_sink_data: TelemetrySinkData = Field(alias="telemetrySinkData")
    """Exactly one member is set."""


class TelemetrySinkConfigDict(TypedDict):
    telemetry_sink_type: Literal["KINESIS_DATA_STREAM"]
    telemetry_sink_data: TelemetrySinkDataDict
