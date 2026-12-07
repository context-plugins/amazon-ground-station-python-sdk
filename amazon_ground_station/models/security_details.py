from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityDetails(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="subnetIds")
    """A list of subnets where AWS Ground Station places elastic network interfaces to send streams to your
    instances."""

    security_group_ids: list[str] = Field(alias="securityGroupIds")
    """The security groups to attach to the elastic network interfaces."""

    role_arn: str = Field(alias="roleArn")
    """ARN to a role needed for connecting streams to your instances."""


class SecurityDetailsDict(TypedDict):
    subnet_ids: list[str]
    security_group_ids: list[str]
    role_arn: str
