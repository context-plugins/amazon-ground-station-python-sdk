from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_endpoint_details import CreateEndpointDetails, CreateEndpointDetailsDict


class DataflowEndpointGroupV2Request(SdkBaseModel):
    endpoints: list[CreateEndpointDetails]
    """Dataflow endpoint group's endpoint definitions"""

    contact_pre_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPrePassDurationSeconds")
    """Amount of time, in seconds, before a contact starts that the Ground Station Dataflow Endpoint Group will be in a
    PREPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the PREPASS state."""

    contact_post_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPostPassDurationSeconds")
    """Amount of time, in seconds, after a contact ends that the Ground Station Dataflow Endpoint Group will be in a
    POSTPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the POSTPASS state."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags of a V2 dataflow endpoint group."""


class DataflowEndpointGroupV2RequestDict(TypedDict):
    endpoints: list[CreateEndpointDetailsDict]
    contact_pre_pass_duration_seconds: NotRequired[int]
    contact_post_pass_duration_seconds: NotRequired[int]
    tags: NotRequired[dict[str, str]]
