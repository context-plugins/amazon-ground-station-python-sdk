from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsGroundStationContactApi(str, Enum):
    """Status of a dataflow endpoint."""

    CREATED = "created"
    CREATING = "creating"
    DELETED = "deleted"
    DELETING = "deleting"
    FAILED = "failed"

    __str__ = str.__str__


StatusAwsGroundStationContactApiOrStr: TypeAlias = Annotated[
    StatusAwsGroundStationContactApi | str, open_enum_validator(StatusAwsGroundStationContactApi)
]
