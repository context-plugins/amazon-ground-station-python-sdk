from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_reservation_details import ContactReservationDetails, ContactReservationDetailsDict
from .maintenance_reservation_details import MaintenanceReservationDetails, MaintenanceReservationDetailsDict


class ReservationDetails(SdkBaseModel):
    """Exactly one member is set."""

    maintenance: Optional[MaintenanceReservationDetails] = UNSET
    contact: Optional[ContactReservationDetails] = UNSET


class ReservationDetailsDict(TypedDict):
    maintenance: NotRequired[MaintenanceReservationDetailsDict]
    contact: NotRequired[ContactReservationDetailsDict]
