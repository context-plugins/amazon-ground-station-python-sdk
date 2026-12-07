from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ephemeris_description import EphemerisDescription, EphemerisDescriptionDict


class EphemerisTypeDescription(SdkBaseModel):
    """Exactly one member is set."""

    tle: Optional[EphemerisDescription] = UNSET
    oem: Optional[EphemerisDescription] = UNSET
    az_el: Optional[EphemerisDescription] = Field(default=UNSET, alias="azEl")


class EphemerisTypeDescriptionDict(TypedDict):
    tle: NotRequired[EphemerisDescriptionDict]
    oem: NotRequired[EphemerisDescriptionDict]
    az_el: NotRequired[EphemerisDescriptionDict]
