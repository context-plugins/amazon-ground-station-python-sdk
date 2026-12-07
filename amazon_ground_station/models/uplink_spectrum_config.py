from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.polarization_uplink_spectrum_config import PolarizationUplinkSpectrumConfigOrStr
from .frequency import Frequency, FrequencyDict


class UplinkSpectrumConfig(SdkBaseModel):
    center_frequency: Frequency = Field(alias="centerFrequency")
    polarization: Optional[PolarizationUplinkSpectrumConfigOrStr] = UNSET
    """Polarization of an uplink spectral Config. Capturing both "RIGHT_HAND" and "LEFT_HAND" polarization requires two
    separate configs."""


class UplinkSpectrumConfigDict(TypedDict):
    center_frequency: FrequencyDict
    polarization: NotRequired[PolarizationUplinkSpectrumConfigOrStr]
