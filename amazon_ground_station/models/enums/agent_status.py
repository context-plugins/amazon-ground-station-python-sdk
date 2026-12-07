from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentStatus(str, Enum):
    """The status of AgentEndpoint."""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


AgentStatusOrStr: TypeAlias = Annotated[AgentStatus | str, open_enum_validator(AgentStatus)]
