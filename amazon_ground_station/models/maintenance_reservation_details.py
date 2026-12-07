from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.maintenance_type import MaintenanceTypeOrStr


class MaintenanceReservationDetails(SdkBaseModel):
    maintenance_type: MaintenanceTypeOrStr = Field(alias="maintenanceType")
    """Type of maintenance."""


class MaintenanceReservationDetailsDict(TypedDict):
    maintenance_type: MaintenanceTypeOrStr
