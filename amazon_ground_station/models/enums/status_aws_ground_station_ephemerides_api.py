from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsGroundStationEphemeridesApi(str, Enum):
    """The status of the ephemeris."""

    VALIDATING = "VALIDATING"
    INVALID = "INVALID"
    ERROR = "ERROR"
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusAwsGroundStationEphemeridesApiOrStr: TypeAlias = Annotated[
    StatusAwsGroundStationEphemeridesApi | str, open_enum_validator(StatusAwsGroundStationEphemeridesApi)
]
