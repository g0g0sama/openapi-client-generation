from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200DailyUnits")


@_attrs_define
class GetV1ForecastResponse200DailyUnits:
    """
    Attributes:
        time (str | Unset):
        weather_code (str | Unset):
        temperature_2m_max (str | Unset):
        temperature_2m_min (str | Unset):
        apparent_temperature_max (str | Unset):
        apparent_temperature_min (str | Unset):
        sunrise (str | Unset):
        sunset (str | Unset):
        daylight_duration (str | Unset):
        sunshine_duration (str | Unset):
        uv_index_max (str | Unset):
        uv_index_clear_sky_max (str | Unset):
        rain_sum (str | Unset):
        showers_sum (str | Unset):
        snowfall_sum (str | Unset):
        precipitation_sum (str | Unset):
        precipitation_hours (str | Unset):
        precipitation_probability_max (str | Unset):
        wind_speed_10m_max (str | Unset):
        wind_gusts_10m_max (str | Unset):
        wind_direction_10m_dominant (str | Unset):
        shortwave_radiation_sum (str | Unset):
        et0_fao_evapotranspiration (str | Unset):
    """

    time: str | Unset = UNSET
    weather_code: str | Unset = UNSET
    temperature_2m_max: str | Unset = UNSET
    temperature_2m_min: str | Unset = UNSET
    apparent_temperature_max: str | Unset = UNSET
    apparent_temperature_min: str | Unset = UNSET
    sunrise: str | Unset = UNSET
    sunset: str | Unset = UNSET
    daylight_duration: str | Unset = UNSET
    sunshine_duration: str | Unset = UNSET
    uv_index_max: str | Unset = UNSET
    uv_index_clear_sky_max: str | Unset = UNSET
    rain_sum: str | Unset = UNSET
    showers_sum: str | Unset = UNSET
    snowfall_sum: str | Unset = UNSET
    precipitation_sum: str | Unset = UNSET
    precipitation_hours: str | Unset = UNSET
    precipitation_probability_max: str | Unset = UNSET
    wind_speed_10m_max: str | Unset = UNSET
    wind_gusts_10m_max: str | Unset = UNSET
    wind_direction_10m_dominant: str | Unset = UNSET
    shortwave_radiation_sum: str | Unset = UNSET
    et0_fao_evapotranspiration: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        weather_code = self.weather_code

        temperature_2m_max = self.temperature_2m_max

        temperature_2m_min = self.temperature_2m_min

        apparent_temperature_max = self.apparent_temperature_max

        apparent_temperature_min = self.apparent_temperature_min

        sunrise = self.sunrise

        sunset = self.sunset

        daylight_duration = self.daylight_duration

        sunshine_duration = self.sunshine_duration

        uv_index_max = self.uv_index_max

        uv_index_clear_sky_max = self.uv_index_clear_sky_max

        rain_sum = self.rain_sum

        showers_sum = self.showers_sum

        snowfall_sum = self.snowfall_sum

        precipitation_sum = self.precipitation_sum

        precipitation_hours = self.precipitation_hours

        precipitation_probability_max = self.precipitation_probability_max

        wind_speed_10m_max = self.wind_speed_10m_max

        wind_gusts_10m_max = self.wind_gusts_10m_max

        wind_direction_10m_dominant = self.wind_direction_10m_dominant

        shortwave_radiation_sum = self.shortwave_radiation_sum

        et0_fao_evapotranspiration = self.et0_fao_evapotranspiration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if weather_code is not UNSET:
            field_dict["weather_code"] = weather_code
        if temperature_2m_max is not UNSET:
            field_dict["temperature_2m_max"] = temperature_2m_max
        if temperature_2m_min is not UNSET:
            field_dict["temperature_2m_min"] = temperature_2m_min
        if apparent_temperature_max is not UNSET:
            field_dict["apparent_temperature_max"] = apparent_temperature_max
        if apparent_temperature_min is not UNSET:
            field_dict["apparent_temperature_min"] = apparent_temperature_min
        if sunrise is not UNSET:
            field_dict["sunrise"] = sunrise
        if sunset is not UNSET:
            field_dict["sunset"] = sunset
        if daylight_duration is not UNSET:
            field_dict["daylight_duration"] = daylight_duration
        if sunshine_duration is not UNSET:
            field_dict["sunshine_duration"] = sunshine_duration
        if uv_index_max is not UNSET:
            field_dict["uv_index_max"] = uv_index_max
        if uv_index_clear_sky_max is not UNSET:
            field_dict["uv_index_clear_sky_max"] = uv_index_clear_sky_max
        if rain_sum is not UNSET:
            field_dict["rain_sum"] = rain_sum
        if showers_sum is not UNSET:
            field_dict["showers_sum"] = showers_sum
        if snowfall_sum is not UNSET:
            field_dict["snowfall_sum"] = snowfall_sum
        if precipitation_sum is not UNSET:
            field_dict["precipitation_sum"] = precipitation_sum
        if precipitation_hours is not UNSET:
            field_dict["precipitation_hours"] = precipitation_hours
        if precipitation_probability_max is not UNSET:
            field_dict["precipitation_probability_max"] = precipitation_probability_max
        if wind_speed_10m_max is not UNSET:
            field_dict["wind_speed_10m_max"] = wind_speed_10m_max
        if wind_gusts_10m_max is not UNSET:
            field_dict["wind_gusts_10m_max"] = wind_gusts_10m_max
        if wind_direction_10m_dominant is not UNSET:
            field_dict["wind_direction_10m_dominant"] = wind_direction_10m_dominant
        if shortwave_radiation_sum is not UNSET:
            field_dict["shortwave_radiation_sum"] = shortwave_radiation_sum
        if et0_fao_evapotranspiration is not UNSET:
            field_dict["et0_fao_evapotranspiration"] = et0_fao_evapotranspiration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time", UNSET)

        weather_code = d.pop("weather_code", UNSET)

        temperature_2m_max = d.pop("temperature_2m_max", UNSET)

        temperature_2m_min = d.pop("temperature_2m_min", UNSET)

        apparent_temperature_max = d.pop("apparent_temperature_max", UNSET)

        apparent_temperature_min = d.pop("apparent_temperature_min", UNSET)

        sunrise = d.pop("sunrise", UNSET)

        sunset = d.pop("sunset", UNSET)

        daylight_duration = d.pop("daylight_duration", UNSET)

        sunshine_duration = d.pop("sunshine_duration", UNSET)

        uv_index_max = d.pop("uv_index_max", UNSET)

        uv_index_clear_sky_max = d.pop("uv_index_clear_sky_max", UNSET)

        rain_sum = d.pop("rain_sum", UNSET)

        showers_sum = d.pop("showers_sum", UNSET)

        snowfall_sum = d.pop("snowfall_sum", UNSET)

        precipitation_sum = d.pop("precipitation_sum", UNSET)

        precipitation_hours = d.pop("precipitation_hours", UNSET)

        precipitation_probability_max = d.pop("precipitation_probability_max", UNSET)

        wind_speed_10m_max = d.pop("wind_speed_10m_max", UNSET)

        wind_gusts_10m_max = d.pop("wind_gusts_10m_max", UNSET)

        wind_direction_10m_dominant = d.pop("wind_direction_10m_dominant", UNSET)

        shortwave_radiation_sum = d.pop("shortwave_radiation_sum", UNSET)

        et0_fao_evapotranspiration = d.pop("et0_fao_evapotranspiration", UNSET)

        get_v1_forecast_response_200_daily_units = cls(
            time=time,
            weather_code=weather_code,
            temperature_2m_max=temperature_2m_max,
            temperature_2m_min=temperature_2m_min,
            apparent_temperature_max=apparent_temperature_max,
            apparent_temperature_min=apparent_temperature_min,
            sunrise=sunrise,
            sunset=sunset,
            daylight_duration=daylight_duration,
            sunshine_duration=sunshine_duration,
            uv_index_max=uv_index_max,
            uv_index_clear_sky_max=uv_index_clear_sky_max,
            rain_sum=rain_sum,
            showers_sum=showers_sum,
            snowfall_sum=snowfall_sum,
            precipitation_sum=precipitation_sum,
            precipitation_hours=precipitation_hours,
            precipitation_probability_max=precipitation_probability_max,
            wind_speed_10m_max=wind_speed_10m_max,
            wind_gusts_10m_max=wind_gusts_10m_max,
            wind_direction_10m_dominant=wind_direction_10m_dominant,
            shortwave_radiation_sum=shortwave_radiation_sum,
            et0_fao_evapotranspiration=et0_fao_evapotranspiration,
        )

        get_v1_forecast_response_200_daily_units.additional_properties = d
        return get_v1_forecast_response_200_daily_units

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
