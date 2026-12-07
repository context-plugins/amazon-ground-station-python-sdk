from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reservation_type import ReservationTypeOrStr
from .reservation_details import ReservationDetails, ReservationDetailsDict


class GroundStationReservationListItem(SdkBaseModel):
    reservation_type: ReservationTypeOrStr = Field(alias="reservationType")
    """Type of a ground station reservation."""

    ground_station_id: str = Field(alias="groundStationId")
    """ID of a ground station."""

    antenna_name: str = Field(alias="antennaName")
    """Name of an antenna."""

    start_time: str = Field(alias="startTime")
    """Start time of a ground station reservation in UTC."""

    end_time: str = Field(alias="endTime")
    """End time of a ground station reservation in UTC."""

    reservation_details: ReservationDetails = Field(alias="reservationDetails")
    """Exactly one member is set."""


class GroundStationReservationListItemDict(TypedDict):
    reservation_type: ReservationTypeOrStr
    ground_station_id: str
    antenna_name: str
    start_time: str
    end_time: str
    reservation_details: ReservationDetailsDict
