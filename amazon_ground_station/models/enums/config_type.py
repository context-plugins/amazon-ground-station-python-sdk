from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigType(str, Enum):
    """Type of a Config."""

    ANTENNA_DOWNLINK = "antenna-downlink"
    ANTENNA_DOWNLINK_DEMOD_DECODE = "antenna-downlink-demod-decode"
    TRACKING = "tracking"
    DATAFLOW_ENDPOINT = "dataflow-endpoint"
    ANTENNA_UPLINK = "antenna-uplink"
    UPLINK_ECHO = "uplink-echo"
    S3_RECORDING = "s3-recording"
    TELEMETRY_SINK = "telemetry-sink"

    __str__ = str.__str__


ConfigTypeOrStr: TypeAlias = Annotated[ConfigType | str, open_enum_validator(ConfigType)]
