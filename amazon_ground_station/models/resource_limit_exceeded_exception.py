from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceLimitExceededException(SdkBaseModel):
    message: Optional[str] = UNSET
    parameter_name: Optional[str] = Field(default=UNSET, alias="parameterName")
    """Name of the parameter that exceeded the resource limit."""


class ResourceLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]
    parameter_name: NotRequired[str]
