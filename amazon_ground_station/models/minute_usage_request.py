from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MinuteUsageRequest(SdkBaseModel):
    month: int
    """The month being requested, with a value of 1-12."""

    year: int
    """The year being requested, in the format of YYYY."""


class MinuteUsageRequestDict(TypedDict):
    month: int
    year: int
