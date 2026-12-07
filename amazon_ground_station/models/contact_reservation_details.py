from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactReservationDetails(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="contactId")
    """UUID of a contact."""


class ContactReservationDetailsDict(TypedDict):
    contact_id: NotRequired[str]
