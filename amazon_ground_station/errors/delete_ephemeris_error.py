from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.dependency_exception import DependencyException
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_in_use_exception import ResourceInUseException
from ..models.resource_not_found_exception import ResourceNotFoundException

DeleteEphemerisErrorBody: TypeAlias = (
    ResourceInUseException | InvalidParameterException | ResourceNotFoundException | DependencyException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteEphemerisError:
    def map(self, status_code: int, content: bytes) -> DeleteEphemerisErrorBody:
        match status_code:
            case 409:
                return decode_json[ResourceInUseException](content)
            case 431:
                return decode_json[InvalidParameterException](content)
            case 434:
                return decode_json[ResourceNotFoundException](content)
            case 531:
                return decode_json[DependencyException](content)
            case _:
                return RawError(status_code, content)


delete_ephemeris_error_mapper: Final[ErrorMapper[DeleteEphemerisErrorBody]] = _DeleteEphemerisError()
