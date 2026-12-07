from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class AggregateStatus(SdkBaseModel):
    status: StatusOrStr
    """Aggregate status."""

    signature_map: Optional[dict[str, bool]] = Field(default=UNSET, alias="signatureMap")
    """Sparse map of failure signatures."""


class AggregateStatusDict(TypedDict):
    status: StatusOrStr
    signature_map: NotRequired[dict[str, bool]]
