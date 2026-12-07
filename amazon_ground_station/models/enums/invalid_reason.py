from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InvalidReason(str, Enum):
    """Reason that an ephemeris failed validation. Appears only when the status is INVALID."""

    METADATA_INVALID = "METADATA_INVALID"
    TIME_RANGE_INVALID = "TIME_RANGE_INVALID"
    TRAJECTORY_INVALID = "TRAJECTORY_INVALID"
    KMS_KEY_INVALID = "KMS_KEY_INVALID"
    VALIDATION_ERROR = "VALIDATION_ERROR"

    __str__ = str.__str__


InvalidReasonOrStr: TypeAlias = Annotated[InvalidReason | str, open_enum_validator(InvalidReason)]
