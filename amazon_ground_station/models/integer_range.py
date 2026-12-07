from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntegerRange(SdkBaseModel):
    minimum: int
    """A minimum value."""

    maximum: int
    """A maximum value."""


class IntegerRangeDict(TypedDict):
    minimum: int
    maximum: int
