from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditResultsDownlinkAwsGroundStationAgentEndpointDetails(str, Enum):
    """Health audit results for the downlink dataflow endpoint"""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


AuditResultsDownlinkAwsGroundStationAgentEndpointDetailsOrStr: TypeAlias = Annotated[
    AuditResultsDownlinkAwsGroundStationAgentEndpointDetails | str,
    open_enum_validator(AuditResultsDownlinkAwsGroundStationAgentEndpointDetails),
]
