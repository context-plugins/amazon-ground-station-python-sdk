from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AntennaDemodDecodeDetails(SdkBaseModel):
    output_node: Optional[str] = Field(default=UNSET, alias="outputNode")
    """Name of an antenna demod decode output node used in a contact."""


class AntennaDemodDecodeDetailsDict(TypedDict):
    output_node: NotRequired[str]
