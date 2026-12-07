from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_version import ContactVersion, ContactVersionDict


class ListContactVersionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token to be used in a subsequent ListContactVersions call to retrieve the next page of results."""

    contact_versions_list: Optional[list[ContactVersion]] = Field(default=UNSET, alias="contactVersionsList")
    """List of contact versions."""


class ListContactVersionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    contact_versions_list: NotRequired[list[ContactVersionDict]]
