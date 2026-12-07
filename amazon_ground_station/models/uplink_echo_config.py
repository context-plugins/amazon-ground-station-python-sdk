from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UplinkEchoConfig(SdkBaseModel):
    enabled: bool
    """Whether or not an uplink Config is enabled."""

    antenna_uplink_config_arn: str = Field(alias="antennaUplinkConfigArn")
    """ARN of an uplink Config."""


class UplinkEchoConfigDict(TypedDict):
    enabled: bool
    antenna_uplink_config_arn: str
