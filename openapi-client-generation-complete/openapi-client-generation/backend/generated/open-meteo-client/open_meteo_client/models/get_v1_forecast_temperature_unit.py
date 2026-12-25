from enum import Enum


class GetV1ForecastTemperatureUnit(str, Enum):
    CELSIUS = "celsius"
    FAHRENHEIT = "fahrenheit"

    def __str__(self) -> str:
        return str(self.value)
