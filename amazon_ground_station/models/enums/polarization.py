from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Polarization(str, Enum):
    """Polarization of a spectral Config. Capturing both "RIGHT_HAND" and "LEFT_HAND" polarization requires two separate
    configs."""

    RIGHT_HAND = "RIGHT_HAND"
    LEFT_HAND = "LEFT_HAND"
    NONE = "NONE"

    __str__ = str.__str__


PolarizationOrStr: TypeAlias = Annotated[Polarization | str, open_enum_validator(Polarization)]
