from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connection_details import ConnectionDetails, ConnectionDetailsDict
from .ranged_connection_details import RangedConnectionDetails, RangedConnectionDetailsDict


class UplinkConnectionDetails(SdkBaseModel):
    ingress_address_and_port: ConnectionDetails = Field(alias="ingressAddressAndPort")
    agent_ip_and_port_address: RangedConnectionDetails = Field(alias="agentIpAndPortAddress")


class UplinkConnectionDetailsDict(TypedDict):
    ingress_address_and_port: ConnectionDetailsDict
    agent_ip_and_port_address: RangedConnectionDetailsDict
