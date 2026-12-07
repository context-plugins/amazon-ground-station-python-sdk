from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Autotrack(str, Enum):
    """Current setting for autotrack."""

    REQUIRED = "REQUIRED"
    PREFERRED = "PREFERRED"
    REMOVED = "REMOVED"

    __str__ = str.__str__


AutotrackOrStr: TypeAlias = Annotated[Autotrack | str, open_enum_validator(Autotrack)]
