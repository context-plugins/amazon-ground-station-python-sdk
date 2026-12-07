from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationTypeListGroundStationReservations(str, Enum):
    MAINTENANCE = "MAINTENANCE"
    CONTACT = "CONTACT"

    __str__ = str.__str__


ReservationTypeListGroundStationReservationsOrStr: TypeAlias = Annotated[
    ReservationTypeListGroundStationReservations | str,
    open_enum_validator(ReservationTypeListGroundStationReservations),
]
