from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200Daily")


@_attrs_define
class GetV1ForecastResponse200Daily:
    """
    Attributes:
        time (list[int | str] | Unset):
        weather_code (list[int] | Unset):
        temperature_2m_max (list[float] | Unset):
        temperature_2m_min (list[float] | Unset):
        apparent_temperature_max (list[float] | Unset):
        apparent_temperature_min (list[float] | Unset):
        sunrise (list[int | str] | Unset):
        sunset (list[int | str] | Unset):
        daylight_duration (list[float] | Unset):
        sunshine_duration (list[float] | Unset):
        uv_index_max (list[float] | Unset):
        uv_index_clear_sky_max (list[float] | Unset):
        rain_sum (list[float] | Unset):
        showers_sum (list[float] | Unset):
        snowfall_sum (list[float] | Unset):
        precipitation_sum (list[float] | Unset):
        precipitation_hours (list[float] | Unset):
        precipitation_probability_max (list[float] | Unset):
        wind_speed_10m_max (list[float] | Unset):
        wind_gusts_10m_max (list[float] | Unset):
        wind_direction_10m_dominant (list[float] | Unset):
        shortwave_radiation_sum (list[float] | Unset):
        et0_fao_evapotranspiration (list[float] | Unset):
    """

    time: list[int | str] | Unset = UNSET
    weather_code: list[int] | Unset = UNSET
    temperature_2m_max: list[float] | Unset = UNSET
    temperature_2m_min: list[float] | Unset = UNSET
    apparent_temperature_max: list[float] | Unset = UNSET
    apparent_temperature_min: list[float] | Unset = UNSET
    sunrise: list[int | str] | Unset = UNSET
    sunset: list[int | str] | Unset = UNSET
    daylight_duration: list[float] | Unset = UNSET
    sunshine_duration: list[float] | Unset = UNSET
    uv_index_max: list[float] | Unset = UNSET
    uv_index_clear_sky_max: list[float] | Unset = UNSET
    rain_sum: list[float] | Unset = UNSET
    showers_sum: list[float] | Unset = UNSET
    snowfall_sum: list[float] | Unset = UNSET
    precipitation_sum: list[float] | Unset = UNSET
    precipitation_hours: list[float] | Unset = UNSET
    precipitation_probability_max: list[float] | Unset = UNSET
    wind_speed_10m_max: list[float] | Unset = UNSET
    wind_gusts_10m_max: list[float] | Unset = UNSET
    wind_direction_10m_dominant: list[float] | Unset = UNSET
    shortwave_radiation_sum: list[float] | Unset = UNSET
    et0_fao_evapotranspiration: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time: list[int | str] | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = []
            for time_item_data in self.time:
                time_item: int | str
                time_item = time_item_data
                time.append(time_item)

        weather_code: list[int] | Unset = UNSET
        if not isinstance(self.weather_code, Unset):
            weather_code = self.weather_code

        temperature_2m_max: list[float] | Unset = UNSET
        if not isinstance(self.temperature_2m_max, Unset):
            temperature_2m_max = self.temperature_2m_max

        temperature_2m_min: list[float] | Unset = UNSET
        if not isinstance(self.temperature_2m_min, Unset):
            temperature_2m_min = self.temperature_2m_min

        apparent_temperature_max: list[float] | Unset = UNSET
        if not isinstance(self.apparent_temperature_max, Unset):
            apparent_temperature_max = self.apparent_temperature_max

        apparent_temperature_min: list[float] | Unset = UNSET
        if not isinstance(self.apparent_temperature_min, Unset):
            apparent_temperature_min = self.apparent_temperature_min

        sunrise: list[int | str] | Unset = UNSET
        if not isinstance(self.sunrise, Unset):
            sunrise = []
            for sunrise_item_data in self.sunrise:
                sunrise_item: int | str
                sunrise_item = sunrise_item_data
                sunrise.append(sunrise_item)

        sunset: list[int | str] | Unset = UNSET
        if not isinstance(self.sunset, Unset):
            sunset = []
            for sunset_item_data in self.sunset:
                sunset_item: int | str
                sunset_item = sunset_item_data
                sunset.append(sunset_item)

        daylight_duration: list[float] | Unset = UNSET
        if not isinstance(self.daylight_duration, Unset):
            daylight_duration = self.daylight_duration

        sunshine_duration: list[float] | Unset = UNSET
        if not isinstance(self.sunshine_duration, Unset):
            sunshine_duration = self.sunshine_duration

        uv_index_max: list[float] | Unset = UNSET
        if not isinstance(self.uv_index_max, Unset):
            uv_index_max = self.uv_index_max

        uv_index_clear_sky_max: list[float] | Unset = UNSET
        if not isinstance(self.uv_index_clear_sky_max, Unset):
            uv_index_clear_sky_max = self.uv_index_clear_sky_max

        rain_sum: list[float] | Unset = UNSET
        if not isinstance(self.rain_sum, Unset):
            rain_sum = self.rain_sum

        showers_sum: list[float] | Unset = UNSET
        if not isinstance(self.showers_sum, Unset):
            showers_sum = self.showers_sum

        snowfall_sum: list[float] | Unset = UNSET
        if not isinstance(self.snowfall_sum, Unset):
            snowfall_sum = self.snowfall_sum

        precipitation_sum: list[float] | Unset = UNSET
        if not isinstance(self.precipitation_sum, Unset):
            precipitation_sum = self.precipitation_sum

        precipitation_hours: list[float] | Unset = UNSET
        if not isinstance(self.precipitation_hours, Unset):
            precipitation_hours = self.precipitation_hours

        precipitation_probability_max: list[float] | Unset = UNSET
        if not isinstance(self.precipitation_probability_max, Unset):
            precipitation_probability_max = self.precipitation_probability_max

        wind_speed_10m_max: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_10m_max, Unset):
            wind_speed_10m_max = self.wind_speed_10m_max

        wind_gusts_10m_max: list[float] | Unset = UNSET
        if not isinstance(self.wind_gusts_10m_max, Unset):
            wind_gusts_10m_max = self.wind_gusts_10m_max

        wind_direction_10m_dominant: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_10m_dominant, Unset):
            wind_direction_10m_dominant = self.wind_direction_10m_dominant

        shortwave_radiation_sum: list[float] | Unset = UNSET
        if not isinstance(self.shortwave_radiation_sum, Unset):
            shortwave_radiation_sum = self.shortwave_radiation_sum

        et0_fao_evapotranspiration: list[float] | Unset = UNSET
        if not isinstance(self.et0_fao_evapotranspiration, Unset):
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
        _time = d.pop("time", UNSET)
        time: list[int | str] | Unset = UNSET
        if _time is not UNSET:
            time = []
            for time_item_data in _time:

                def _parse_time_item(data: object) -> int | str:
                    return cast(int | str, data)

                time_item = _parse_time_item(time_item_data)

                time.append(time_item)

        weather_code = cast(list[int], d.pop("weather_code", UNSET))

        temperature_2m_max = cast(list[float], d.pop("temperature_2m_max", UNSET))

        temperature_2m_min = cast(list[float], d.pop("temperature_2m_min", UNSET))

        apparent_temperature_max = cast(list[float], d.pop("apparent_temperature_max", UNSET))

        apparent_temperature_min = cast(list[float], d.pop("apparent_temperature_min", UNSET))

        _sunrise = d.pop("sunrise", UNSET)
        sunrise: list[int | str] | Unset = UNSET
        if _sunrise is not UNSET:
            sunrise = []
            for sunrise_item_data in _sunrise:

                def _parse_sunrise_item(data: object) -> int | str:
                    return cast(int | str, data)

                sunrise_item = _parse_sunrise_item(sunrise_item_data)

                sunrise.append(sunrise_item)

        _sunset = d.pop("sunset", UNSET)
        sunset: list[int | str] | Unset = UNSET
        if _sunset is not UNSET:
            sunset = []
            for sunset_item_data in _sunset:

                def _parse_sunset_item(data: object) -> int | str:
                    return cast(int | str, data)

                sunset_item = _parse_sunset_item(sunset_item_data)

                sunset.append(sunset_item)

        daylight_duration = cast(list[float], d.pop("daylight_duration", UNSET))

        sunshine_duration = cast(list[float], d.pop("sunshine_duration", UNSET))

        uv_index_max = cast(list[float], d.pop("uv_index_max", UNSET))

        uv_index_clear_sky_max = cast(list[float], d.pop("uv_index_clear_sky_max", UNSET))

        rain_sum = cast(list[float], d.pop("rain_sum", UNSET))

        showers_sum = cast(list[float], d.pop("showers_sum", UNSET))

        snowfall_sum = cast(list[float], d.pop("snowfall_sum", UNSET))

        precipitation_sum = cast(list[float], d.pop("precipitation_sum", UNSET))

        precipitation_hours = cast(list[float], d.pop("precipitation_hours", UNSET))

        precipitation_probability_max = cast(list[float], d.pop("precipitation_probability_max", UNSET))

        wind_speed_10m_max = cast(list[float], d.pop("wind_speed_10m_max", UNSET))

        wind_gusts_10m_max = cast(list[float], d.pop("wind_gusts_10m_max", UNSET))

        wind_direction_10m_dominant = cast(list[float], d.pop("wind_direction_10m_dominant", UNSET))

        shortwave_radiation_sum = cast(list[float], d.pop("shortwave_radiation_sum", UNSET))

        et0_fao_evapotranspiration = cast(list[float], d.pop("et0_fao_evapotranspiration", UNSET))

        get_v1_forecast_response_200_daily = cls(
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

        get_v1_forecast_response_200_daily.additional_properties = d
        return get_v1_forecast_response_200_daily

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
