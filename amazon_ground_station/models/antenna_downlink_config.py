from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .spectrum_config import SpectrumConfig, SpectrumConfigDict


class AntennaDownlinkConfig(SdkBaseModel):
    spectrum_config: SpectrumConfig = Field(alias="spectrumConfig")


class AntennaDownlinkConfigDict(TypedDict):
    spectrum_config: SpectrumConfigDict
