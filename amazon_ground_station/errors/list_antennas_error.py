from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.dependency_exception import DependencyException
from ..models.invalid_parameter_exception import InvalidParameterException

ListAntennasErrorBody: TypeAlias = InvalidParameterException | DependencyException | RawError


@dataclass(frozen=True, slots=True)
class _ListAntennasError:
    def map(self, status_code: int, content: bytes) -> ListAntennasErrorBody:
        match status_code:
            case 431:
                return decode_json[InvalidParameterException](content)
            case 531:
                return decode_json[DependencyException](content)
            case _:
                return RawError(status_code, content)


list_antennas_error_mapper: Final[ErrorMapper[ListAntennasErrorBody]] = _ListAntennasError()
