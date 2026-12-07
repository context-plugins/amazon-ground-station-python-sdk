from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .antenna_list_item import AntennaListItem, AntennaListItemDict


class ListAntennasResponse(SdkBaseModel):
    antenna_list: list[AntennaListItem] = Field(alias="antennaList")
    """List of antennas."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token to be used in a subsequent ListAntennas call to retrieve the next page of results."""


class ListAntennasResponseDict(TypedDict):
    antenna_list: list[AntennaListItemDict]
    next_token: NotRequired[str]
