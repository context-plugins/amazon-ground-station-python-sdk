from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EphemerisRequestUpdateEphemeris(SdkBaseModel):
    enabled: bool
    """Enable or disable the ephemeris. Changing this value doesn't require re-validation."""

    name: Optional[str] = UNSET
    """A name that you can use to identify the ephemeris."""

    priority: Optional[int] = UNSET
    """A priority score that determines which ephemeris to use when multiple ephemerides overlap. Higher numbers take
    precedence. The default is 1. Must be 1 or greater."""


class EphemerisRequestUpdateEphemerisDict(TypedDict):
    enabled: bool
    name: NotRequired[str]
    priority: NotRequired[int]
