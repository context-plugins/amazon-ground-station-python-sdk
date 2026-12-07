from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.unit import UnitOrStr


class Elevation(SdkBaseModel):
    value: float
    """Elevation angle value."""

    unit: UnitOrStr
    """Elevation angle units."""


class ElevationDict(TypedDict):
    value: float
    unit: UnitOrStr
