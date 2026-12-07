from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Unit(str, Enum):
    """Elevation angle units."""

    DEGREE_ANGLE = "DEGREE_ANGLE"
    RADIAN = "RADIAN"

    __str__ = str.__str__


UnitOrStr: TypeAlias = Annotated[Unit | str, open_enum_validator(Unit)]
