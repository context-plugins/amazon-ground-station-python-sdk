from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaintenanceType(str, Enum):
    """Type of maintenance."""

    PLANNED = "PLANNED"
    UNPLANNED = "UNPLANNED"

    __str__ = str.__str__


MaintenanceTypeOrStr: TypeAlias = Annotated[MaintenanceType | str, open_enum_validator(MaintenanceType)]
