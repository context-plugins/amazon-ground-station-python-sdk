from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DecodeConfig(SdkBaseModel):
    unvalidated_json: str = Field(alias="unvalidatedJSON")
    """Unvalidated JSON of a decode Config."""


class DecodeConfigDict(TypedDict):
    unvalidated_json: str
