from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateAgentStatusResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """UUID of updated agent."""


class UpdateAgentStatusResponseDict(TypedDict):
    agent_id: str
