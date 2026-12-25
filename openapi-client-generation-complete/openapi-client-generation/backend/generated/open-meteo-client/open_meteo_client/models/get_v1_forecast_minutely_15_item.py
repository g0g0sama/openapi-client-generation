from enum import Enum


class GetV1ForecastMinutely15Item(str, Enum):
    APPARENT_TEMPERATURE = "apparent_temperature"
    CAPE = "cape"
    DEW_POINT_2M = "dew_point_2m"
    FREEZING_LEVEL_HEIGHT = "freezing_level_height"
    IS_DAY = "is_day"
    LIGHTNING_POTENTIAL = "lightning_potential"
    PRECIPITATION = "precipitation"
    RAIN = "rain"
    RELATIVE_HUMIDITY_2M = "relative_humidity_2m"
    SNOWFALL = "snowfall"
    SNOWFALL_HEIGHT = "snowfall_height"
    SUNSHINE_DURATION = "sunshine_duration"
    TEMPERATURE_2M = "temperature_2m"
    VISIBILITY = "visibility"
    WEATHER_CODE = "weather_code"
    WIND_DIRECTION_100M = "wind_direction_100m"
    WIND_DIRECTION_10M = "wind_direction_10m"
    WIND_DIRECTION_20M = "wind_direction_20m"
    WIND_DIRECTION_50M = "wind_direction_50m"
    WIND_DIRECTION_80M = "wind_direction_80m"
    WIND_GUSTS_10M = "wind_gusts_10m"
    WIND_SPEED_100M = "wind_speed_100m"
    WIND_SPEED_10M = "wind_speed_10m"
    WIND_SPEED_20M = "wind_speed_20m"
    WIND_SPEED_50M = "wind_speed_50m"
    WIND_SPEED_80M = "wind_speed_80m"

    def __str__(self) -> str:
        return str(self.value)
