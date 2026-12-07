from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .uplink_connection_details import UplinkConnectionDetails, UplinkConnectionDetailsDict


class UplinkDataflowDetails(SdkBaseModel):
    """Exactly one member is set."""

    agent_connection_details: Optional[UplinkConnectionDetails] = Field(default=UNSET, alias="agentConnectionDetails")


class UplinkDataflowDetailsDict(TypedDict):
    agent_connection_details: NotRequired[UplinkConnectionDetailsDict]
