from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EphemerisType(str, Enum):
    """Type of ephemeris."""

    TLE = "TLE"
    OEM = "OEM"
    AZ_EL = "AZ_EL"
    SERVICE_MANAGED = "SERVICE_MANAGED"

    __str__ = str.__str__


EphemerisTypeOrStr: TypeAlias = Annotated[EphemerisType | str, open_enum_validator(EphemerisType)]
