from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .eirp import Eirp, EirpDict
from .uplink_spectrum_config import UplinkSpectrumConfig, UplinkSpectrumConfigDict


class AntennaUplinkConfig(SdkBaseModel):
    transmit_disabled: Optional[bool] = Field(default=UNSET, alias="transmitDisabled")
    """Whether or not uplink transmit is disabled."""

    spectrum_config: UplinkSpectrumConfig = Field(alias="spectrumConfig")
    target_eirp: Eirp = Field(alias="targetEirp")


class AntennaUplinkConfigDict(TypedDict):
    transmit_disabled: NotRequired[bool]
    spectrum_config: UplinkSpectrumConfigDict
    target_eirp: EirpDict
