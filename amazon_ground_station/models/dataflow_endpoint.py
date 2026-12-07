from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_ground_station_contact_api import StatusAwsGroundStationContactApiOrStr
from .socket_address import SocketAddress, SocketAddressDict


class DataflowEndpoint(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name of a dataflow endpoint."""

    address: Optional[SocketAddress] = UNSET
    status: Optional[StatusAwsGroundStationContactApiOrStr] = UNSET
    """Status of a dataflow endpoint."""

    mtu: Optional[int] = UNSET
    """Maximum transmission unit (MTU) size in bytes of a dataflow endpoint."""


class DataflowEndpointDict(TypedDict):
    name: NotRequired[str]
    address: NotRequired[SocketAddressDict]
    status: NotRequired[StatusAwsGroundStationContactApiOrStr]
    mtu: NotRequired[int]
