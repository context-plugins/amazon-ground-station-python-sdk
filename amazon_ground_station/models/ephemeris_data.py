from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .az_el_ephemeris import AzElEphemeris, AzElEphemerisDict
from .oem_ephemeris import OemEphemeris, OemEphemerisDict
from .tle_ephemeris import TleEphemeris, TleEphemerisDict


class EphemerisData(SdkBaseModel):
    """Exactly one member is set."""

    tle: Optional[TleEphemeris] = UNSET
    oem: Optional[OemEphemeris] = UNSET
    az_el: Optional[AzElEphemeris] = Field(default=UNSET, alias="azEl")


class EphemerisDataDict(TypedDict):
    tle: NotRequired[TleEphemerisDict]
    oem: NotRequired[OemEphemerisDict]
    az_el: NotRequired[AzElEphemerisDict]
