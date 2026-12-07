from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.dependency_exception import DependencyException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_limit_exceeded_exception import ResourceLimitExceededException
from ..models.resource_not_found_exception import ResourceNotFoundException

ReserveContactErrorBody: TypeAlias = (
    ResourceLimitExceededException
    | InvalidParameterException
    | ResourceNotFoundException
    | DependencyException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ReserveContactError:
    def map(self, status_code: int, content: bytes) -> ReserveContactErrorBody:
        match status_code:
            case 429:
                return decode_json[ResourceLimitExceededException](content)
            case 431:
                return decode_json[InvalidParameterException](content)
            case 434:
                return decode_json[ResourceNotFoundException](content)
            case 531:
                return decode_json[DependencyException](content)
            case _:
                return RawError(status_code, content)


reserve_contact_error_mapper: Final[ErrorMapper[ReserveContactErrorBody]] = _ReserveContactError()
