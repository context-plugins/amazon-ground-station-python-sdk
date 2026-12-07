from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_version import ComponentVersion, ComponentVersionDict


class AgentDetails(SdkBaseModel):
    agent_version: str = Field(alias="agentVersion")
    """Current agent version."""

    instance_id: str = Field(alias="instanceId")
    """ID of EC2 instance agent is running on."""

    instance_type: str = Field(alias="instanceType")
    """Type of EC2 instance agent is running on."""

    reserved_cpu_cores: Optional[list[int]] = Field(default=UNSET, alias="reservedCpuCores")
    """This field should not be used. Use agentCpuCores instead. List of CPU cores reserved for processes other than the
    agent running on the EC2 instance."""

    agent_cpu_cores: Optional[list[int]] = Field(default=UNSET, alias="agentCpuCores")
    """List of CPU cores reserved for the agent."""

    component_versions: list[ComponentVersion] = Field(alias="componentVersions")
    """List of versions being used by agent components."""


class AgentDetailsDict(TypedDict):
    agent_version: str
    instance_id: str
    instance_type: str
    reserved_cpu_cores: NotRequired[list[int]]
    agent_cpu_cores: NotRequired[list[int]]
    component_versions: list[ComponentVersionDict]
