from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .socket_address import SocketAddress, SocketAddressDict


class ConnectionDetails(SdkBaseModel):
    socket_address: SocketAddress = Field(alias="socketAddress")
    mtu: Optional[int] = UNSET
    """Maximum transmission unit (MTU) size in bytes of a dataflow endpoint."""


class ConnectionDetailsDict(TypedDict):
    socket_address: SocketAddressDict
    mtu: NotRequired[int]
