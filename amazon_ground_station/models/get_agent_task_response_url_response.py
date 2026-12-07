from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAgentTaskResponseUrlResponse(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """UUID of the agent."""

    task_id: str = Field(alias="taskId")
    """GUID of the agent task."""

    presigned_log_url: str = Field(alias="presignedLogUrl")
    """Presigned URL for uploading agent task response logs."""


class GetAgentTaskResponseUrlResponseDict(TypedDict):
    agent_id: str
    task_id: str
    presigned_log_url: str
