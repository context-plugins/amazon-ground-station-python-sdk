from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditResultsUplinkAwsGroundStationAgentEndpointDetails(str, Enum):
    """Health audit results for the uplink dataflow endpoint"""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


AuditResultsUplinkAwsGroundStationAgentEndpointDetailsOrStr: TypeAlias = Annotated[
    AuditResultsUplinkAwsGroundStationAgentEndpointDetails | str,
    open_enum_validator(AuditResultsUplinkAwsGroundStationAgentEndpointDetails),
]
