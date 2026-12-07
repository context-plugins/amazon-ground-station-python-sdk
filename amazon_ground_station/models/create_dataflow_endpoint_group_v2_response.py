from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDataflowEndpointGroupV2Response(SdkBaseModel):
    dataflow_endpoint_group_id: Optional[str] = Field(default=UNSET, alias="dataflowEndpointGroupId")
    """Dataflow endpoint group ID"""


class CreateDataflowEndpointGroupV2ResponseDict(TypedDict):
    dataflow_endpoint_group_id: NotRequired[str]
