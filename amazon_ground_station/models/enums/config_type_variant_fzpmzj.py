from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigTypeVariantFzpmzj(str, Enum):
    ANTENNA_DOWNLINK = "antenna-downlink"
    ANTENNA_DOWNLINK_DEMOD_DECODE = "antenna-downlink-demod-decode"
    TRACKING = "tracking"
    DATAFLOW_ENDPOINT = "dataflow-endpoint"
    ANTENNA_UPLINK = "antenna-uplink"
    UPLINK_ECHO = "uplink-echo"
    S3_RECORDING = "s3-recording"
    TELEMETRY_SINK = "telemetry-sink"

    __str__ = str.__str__


ConfigTypeVariantFzpmzjOrStr: TypeAlias = Annotated[
    ConfigTypeVariantFzpmzj | str, open_enum_validator(ConfigTypeVariantFzpmzj)
]
