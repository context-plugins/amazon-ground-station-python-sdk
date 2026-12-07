from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusList(str, Enum):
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


StatusListOrStr: TypeAlias = Annotated[StatusList | str, open_enum_validator(StatusList)]
