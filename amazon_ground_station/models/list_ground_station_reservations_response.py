from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ground_station_reservation_list_item import GroundStationReservationListItem, GroundStationReservationListItemDict


class ListGroundStationReservationsResponse(SdkBaseModel):
    reservation_list: list[GroundStationReservationListItem] = Field(alias="reservationList")
    """List of ground station reservations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token to be used in a subsequent ListGroundStationReservations call to retrieve the next page of results."""


class ListGroundStationReservationsResponseDict(TypedDict):
    reservation_list: list[GroundStationReservationListItemDict]
    next_token: NotRequired[str]
