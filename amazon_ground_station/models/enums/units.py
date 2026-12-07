from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Units(str, Enum):
    """Frequency units."""

    G_HZ = "GHz"
    M_HZ = "MHz"
    K_HZ = "kHz"

    __str__ = str.__str__


UnitsOrStr: TypeAlias = Annotated[Units | str, open_enum_validator(Units)]
