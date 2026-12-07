from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactStatus(str, Enum):
    """Status of a contact."""

    SCHEDULING = "SCHEDULING"
    FAILED_TO_SCHEDULE = "FAILED_TO_SCHEDULE"
    SCHEDULED = "SCHEDULED"
    CANCELLED = "CANCELLED"
    AWS_CANCELLED = "AWS_CANCELLED"
    PREPASS = "PREPASS"
    PASS = "PASS"
    POSTPASS = "POSTPASS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    AVAILABLE = "AVAILABLE"
    CANCELLING = "CANCELLING"
    AWS_FAILED = "AWS_FAILED"

    __str__ = str.__str__


ContactStatusOrStr: TypeAlias = Annotated[ContactStatus | str, open_enum_validator(ContactStatus)]
