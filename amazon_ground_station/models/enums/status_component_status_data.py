from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusComponentStatusData(str, Enum):
    """Component status."""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusComponentStatusDataOrStr: TypeAlias = Annotated[
    StatusComponentStatusData | str, open_enum_validator(StatusComponentStatusData)
]
