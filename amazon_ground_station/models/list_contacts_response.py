from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_data import ContactData, ContactDataDict


class ListContactsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Next token returned in the response of a previous ListContacts call. Used to get the next page of results."""

    contact_list: Optional[list[ContactData]] = Field(default=UNSET, alias="contactList")
    """List of contacts."""


class ListContactsResponseDict(TypedDict):
    next_token: NotRequired[str]
    contact_list: NotRequired[list[ContactDataDict]]
