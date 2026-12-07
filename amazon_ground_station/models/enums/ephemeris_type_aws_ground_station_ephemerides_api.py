from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EphemerisTypeAwsGroundStationEphemeridesApi(str, Enum):
    """The type of ephemeris."""

    TLE = "TLE"
    OEM = "OEM"
    AZ_EL = "AZ_EL"
    SERVICE_MANAGED = "SERVICE_MANAGED"

    __str__ = str.__str__


EphemerisTypeAwsGroundStationEphemeridesApiOrStr: TypeAlias = Annotated[
    EphemerisTypeAwsGroundStationEphemeridesApi | str, open_enum_validator(EphemerisTypeAwsGroundStationEphemeridesApi)
]
