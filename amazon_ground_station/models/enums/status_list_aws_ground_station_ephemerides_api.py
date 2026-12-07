from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAwsGroundStationEphemeridesApi(str, Enum):
    VALIDATING = "VALIDATING"
    INVALID = "INVALID"
    ERROR = "ERROR"
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


StatusListAwsGroundStationEphemeridesApiOrStr: TypeAlias = Annotated[
    StatusListAwsGroundStationEphemeridesApi | str, open_enum_validator(StatusListAwsGroundStationEphemeridesApi)
]
