from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mission_profile_list_item import MissionProfileListItem, MissionProfileListItemDict


class ListMissionProfilesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListMissionProfiles call. Used to get the next page of
    results."""

    mission_profile_list: Optional[list[MissionProfileListItem]] = Field(default=UNSET, alias="missionProfileList")
    """List of mission profiles."""


class ListMissionProfilesResponseDict(TypedDict):
    next_token: NotRequired[str]
    mission_profile_list: NotRequired[list[MissionProfileListItemDict]]
