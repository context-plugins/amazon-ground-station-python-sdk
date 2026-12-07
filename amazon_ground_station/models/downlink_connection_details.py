from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connection_details import ConnectionDetails, ConnectionDetailsDict
from .ranged_connection_details import RangedConnectionDetails, RangedConnectionDetailsDict


class DownlinkConnectionDetails(SdkBaseModel):
    agent_ip_and_port_address: RangedConnectionDetails = Field(alias="agentIpAndPortAddress")
    egress_address_and_port: ConnectionDetails = Field(alias="egressAddressAndPort")


class DownlinkConnectionDetailsDict(TypedDict):
    agent_ip_and_port_address: RangedConnectionDetailsDict
    egress_address_and_port: ConnectionDetailsDict
