from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_list_item import ConfigListItem, ConfigListItemDict


class ListConfigsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListConfigs call. Used to get the next page of results."""

    config_list: Optional[list[ConfigListItem]] = Field(default=UNSET, alias="configList")
    """List of Config items."""


class ListConfigsResponseDict(TypedDict):
    next_token: NotRequired[str]
    config_list: NotRequired[list[ConfigListItemDict]]
