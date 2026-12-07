from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitsFrequencyBandwidth(str, Enum):
    """Frequency bandwidth units."""

    G_HZ = "GHz"
    M_HZ = "MHz"
    K_HZ = "kHz"

    __str__ = str.__str__


UnitsFrequencyBandwidthOrStr: TypeAlias = Annotated[
    UnitsFrequencyBandwidth | str, open_enum_validator(UnitsFrequencyBandwidth)
]
