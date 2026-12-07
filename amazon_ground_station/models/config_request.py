from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_type_data import ConfigTypeData, ConfigTypeDataDict


class ConfigRequest(SdkBaseModel):
    name: str
    """Name of a Config."""

    config_data: ConfigTypeData = Field(alias="configData")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a Config."""


class ConfigRequestDict(TypedDict):
    name: str
    config_data: ConfigTypeDataDict
    tags: NotRequired[dict[str, str]]
