from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_details import AgentDetails, AgentDetailsDict
from .discovery_data import DiscoveryData, DiscoveryDataDict


class AgentRequest(SdkBaseModel):
    discovery_data: DiscoveryData = Field(alias="discoveryData")
    agent_details: AgentDetails = Field(alias="agentDetails")
    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to an Agent."""


class AgentRequestDict(TypedDict):
    discovery_data: DiscoveryDataDict
    agent_details: AgentDetailsDict
    tags: NotRequired[dict[str, str]]
