from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataflow_endpoint_list_item import DataflowEndpointListItem, DataflowEndpointListItemDict


class ListDataflowEndpointGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListDataflowEndpointGroups call. Used to get the next page of
    results."""

    dataflow_endpoint_group_list: Optional[list[DataflowEndpointListItem]] = Field(
        default=UNSET, alias="dataflowEndpointGroupList"
    )
    """A list of dataflow endpoint groups."""


class ListDataflowEndpointGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    dataflow_endpoint_group_list: NotRequired[list[DataflowEndpointListItemDict]]
