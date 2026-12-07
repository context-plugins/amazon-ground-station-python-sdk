from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aggregate_status import AggregateStatus, AggregateStatusDict
from .component_status_data import ComponentStatusData, ComponentStatusDataDict


class AgentRequestUpdateAgentStatus(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """GUID of agent task."""

    aggregate_status: AggregateStatus = Field(alias="aggregateStatus")
    component_statuses: list[ComponentStatusData] = Field(alias="componentStatuses")
    """List of component statuses for agent."""


class AgentRequestUpdateAgentStatusDict(TypedDict):
    task_id: str
    aggregate_status: AggregateStatusDict
    component_statuses: list[ComponentStatusDataDict]
