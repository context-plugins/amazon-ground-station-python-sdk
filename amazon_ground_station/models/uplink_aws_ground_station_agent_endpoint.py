from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .uplink_dataflow_details import UplinkDataflowDetails, UplinkDataflowDetailsDict


class UplinkAwsGroundStationAgentEndpoint(SdkBaseModel):
    name: str
    """Uplink dataflow endpoint name"""

    dataflow_details: UplinkDataflowDetails = Field(alias="dataflowDetails")
    """Exactly one member is set."""


class UplinkAwsGroundStationAgentEndpointDict(TypedDict):
    name: str
    dataflow_details: UplinkDataflowDetailsDict
