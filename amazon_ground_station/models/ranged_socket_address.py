from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .integer_range import IntegerRange, IntegerRangeDict


class RangedSocketAddress(SdkBaseModel):
    name: str
    """IPv4 socket address."""

    port_range: IntegerRange = Field(alias="portRange")


class RangedSocketAddressDict(TypedDict):
    name: str
    port_range: IntegerRangeDict
