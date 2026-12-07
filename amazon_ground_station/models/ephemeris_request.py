from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ephemeris_data import EphemerisData, EphemerisDataDict


class EphemerisRequest(SdkBaseModel):
    satellite_id: Optional[str] = Field(default=UNSET, alias="satelliteId")
    """The satellite ID that associates this ephemeris with a satellite in AWS Ground Station."""

    enabled: Optional[bool] = UNSET
    """Set to true to enable the ephemeris after validation. Set to false to keep it disabled."""

    priority: Optional[int] = UNSET
    """A priority score that determines which ephemeris to use when multiple ephemerides overlap. Higher numbers take
    precedence. The default is 1. Must be 1 or greater."""

    expiration_time: Optional[str] = Field(default=UNSET, alias="expirationTime")
    """An overall expiration time for the ephemeris in UTC, after which it will become EXPIRED."""

    name: str
    """A name that you can use to identify the ephemeris."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key to use for encrypting the ephemeris."""

    ephemeris: Optional[EphemerisData] = UNSET
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to an ephemeris."""


class EphemerisRequestDict(TypedDict):
    satellite_id: NotRequired[str]
    enabled: NotRequired[bool]
    priority: NotRequired[int]
    expiration_time: NotRequired[str]
    name: str
    kms_key_arn: NotRequired[str]
    ephemeris: NotRequired[EphemerisDataDict]
    tags: NotRequired[dict[str, str]]
