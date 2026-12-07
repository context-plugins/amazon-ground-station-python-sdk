from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .downlink_aws_ground_station_agent_endpoint import (
    DownlinkAwsGroundStationAgentEndpoint,
    DownlinkAwsGroundStationAgentEndpointDict,
)
from .uplink_aws_ground_station_agent_endpoint import (
    UplinkAwsGroundStationAgentEndpoint,
    UplinkAwsGroundStationAgentEndpointDict,
)


class CreateEndpointDetails(SdkBaseModel):
    """Exactly one member is set."""

    uplink_aws_ground_station_agent_endpoint: Optional[UplinkAwsGroundStationAgentEndpoint] = Field(
        default=UNSET, alias="uplinkAwsGroundStationAgentEndpoint"
    )
    downlink_aws_ground_station_agent_endpoint: Optional[DownlinkAwsGroundStationAgentEndpoint] = Field(
        default=UNSET, alias="downlinkAwsGroundStationAgentEndpoint"
    )


class CreateEndpointDetailsDict(TypedDict):
    uplink_aws_ground_station_agent_endpoint: NotRequired[UplinkAwsGroundStationAgentEndpointDict]
    downlink_aws_ground_station_agent_endpoint: NotRequired[DownlinkAwsGroundStationAgentEndpointDict]
