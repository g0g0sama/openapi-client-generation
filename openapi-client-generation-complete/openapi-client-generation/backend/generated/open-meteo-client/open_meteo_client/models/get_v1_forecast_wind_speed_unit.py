from enum import Enum


class GetV1ForecastWindSpeedUnit(str, Enum):
    KMH = "kmh"
    KN = "kn"
    MPH = "mph"
    MS = "ms"

    def __str__(self) -> str:
        return str(self.value)
