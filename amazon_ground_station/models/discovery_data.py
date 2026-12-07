from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DiscoveryData(SdkBaseModel):
    public_ip_addresses: list[str] = Field(alias="publicIpAddresses")
    """List of public IP addresses to associate with agent."""

    private_ip_addresses: list[str] = Field(alias="privateIpAddresses")
    """List of private IP addresses to associate with agent."""

    capability_arns: list[str] = Field(alias="capabilityArns")
    """List of capabilities to associate with agent."""


class DiscoveryDataDict(TypedDict):
    public_ip_addresses: list[str]
    private_ip_addresses: list[str]
    capability_arns: list[str]
