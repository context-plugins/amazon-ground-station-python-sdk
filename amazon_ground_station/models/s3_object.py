from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Object(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """An Amazon S3 Bucket name."""

    key: Optional[str] = UNSET
    """An Amazon S3 key for the ephemeris."""

    version: Optional[str] = UNSET
    """For versioned Amazon S3 objects, the version to use for the ephemeris."""


class S3ObjectDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    version: NotRequired[str]
