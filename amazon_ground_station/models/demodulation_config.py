from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DemodulationConfig(SdkBaseModel):
    unvalidated_json: str = Field(alias="unvalidatedJSON")
    """Unvalidated JSON of a demodulation Config."""


class DemodulationConfigDict(TypedDict):
    unvalidated_json: str
