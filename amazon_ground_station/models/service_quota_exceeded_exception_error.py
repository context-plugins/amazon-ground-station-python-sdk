from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    parameter_name: Optional[str] = Field(default=UNSET, alias="parameterName")
    """Parameter name that caused the exception"""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    parameter_name: NotRequired[str]
