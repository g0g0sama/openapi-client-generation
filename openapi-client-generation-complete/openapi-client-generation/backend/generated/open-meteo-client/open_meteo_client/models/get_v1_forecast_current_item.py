from enum import Enum


class GetV1ForecastCurrentItem(str, Enum):
    APPARENT_TEMPERATURE = "apparent_temperature"
    CLOUD_COVER = "cloud_cover"
    IS_DAY = "is_day"
    PRECIPITATION = "precipitation"
    PRESSURE_MSL = "pressure_msl"
    RAIN = "rain"
    RELATIVE_HUMIDITY_2M = "relative_humidity_2m"
    SHOWERS = "showers"
    SNOWFALL = "snowfall"
    SURFACE_PRESSURE = "surface_pressure"
    TEMPERATURE_2M = "temperature_2m"
    WEATHER_CODE = "weather_code"
    WIND_DIRECTION_10M = "wind_direction_10m"
    WIND_GUSTS_10M = "wind_gusts_10m"
    WIND_SPEED_10M = "wind_speed_10m"

    def __str__(self) -> str:
        return str(self.value)
