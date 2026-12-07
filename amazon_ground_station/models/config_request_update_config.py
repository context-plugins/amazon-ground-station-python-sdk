from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .config_type_data import ConfigTypeData, ConfigTypeDataDict


class ConfigRequestUpdateConfig(SdkBaseModel):
    name: str
    """Name of a Config."""

    config_data: ConfigTypeData = Field(alias="configData")
    """Exactly one member is set."""


class ConfigRequestUpdateConfigDict(TypedDict):
    name: str
    config_data: ConfigTypeDataDict
