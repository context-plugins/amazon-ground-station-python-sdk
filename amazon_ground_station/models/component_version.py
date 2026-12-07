from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComponentVersion(SdkBaseModel):
    component_type: str = Field(alias="componentType")
    """Component type."""

    versions: list[str]
    """List of versions."""


class ComponentVersionDict(TypedDict):
    component_type: str
    versions: list[str]
