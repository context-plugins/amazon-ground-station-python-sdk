from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .decode_config import DecodeConfig, DecodeConfigDict
from .demodulation_config import DemodulationConfig, DemodulationConfigDict
from .spectrum_config import SpectrumConfig, SpectrumConfigDict


class AntennaDownlinkDemodDecodeConfig(SdkBaseModel):
    spectrum_config: SpectrumConfig = Field(alias="spectrumConfig")
    demodulation_config: DemodulationConfig = Field(alias="demodulationConfig")
    decode_config: DecodeConfig = Field(alias="decodeConfig")


class AntennaDownlinkDemodDecodeConfigDict(TypedDict):
    spectrum_config: SpectrumConfigDict
    demodulation_config: DemodulationConfigDict
    decode_config: DecodeConfigDict
