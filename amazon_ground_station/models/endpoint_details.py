from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ground_station_agent_endpoint import AwsGroundStationAgentEndpoint, AwsGroundStationAgentEndpointDict
from .dataflow_endpoint import DataflowEndpoint, DataflowEndpointDict
from .downlink_aws_ground_station_agent_endpoint_details import (
    DownlinkAwsGroundStationAgentEndpointDetails,
    DownlinkAwsGroundStationAgentEndpointDetailsDict,
)
from .enums.health_reason import HealthReasonOrStr
from .enums.health_status import HealthStatusOrStr
from .security_details import SecurityDetails, SecurityDetailsDict
from .uplink_aws_ground_station_agent_endpoint_details import (
    UplinkAwsGroundStationAgentEndpointDetails,
    UplinkAwsGroundStationAgentEndpointDetailsDict,
)


class EndpointDetails(SdkBaseModel):
    security_details: Optional[SecurityDetails] = Field(default=UNSET, alias="securityDetails")
    endpoint: Optional[DataflowEndpoint] = UNSET
    aws_ground_station_agent_endpoint: Optional[AwsGroundStationAgentEndpoint] = Field(
        default=UNSET, alias="awsGroundStationAgentEndpoint"
    )
    uplink_aws_ground_station_agent_endpoint: Optional[UplinkAwsGroundStationAgentEndpointDetails] = Field(
        default=UNSET, alias="uplinkAwsGroundStationAgentEndpoint"
    )
    downlink_aws_ground_station_agent_endpoint: Optional[DownlinkAwsGroundStationAgentEndpointDetails] = Field(
        default=UNSET, alias="downlinkAwsGroundStationAgentEndpoint"
    )
    health_status: Optional[HealthStatusOrStr] = Field(default=UNSET, alias="healthStatus")
    """A dataflow endpoint health status. This field is ignored when calling CreateDataflowEndpointGroup."""

    health_reasons: Optional[list[HealthReasonOrStr]] = Field(default=UNSET, alias="healthReasons")
    """Health reasons for a dataflow endpoint. This field is ignored when calling CreateDataflowEndpointGroup."""


class EndpointDetailsDict(TypedDict):
    security_details: NotRequired[SecurityDetailsDict]
    endpoint: NotRequired[DataflowEndpointDict]
    aws_ground_station_agent_endpoint: NotRequired[AwsGroundStationAgentEndpointDict]
    uplink_aws_ground_station_agent_endpoint: NotRequired[UplinkAwsGroundStationAgentEndpointDetailsDict]
    downlink_aws_ground_station_agent_endpoint: NotRequired[DownlinkAwsGroundStationAgentEndpointDetailsDict]
    health_status: NotRequired[HealthStatusOrStr]
    health_reasons: NotRequired[list[HealthReasonOrStr]]
