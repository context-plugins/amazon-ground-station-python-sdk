from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeAzEl(SdkBaseModel):
    dt: float
    """Time offset in atomic seconds from the segment's reference epoch. All dt values within a segment must be in
    ascending order with no duplicates. dt values may be: negative expressed as fractions of a second expressed in
    scientific notation"""

    az: float
    """Azimuth angle at the specified time. Valid ranges by unit: DEGREE_ANGLE: -180 to 360 degrees, measured clockwise
    from true north RADIAN: -π to 2π radians, measured clockwise from true north"""

    el: float
    """Elevation angle at the specified time. Valid ranges by unit: DEGREE_ANGLE: -90 to 90 degrees, where 0 is the
    horizon, 90 is zenith, and negative values are below the horizon RADIAN: -π/2 to π/2 radians, where 0 is the
    horizon, π/2 is zenith, and negative values are below the horizon"""


class TimeAzElDict(TypedDict):
    dt: float
    az: float
    el: float
