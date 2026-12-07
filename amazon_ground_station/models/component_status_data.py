from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_component_status_data import StatusComponentStatusDataOrStr


class ComponentStatusData(SdkBaseModel):
    component_type: str = Field(alias="componentType")
    """The Component type."""

    capability_arn: str = Field(alias="capabilityArn")
    """Capability ARN of the component."""

    status: StatusComponentStatusDataOrStr
    """Component status."""

    bytes_sent: Optional[int] = Field(default=UNSET, alias="bytesSent")
    """Bytes sent by the component."""

    bytes_received: Optional[int] = Field(default=UNSET, alias="bytesReceived")
    """Bytes received by the component."""

    packets_dropped: Optional[int] = Field(default=UNSET, alias="packetsDropped")
    """Packets dropped by component."""

    dataflow_id: str = Field(alias="dataflowId")
    """Dataflow UUID associated with the component."""


class ComponentStatusDataDict(TypedDict):
    component_type: str
    capability_arn: str
    status: StatusComponentStatusDataOrStr
    bytes_sent: NotRequired[int]
    bytes_received: NotRequired[int]
    packets_dropped: NotRequired[int]
    dataflow_id: str
