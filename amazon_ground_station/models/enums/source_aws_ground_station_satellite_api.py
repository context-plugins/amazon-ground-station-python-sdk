from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceAwsGroundStationSatelliteApi(str, Enum):
    """The EphemerisSource that generated a given ephemeris."""

    CUSTOMER_PROVIDED = "CUSTOMER_PROVIDED"
    SPACE_TRACK = "SPACE_TRACK"

    __str__ = str.__str__


SourceAwsGroundStationSatelliteApiOrStr: TypeAlias = Annotated[
    SourceAwsGroundStationSatelliteApi | str, open_enum_validator(SourceAwsGroundStationSatelliteApi)
]
