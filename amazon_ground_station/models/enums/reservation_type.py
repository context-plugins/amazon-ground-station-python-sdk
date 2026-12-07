from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationType(str, Enum):
    """Type of a ground station reservation."""

    MAINTENANCE = "MAINTENANCE"
    CONTACT = "CONTACT"

    __str__ = str.__str__


ReservationTypeOrStr: TypeAlias = Annotated[ReservationType | str, open_enum_validator(ReservationType)]
