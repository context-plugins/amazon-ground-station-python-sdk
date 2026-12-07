from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_details import EndpointDetails, EndpointDetailsDict


class GetDataflowEndpointGroupResponse(SdkBaseModel):
    dataflow_endpoint_group_id: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupId")
    """UUID of a dataflow endpoint group."""

    dataflow_endpoint_group_arn: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupArn")
    """ARN of a dataflow endpoint group."""

    endpoints_details: Optional[list[EndpointDetails]] = Field(default=UNSET, alias="endpointsDetails")
    """Details of a dataflow endpoint."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a dataflow endpoint group."""

    contact_pre_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPrePassDurationSeconds")
    """Amount of time, in seconds, before a contact starts that the Ground Station Dataflow Endpoint Group will be in a
    PREPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the PREPASS state."""

    contact_post_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPostPassDurationSeconds")
    """Amount of time, in seconds, after a contact ends that the Ground Station Dataflow Endpoint Group will be in a
    POSTPASS state. A Ground Station Dataflow Endpoint Group State Change event will be emitted when the Dataflow
    Endpoint Group enters and exits the POSTPASS state."""


class GetDataflowEndpointGroupResponseDict(TypedDict):
    dataflow_endpoint_group_id: NotRequired[str]
    dataflow_endpoint_group_arn: NotRequired[str]
    endpoints_details: NotRequired[list[EndpointDetailsDict]]
    tags: NotRequired[dict[str, str]]
    contact_pre_pass_duration_seconds: NotRequired[int]
    contact_post_pass_duration_seconds: NotRequired[int]
