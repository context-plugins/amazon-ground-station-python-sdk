from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .antenna_demod_decode_details import AntennaDemodDecodeDetails, AntennaDemodDecodeDetailsDict
from .endpoint_details import EndpointDetails, EndpointDetailsDict
from .s3_recording_details import S3RecordingDetails, S3RecordingDetailsDict


class ConfigDetails(SdkBaseModel):
    """Exactly one member is set."""

    endpoint_details: Optional[EndpointDetails] = Field(default=UNSET, alias="endpointDetails")
    antenna_demod_decode_details: Optional[AntennaDemodDecodeDetails] = Field(
        default=UNSET, alias="antennaDemodDecodeDetails"
    )
    s3_recording_details: Optional[S3RecordingDetails] = Field(default=UNSET, alias="s3RecordingDetails")


class ConfigDetailsDict(TypedDict):
    endpoint_details: NotRequired[EndpointDetailsDict]
    antenna_demod_decode_details: NotRequired[AntennaDemodDecodeDetailsDict]
    s3_recording_details: NotRequired[S3RecordingDetailsDict]
