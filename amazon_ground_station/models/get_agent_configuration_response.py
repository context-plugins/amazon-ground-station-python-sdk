from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAgentConfigurationResponse(SdkBaseModel):
    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """UUID of agent."""

    tasking_document: Optional[str] = Field(default=UNSET, alias="taskingDocument")
    """Tasking document for agent."""


class GetAgentConfigurationResponseDict(TypedDict):
    agent_id: NotRequired[str]
    tasking_document: NotRequired[str]
