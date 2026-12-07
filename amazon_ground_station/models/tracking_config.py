from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.autotrack import AutotrackOrStr


class TrackingConfig(SdkBaseModel):
    autotrack: AutotrackOrStr
    """Current setting for autotrack."""


class TrackingConfigDict(TypedDict):
    autotrack: AutotrackOrStr
