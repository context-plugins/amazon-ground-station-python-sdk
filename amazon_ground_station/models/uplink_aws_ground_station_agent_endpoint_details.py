from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.agent_status_uplink_aws_ground_station_agent_endpoint_details import (
    AgentStatusUplinkAwsGroundStationAgentEndpointDetailsOrStr,
)
from .enums.audit_results_uplink_aws_ground_station_agent_endpoint_details import (
    AuditResultsUplinkAwsGroundStationAgentEndpointDetailsOrStr,
)
from .uplink_dataflow_details import UplinkDataflowDetails, UplinkDataflowDetailsDict


class UplinkAwsGroundStationAgentEndpointDetails(SdkBaseModel):
    name: str
    """Uplink dataflow endpoint name"""

    dataflow_details: UplinkDataflowDetails = Field(alias="dataflowDetails")
    """Exactly one member is set."""

    agent_status: Optional[AgentStatusUplinkAwsGroundStationAgentEndpointDetailsOrStr] = Field(
        default=UNSET, alias="agentStatus"
    )
    """Status of the agent associated with the uplink dataflow endpoint"""

    audit_results: Optional[AuditResultsUplinkAwsGroundStationAgentEndpointDetailsOrStr] = Field(
        default=UNSET, alias="auditResults"
    )
    """Health audit results for the uplink dataflow endpoint"""


class UplinkAwsGroundStationAgentEndpointDetailsDict(TypedDict):
    name: str
    dataflow_details: UplinkDataflowDetailsDict
    agent_status: NotRequired[AgentStatusUplinkAwsGroundStationAgentEndpointDetailsOrStr]
    audit_results: NotRequired[AuditResultsUplinkAwsGroundStationAgentEndpointDetailsOrStr]
