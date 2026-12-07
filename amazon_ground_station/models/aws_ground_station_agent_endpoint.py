from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_details import ConnectionDetails, ConnectionDetailsDict
from .enums.agent_status import AgentStatusOrStr
from .enums.audit_results import AuditResultsOrStr
from .ranged_connection_details import RangedConnectionDetails, RangedConnectionDetailsDict


class AwsGroundStationAgentEndpoint(SdkBaseModel):
    name: str
    """Name string associated with AgentEndpoint. Used as a human-readable identifier for AgentEndpoint."""

    egress_address: ConnectionDetails = Field(alias="egressAddress")
    ingress_address: RangedConnectionDetails = Field(alias="ingressAddress")
    agent_status: Optional[AgentStatusOrStr] = Field(default=UNSET, alias="agentStatus")
    """The status of AgentEndpoint."""

    audit_results: Optional[AuditResultsOrStr] = Field(default=UNSET, alias="auditResults")
    """The results of the audit."""


class AwsGroundStationAgentEndpointDict(TypedDict):
    name: str
    egress_address: ConnectionDetailsDict
    ingress_address: RangedConnectionDetailsDict
    agent_status: NotRequired[AgentStatusOrStr]
    audit_results: NotRequired[AuditResultsOrStr]
