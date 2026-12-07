from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthReason(str, Enum):
    NO_REGISTERED_AGENT = "NO_REGISTERED_AGENT"
    INVALID_IP_OWNERSHIP = "INVALID_IP_OWNERSHIP"
    NOT_AUTHORIZED_TO_CREATE_SLR = "NOT_AUTHORIZED_TO_CREATE_SLR"
    UNVERIFIED_IP_OWNERSHIP = "UNVERIFIED_IP_OWNERSHIP"
    INITIALIZING_DATAPLANE = "INITIALIZING_DATAPLANE"
    DATAPLANE_FAILURE = "DATAPLANE_FAILURE"
    HEALTHY = "HEALTHY"

    __str__ = str.__str__


HealthReasonOrStr: TypeAlias = Annotated[HealthReason | str, open_enum_validator(HealthReason)]
