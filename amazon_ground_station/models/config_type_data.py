from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .antenna_downlink_config import AntennaDownlinkConfig, AntennaDownlinkConfigDict
from .antenna_downlink_demod_decode_config import AntennaDownlinkDemodDecodeConfig, AntennaDownlinkDemodDecodeConfigDict
from .antenna_uplink_config import AntennaUplinkConfig, AntennaUplinkConfigDict
from .dataflow_endpoint_config import DataflowEndpointConfig, DataflowEndpointConfigDict
from .s3_recording_config import S3RecordingConfig, S3RecordingConfigDict
from .telemetry_sink_config import TelemetrySinkConfig, TelemetrySinkConfigDict
from .tracking_config import TrackingConfig, TrackingConfigDict
from .uplink_echo_config import UplinkEchoConfig, UplinkEchoConfigDict


class ConfigTypeData(SdkBaseModel):
    """Exactly one member is set."""

    antenna_downlink_config: Optional[AntennaDownlinkConfig] = Field(default=UNSET, alias="antennaDownlinkConfig")
    tracking_config: Optional[TrackingConfig] = Field(default=UNSET, alias="trackingConfig")
    dataflow_endpoint_config: Optional[DataflowEndpointConfig] = Field(default=UNSET, alias="dataflowEndpointConfig")
    antenna_downlink_demod_decode_config: Optional[AntennaDownlinkDemodDecodeConfig] = Field(
        default=UNSET, alias="antennaDownlinkDemodDecodeConfig"
    )
    antenna_uplink_config: Optional[AntennaUplinkConfig] = Field(default=UNSET, alias="antennaUplinkConfig")
    uplink_echo_config: Optional[UplinkEchoConfig] = Field(default=UNSET, alias="uplinkEchoConfig")
    s3_recording_config: Optional[S3RecordingConfig] = Field(default=UNSET, alias="s3RecordingConfig")
    telemetry_sink_config: Optional[TelemetrySinkConfig] = Field(default=UNSET, alias="telemetrySinkConfig")


class ConfigTypeDataDict(TypedDict):
    antenna_downlink_config: NotRequired[AntennaDownlinkConfigDict]
    tracking_config: NotRequired[TrackingConfigDict]
    dataflow_endpoint_config: NotRequired[DataflowEndpointConfigDict]
    antenna_downlink_demod_decode_config: NotRequired[AntennaDownlinkDemodDecodeConfigDict]
    antenna_uplink_config: NotRequired[AntennaUplinkConfigDict]
    uplink_echo_config: NotRequired[UplinkEchoConfigDict]
    s3_recording_config: NotRequired[S3RecordingConfigDict]
    telemetry_sink_config: NotRequired[TelemetrySinkConfigDict]
