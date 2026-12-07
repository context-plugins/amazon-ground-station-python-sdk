from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataflowEndpointGroupIdResponse(SdkBaseModel):
    dataflow_endpoint_group_id: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupId")
    """UUID of a dataflow endpoint group."""


class DataflowEndpointGroupIdResponseDict(TypedDict):
    dataflow_endpoint_group_id: NotRequired[str]
