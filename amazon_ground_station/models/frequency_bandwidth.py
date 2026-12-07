from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.units_frequency_bandwidth import UnitsFrequencyBandwidthOrStr


class FrequencyBandwidth(SdkBaseModel):
    value: float
    """Frequency bandwidth value. AWS Ground Station currently has the following bandwidth limitations: For
    AntennaDownlinkDemodDecodeconfig, valid values are between 125 kHz to 650 MHz. For AntennaDownlinkconfig, valid
    values are between 10 kHz to 54 MHz. For AntennaUplinkConfig, valid values are between 10 kHz to 54 MHz."""

    units: UnitsFrequencyBandwidthOrStr
    """Frequency bandwidth units."""


class FrequencyBandwidthDict(TypedDict):
    value: float
    units: UnitsFrequencyBandwidthOrStr
