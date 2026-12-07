from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="contactId")
    """UUID of a contact."""

    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    """Version ID of a contact."""


class UpdateContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
    version_id: NotRequired[int]
