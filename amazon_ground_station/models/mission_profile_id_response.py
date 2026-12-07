from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MissionProfileIdResponse(SdkBaseModel):
    mission_profile_id: Optional[str] = Field(default=UNSET, alias="missionProfileId")
    """UUID of a mission profile."""


class MissionProfileIdResponseDict(TypedDict):
    mission_profile_id: NotRequired[str]
