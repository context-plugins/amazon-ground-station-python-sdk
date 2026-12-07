from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .downlink_connection_details import DownlinkConnectionDetails, DownlinkConnectionDetailsDict


class DownlinkDataflowDetails(SdkBaseModel):
    """Exactly one member is set."""

    agent_connection_details: Optional[DownlinkConnectionDetails] = Field(default=UNSET, alias="agentConnectionDetails")


class DownlinkDataflowDetailsDict(TypedDict):
    agent_connection_details: NotRequired[DownlinkConnectionDetailsDict]
