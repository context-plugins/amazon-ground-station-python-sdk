from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ranged_socket_address import RangedSocketAddress, RangedSocketAddressDict


class RangedConnectionDetails(SdkBaseModel):
    socket_address: RangedSocketAddress = Field(alias="socketAddress")
    mtu: Optional[int] = UNSET
    """Maximum transmission unit (MTU) size in bytes of a dataflow endpoint."""


class RangedConnectionDetailsDict(TypedDict):
    socket_address: RangedSocketAddressDict
    mtu: NotRequired[int]
