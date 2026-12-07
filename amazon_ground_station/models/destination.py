from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_details import ConfigDetails, ConfigDetailsDict
from .enums.config_type import ConfigTypeOrStr


class Destination(SdkBaseModel):
    config_type: Optional[ConfigTypeOrStr] = Field(default=UNSET, alias="configType")
    """Type of a Config."""

    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    """UUID of a Config."""

    config_details: Optional[ConfigDetails] = Field(default=UNSET, alias="configDetails")
    """Exactly one member is set."""

    dataflow_destination_region: Optional[str] = Field(default=UNSET, alias="dataflowDestinationRegion")
    """Region of a dataflow destination."""


class DestinationDict(TypedDict):
    config_type: NotRequired[ConfigTypeOrStr]
    config_id: NotRequired[str]
    config_details: NotRequired[ConfigDetailsDict]
    dataflow_destination_region: NotRequired[str]
