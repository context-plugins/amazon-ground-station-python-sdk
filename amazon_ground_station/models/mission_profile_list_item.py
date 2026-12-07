from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MissionProfileListItem(SdkBaseModel):
    mission_profile_id: Optional[str] = Field(default=UNSET, alias="missionProfileId")
    """UUID of a mission profile."""

    mission_profile_arn: Optional[str] = Field(default=UNSET, alias="missionProfileArn")
    """ARN of a mission profile."""

    region: Optional[str] = UNSET
    """Region of a mission profile."""

    name: Optional[str] = UNSET
    """Name of a mission profile."""


class MissionProfileListItemDict(TypedDict):
    mission_profile_id: NotRequired[str]
    mission_profile_arn: NotRequired[str]
    region: NotRequired[str]
    name: NotRequired[str]
