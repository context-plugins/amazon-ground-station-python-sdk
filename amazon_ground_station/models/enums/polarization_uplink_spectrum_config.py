from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolarizationUplinkSpectrumConfig(str, Enum):
    """Polarization of an uplink spectral Config. Capturing both "RIGHT_HAND" and "LEFT_HAND" polarization requires two
    separate configs."""

    RIGHT_HAND = "RIGHT_HAND"
    LEFT_HAND = "LEFT_HAND"
    NONE = "NONE"

    __str__ = str.__str__


PolarizationUplinkSpectrumConfigOrStr: TypeAlias = Annotated[
    PolarizationUplinkSpectrumConfig | str, open_enum_validator(PolarizationUplinkSpectrumConfig)
]
