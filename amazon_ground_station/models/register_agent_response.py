from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterAgentResponse(SdkBaseModel):
    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """UUID of registered agent."""


class RegisterAgentResponseDict(TypedDict):
    agent_id: NotRequired[str]
