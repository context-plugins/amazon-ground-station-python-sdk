from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditResults(str, Enum):
    """The results of the audit."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


AuditResultsOrStr: TypeAlias = Annotated[AuditResults | str, open_enum_validator(AuditResults)]
