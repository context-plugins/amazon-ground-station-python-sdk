from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.polarization import PolarizationOrStr
from .frequency import Frequency, FrequencyDict
from .frequency_bandwidth import FrequencyBandwidth, FrequencyBandwidthDict


class SpectrumConfig(SdkBaseModel):
    center_frequency: Frequency = Field(alias="centerFrequency")
    bandwidth: FrequencyBandwidth
    polarization: Optional[PolarizationOrStr] = UNSET
    """Polarization of a spectral Config. Capturing both "RIGHT_HAND" and "LEFT_HAND" polarization requires two separate
    configs."""


class SpectrumConfigDict(TypedDict):
    center_frequency: FrequencyDict
    bandwidth: FrequencyBandwidthDict
    polarization: NotRequired[PolarizationOrStr]
