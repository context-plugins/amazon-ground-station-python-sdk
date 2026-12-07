from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatusDownlinkAwsGroundStationAgentEndpointDetails(str, Enum):
    """Status of the agent associated with the downlink dataflow endpoint"""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


AgentStatusDownlinkAwsGroundStationAgentEndpointDetailsOrStr: TypeAlias = Annotated[
    AgentStatusDownlinkAwsGroundStationAgentEndpointDetails | str,
    open_enum_validator(AgentStatusDownlinkAwsGroundStationAgentEndpointDetails),
]
