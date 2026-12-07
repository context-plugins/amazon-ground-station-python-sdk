from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_key import KmsKey, KmsKeyDict


class GetMissionProfileResponse(SdkBaseModel):
    mission_profile_id: Optional[str] = Field(default=UNSET, alias="missionProfileId")
    """UUID of a mission profile."""

    mission_profile_arn: Optional[str] = Field(default=UNSET, alias="missionProfileArn")
    """ARN of a mission profile."""

    name: Optional[str] = UNSET
    """Name of a mission profile."""

    region: Optional[str] = UNSET
    """Region of a mission profile."""

    contact_pre_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPrePassDurationSeconds")
    """Amount of time prior to contact start you'd like to receive a CloudWatch event indicating an upcoming pass."""

    contact_post_pass_duration_seconds: Optional[int] = Field(default=UNSET, alias="contactPostPassDurationSeconds")
    """Amount of time after a contact ends that you'd like to receive a CloudWatch event indicating the pass has
    finished."""

    minimum_viable_contact_duration_seconds: Optional[int] = Field(
        default=UNSET, alias="minimumViableContactDurationSeconds"
    )
    """Smallest amount of time in seconds that you'd like to see for an available contact. AWS Ground Station will not
    present you with contacts shorter than this duration."""

    dataflow_edges: Optional[list[list[str]]] = Field(default=UNSET, alias="dataflowEdges")
    """A list of lists of ARNs. Each list of ARNs is an edge, with a from Config and a to Config."""

    tracking_config_arn: Optional[str] = Field(default=UNSET, alias="trackingConfigArn")
    """ARN of a tracking Config."""

    telemetry_sink_config_arn: Optional[str] = Field(default=UNSET, alias="telemetrySinkConfigArn")
    """ARN of a telemetry sink Config."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags assigned to a mission profile."""

    streams_kms_key: Optional[KmsKey] = Field(default=UNSET, alias="streamsKmsKey")
    """Exactly one member is set."""

    streams_kms_role: Optional[str] = Field(default=UNSET, alias="streamsKmsRole")
    """Role to use for encrypting streams with KMS key."""


class GetMissionProfileResponseDict(TypedDict):
    mission_profile_id: NotRequired[str]
    mission_profile_arn: NotRequired[str]
    name: NotRequired[str]
    region: NotRequired[str]
    contact_pre_pass_duration_seconds: NotRequired[int]
    contact_post_pass_duration_seconds: NotRequired[int]
    minimum_viable_contact_duration_seconds: NotRequired[int]
    dataflow_edges: NotRequired[list[list[str]]]
    tracking_config_arn: NotRequired[str]
    telemetry_sink_config_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    streams_kms_key: NotRequired[KmsKeyDict]
    streams_kms_role: NotRequired[str]
