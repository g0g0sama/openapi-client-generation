from enum import Enum


class GetV1ForecastDailyItem(str, Enum):
    APPARENT_TEMPERATURE_MAX = "apparent_temperature_max"
    APPARENT_TEMPERATURE_MIN = "apparent_temperature_min"
    DAYLIGHT_DURATION = "daylight_duration"
    ET0_FAO_EVAPOTRANSPIRATION = "et0_fao_evapotranspiration"
    PRECIPITATION_HOURS = "precipitation_hours"
    PRECIPITATION_PROBABILITY_MAX = "precipitation_probability_max"
    PRECIPITATION_SUM = "precipitation_sum"
    RAIN_SUM = "rain_sum"
    SHORTWAVE_RADIATION_SUM = "shortwave_radiation_sum"
    SHOWERS_SUM = "showers_sum"
    SNOWFALL_SUM = "snowfall_sum"
    SUNRISE = "sunrise"
    SUNSET = "sunset"
    SUNSHINE_DURATION = "sunshine_duration"
    TEMPERATURE_2M_MAX = "temperature_2m_max"
    TEMPERATURE_2M_MIN = "temperature_2m_min"
    UV_INDEX_CLEAR_SKY_MAX = "uv_index_clear_sky_max"
    UV_INDEX_MAX = "uv_index_max"
    WEATHER_CODE = "weather_code"
    WIND_DIRECTION_10M_DOMINANT = "wind_direction_10m_dominant"
    WIND_GUSTS_10M_MAX = "wind_gusts_10m_max"
    WIND_SPEED_10M_MAX = "wind_speed_10m_max"

    def __str__(self) -> str:
        return str(self.value)
