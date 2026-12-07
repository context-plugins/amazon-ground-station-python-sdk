from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusContactVersion(str, Enum):
    """Status of the contact version."""

    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    SUPERSEDED = "SUPERSEDED"
    FAILED_TO_UPDATE = "FAILED_TO_UPDATE"

    __str__ = str.__str__


StatusContactVersionOrStr: TypeAlias = Annotated[StatusContactVersion | str, open_enum_validator(StatusContactVersion)]
