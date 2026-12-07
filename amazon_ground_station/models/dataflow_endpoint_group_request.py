from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_details import EndpointDetails, EndpointDetailsDict


class DataflowEndpointGroupRequest(SdkBaseModel):
    endpoint_details: list[EndpointDetails] = Field(alias="endpointDetails")
    """Endpoint details of each endpoint in the dataflow endpoint group. All dataflow endpoints within a single dataflow
    endpoint group must be of the same type. You cannot mix AWS Ground Station Agent endpoints with Dataflow endpoints
    in the same group. If your use case requires both types of endpoints, you must create separate dataflow endpoint
    groups for each type."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags of a dataflow endpoint group."""

    contact_pre_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPrePassDurationSeconds")
    """Amount of time, in seconds, before a contact starts that the Ground Station Dataflow Endpoint Group will be in a
    PREPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the PREPASS state."""

    contact_post_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPostPassDurationSeconds")
    """Amount of time, in seconds, after a contact ends that the Ground Station Dataflow Endpoint Group will be in a
    POSTPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the POSTPASS state."""


class DataflowEndpointGroupRequestDict(TypedDict):
    endpoint_details: list[EndpointDetailsDict]
    tags: NotRequired[dict[str, str]]
    contact_pre_pass_duration_seconds: NotRequired[int]
    contact_post_pass_duration_seconds: NotRequired[int]
