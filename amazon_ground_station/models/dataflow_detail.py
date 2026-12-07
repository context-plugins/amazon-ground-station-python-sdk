from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .source import Source, SourceDict


class DataflowDetail(SdkBaseModel):
    source: Optional[Source] = UNSET
    destination: Optional[Destination] = UNSET
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message for a dataflow."""


class DataflowDetailDict(TypedDict):
    source: NotRequired[SourceDict]
    destination: NotRequired[DestinationDict]
    error_message: NotRequired[str]
