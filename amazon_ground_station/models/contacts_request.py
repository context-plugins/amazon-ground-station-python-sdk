from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list import StatusListOrStr
from .ephemeris_filter import EphemerisFilter, EphemerisFilterDict


class ContactsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of contacts returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the request of a previous ListContacts call. Used to get the next page of results."""

    status_list: list[StatusListOrStr] = Field(alias="statusList")
    """Status of a contact reservation."""

    start_time: str = Field(alias="startTime")
    """Start time of a contact in UTC."""

    end_time: str = Field(alias="endTime")
    """End time of a contact in UTC."""

    ground_station: Optional[str] = Field(default=UNSET, alias="groundStation")
    """Name of a ground station."""

    satellite_arn: Optional[str] = Field(default=UNSET, alias="satelliteArn")
    """ARN of a satellite."""

    mission_profile_arn: Optional[str] = Field(default=UNSET, alias="missionProfileArn")
    """ARN of a mission profile."""

    ephemeris: Optional[EphemerisFilter] = UNSET
    """Exactly one member is set."""


class ContactsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    status_list: list[StatusListOrStr]
    start_time: str
    end_time: str
    ground_station: NotRequired[str]
    satellite_arn: NotRequired[str]
    mission_profile_arn: NotRequired[str]
    ephemeris: NotRequired[EphemerisFilterDict]
