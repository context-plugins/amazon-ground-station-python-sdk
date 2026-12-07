from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataflowEndpointConfig(SdkBaseModel):
    dataflow_endpoint_name: str = Field(alias="dataflowEndpointName")
    """Name of a dataflow endpoint."""

    dataflow_endpoint_region: Optional[str] = Field(default=UNSET, alias="dataflowEndpointRegion")
    """Region of a dataflow endpoint."""


class DataflowEndpointConfigDict(TypedDict):
    dataflow_endpoint_name: str
    dataflow_endpoint_region: NotRequired[str]
