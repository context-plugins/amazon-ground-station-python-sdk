from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class EphemerisErrorReason(SdkBaseModel):
    error_code: ErrorCodeOrStr = Field(alias="errorCode")
    """The error code identifying the type of validation failure. See the Troubleshooting Invalid Ephemerides guide for
    error code details."""

    error_message: str = Field(alias="errorMessage")
    """A human-readable message describing the validation failure. Provides specific details about what failed and may
    include suggestions for remediation."""


class EphemerisErrorReasonDict(TypedDict):
    error_code: ErrorCodeOrStr
    error_message: str
