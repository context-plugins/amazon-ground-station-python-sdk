from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataflowEndpointListItem(SdkBaseModel):
    dataflow_endpoint_group_id: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupId")
    """UUID of a dataflow endpoint group."""

    dataflow_endpoint_group_arn: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupArn")
    """ARN of a dataflow endpoint group."""


class DataflowEndpointListItemDict(TypedDict):
    dataflow_endpoint_group_id: NotRequired[str]
    dataflow_endpoint_group_arn: NotRequired[str]
