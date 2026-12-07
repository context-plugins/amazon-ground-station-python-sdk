from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .downlink_dataflow_details import DownlinkDataflowDetails, DownlinkDataflowDetailsDict
from .enums.agent_status_downlink_aws_ground_station_agent_endpoint_details import (
    AgentStatusDownlinkAwsGroundStationAgentEndpointDetailsOrStr,
)
from .enums.audit_results_downlink_aws_ground_station_agent_endpoint_details import (
    AuditResultsDownlinkAwsGroundStationAgentEndpointDetailsOrStr,
)


class DownlinkAwsGroundStationAgentEndpointDetails(SdkBaseModel):
    name: str
    """Downlink dataflow endpoint name"""

    dataflow_details: DownlinkDataflowDetails = Field(alias="dataflowDetails")
    """Exactly one member is set."""

    agent_status: Optional[AgentStatusDownlinkAwsGroundStationAgentEndpointDetailsOrStr] = Field(
        default=UNSET, alias="agentStatus"
    )
    """Status of the agent associated with the downlink dataflow endpoint"""

    audit_results: Optional[AuditResultsDownlinkAwsGroundStationAgentEndpointDetailsOrStr] = Field(
        default=UNSET, alias="auditResults"
    )
    """Health audit results for the downlink dataflow endpoint"""


class DownlinkAwsGroundStationAgentEndpointDetailsDict(TypedDict):
    name: str
    dataflow_details: DownlinkDataflowDetailsDict
    agent_status: NotRequired[AgentStatusDownlinkAwsGroundStationAgentEndpointDetailsOrStr]
    audit_results: NotRequired[AuditResultsDownlinkAwsGroundStationAgentEndpointDetailsOrStr]
