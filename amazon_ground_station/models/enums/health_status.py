from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HealthStatus(str, Enum):
    """A dataflow endpoint health status. This field is ignored when calling CreateDataflowEndpointGroup."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


HealthStatusOrStr: TypeAlias = Annotated[HealthStatus | str, open_enum_validator(HealthStatus)]
