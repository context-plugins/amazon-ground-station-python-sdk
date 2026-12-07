from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code import FailureCodeOrStr
from .enums.status_contact_version import StatusContactVersionOrStr


class ContactVersion(SdkBaseModel):
    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    """Version ID of a contact."""

    created: Optional[str] = UNSET
    """Time the contact version was created in UTC."""

    activated: Optional[str] = UNSET
    """Time the contact version was activated in UTC. A version is activated when it becomes the current active version
    of the contact."""

    superseded: Optional[str] = UNSET
    """Time the contact version was superseded in UTC. A version is superseded when a newer version becomes active."""

    last_updated: Optional[str] = Field(default=UNSET, alias="lastUpdated")
    """Time the contact version was last updated in UTC."""

    status: Optional[StatusContactVersionOrStr] = UNSET
    """Status of the contact version."""

    failure_codes: Optional[list[FailureCodeOrStr]] = Field(default=UNSET, alias="failureCodes")
    """List of failure codes for the contact version."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """Failure message for the contact version."""


class ContactVersionDict(TypedDict):
    version_id: NotRequired[int]
    created: NotRequired[str]
    activated: NotRequired[str]
    superseded: NotRequired[str]
    last_updated: NotRequired[str]
    status: NotRequired[StatusContactVersionOrStr]
    failure_codes: NotRequired[list[FailureCodeOrStr]]
    failure_message: NotRequired[str]
