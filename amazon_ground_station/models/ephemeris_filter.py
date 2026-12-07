from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .az_el_ephemeris_filter import AzElEphemerisFilter, AzElEphemerisFilterDict


class EphemerisFilter(SdkBaseModel):
    """Exactly one member is set."""

    az_el: Optional[AzElEphemerisFilter] = Field(default=UNSET, alias="azEl")


class EphemerisFilterDict(TypedDict):
    az_el: NotRequired[AzElEphemerisFilterDict]
