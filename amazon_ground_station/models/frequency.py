from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.units import UnitsOrStr


class Frequency(SdkBaseModel):
    value: float
    """Frequency value. Valid values are between 2200 to 2300 MHz and 7750 to 8400 MHz for downlink and 2025 to 2120 MHz
    for uplink."""

    units: UnitsOrStr
    """Frequency units."""


class FrequencyDict(TypedDict):
    value: float
    units: UnitsOrStr
