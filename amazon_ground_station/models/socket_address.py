from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SocketAddress(SdkBaseModel):
    name: str
    """Name of a socket address."""

    port: int
    """Port of a socket address."""


class SocketAddressDict(TypedDict):
    name: str
    port: int
