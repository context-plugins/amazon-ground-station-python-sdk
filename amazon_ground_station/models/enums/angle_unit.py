from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AngleUnit(str, Enum):
    """The unit of measure for azimuth and elevation angles. All angles in all segments must use the same unit."""

    DEGREE_ANGLE = "DEGREE_ANGLE"
    RADIAN = "RADIAN"

    __str__ = str.__str__


AngleUnitOrStr: TypeAlias = Annotated[AngleUnit | str, open_enum_validator(AngleUnit)]
