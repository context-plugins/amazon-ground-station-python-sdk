from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EphemerisTypeEphemeridesRequest(str, Enum):
    """Filter ephemerides by type. If not specified, all ephemeris types will be returned."""

    TLE = "TLE"
    OEM = "OEM"
    AZ_EL = "AZ_EL"
    SERVICE_MANAGED = "SERVICE_MANAGED"

    __str__ = str.__str__


EphemerisTypeEphemeridesRequestOrStr: TypeAlias = Annotated[
    EphemerisTypeEphemeridesRequest | str, open_enum_validator(EphemerisTypeEphemeridesRequest)
]
