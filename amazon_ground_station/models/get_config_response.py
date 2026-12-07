from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_type_data import ConfigTypeData, ConfigTypeDataDict
from .enums.config_type import ConfigTypeOrStr


class GetConfigResponse(SdkBaseModel):
    config_id: str = Field(alias="configId")
    """UUID of a Config."""

    config_arn: str = Field(alias="configArn")
    """ARN of a Config"""

    name: str
    """Name of a Config."""

    config_type: Optional[ConfigTypeOrStr] = Field(default=UNSET, alias="configType")
    """Type of a Config."""

    config_data: ConfigTypeData = Field(alias="configData")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a Config."""


class GetConfigResponseDict(TypedDict):
    config_id: str
    config_arn: str
    name: str
    config_type: NotRequired[ConfigTypeOrStr]
    config_data: ConfigTypeDataDict
    tags: NotRequired[dict[str, str]]
