from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .downlink_dataflow_details import DownlinkDataflowDetails, DownlinkDataflowDetailsDict


class DownlinkAwsGroundStationAgentEndpoint(SdkBaseModel):
    name: str
    """Downlink dataflow endpoint name"""

    dataflow_details: DownlinkDataflowDetails = Field(alias="dataflowDetails")
    """Exactly one member is set."""


class DownlinkAwsGroundStationAgentEndpointDict(TypedDict):
    name: str
    dataflow_details: DownlinkDataflowDetailsDict
