from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.dependency_exception import DependencyException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

CreateDataflowEndpointGroupV2ErrorBody: TypeAlias = (
    ServiceQuotaExceededException
    | InvalidParameterException
    | ResourceNotFoundException
    | DependencyException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDataflowEndpointGroupV2Error:
    def map(self, status_code: int, content: bytes) -> CreateDataflowEndpointGroupV2ErrorBody:
        match status_code:
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 431:
                return decode_json[InvalidParameterException](content)
            case 434:
                return decode_json[ResourceNotFoundException](content)
            case 531:
                return decode_json[DependencyException](content)
            case _:
                return RawError(status_code, content)


create_dataflow_endpoint_group_v2_error_mapper: Final[
    ErrorMapper[CreateDataflowEndpointGroupV2ErrorBody]
] = _CreateDataflowEndpointGroupV2Error()
