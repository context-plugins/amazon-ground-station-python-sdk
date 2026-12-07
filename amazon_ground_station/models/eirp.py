from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Eirp(SdkBaseModel):
    value: float
    """Value of an EIRP. Valid values are between 20.0 to 50.0 dBW."""

    units: Literal["dBW"] = "dBW"
    """Units of an EIRP."""


class EirpDict(TypedDict):
    value: float
    units: Literal["dBW"]
