from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.config_type import ConfigTypeOrStr


class ConfigListItem(SdkBaseModel):
    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    """UUID of a Config."""

    config_type: Optional[ConfigTypeOrStr] = Field(default=UNSET, alias="configType")
    """Type of a Config."""

    config_arn: Optional[str] = Field(default=UNSET, alias="configArn")
    """ARN of a Config."""

    name: Optional[str] = UNSET
    """Name of a Config."""


class ConfigListItemDict(TypedDict):
    config_id: NotRequired[str]
    config_type: NotRequired[ConfigTypeOrStr]
    config_arn: NotRequired[str]
    name: NotRequired[str]
