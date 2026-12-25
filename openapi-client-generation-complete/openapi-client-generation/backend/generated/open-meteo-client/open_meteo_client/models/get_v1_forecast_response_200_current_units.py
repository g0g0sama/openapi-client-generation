from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200CurrentUnits")


@_attrs_define
class GetV1ForecastResponse200CurrentUnits:
    """
    Attributes:
        time (str | Unset):
        temperature_2m (str | Unset):
        relative_humidity_2m (str | Unset):
        apparent_temperature (str | Unset):
        is_day (str | Unset):
        precipitation (str | Unset):
        rain (str | Unset):
        showers (str | Unset):
        snowfall (str | Unset):
        weather_code (str | Unset):
        cloud_cover (str | Unset):
        pressure_msl (str | Unset):
        surface_pressure (str | Unset):
        wind_speed_10m (str | Unset):
        wind_direction_10m (str | Unset):
        wind_gusts_10m (str | Unset):
    """

    time: str | Unset = UNSET
    temperature_2m: str | Unset = UNSET
    relative_humidity_2m: str | Unset = UNSET
    apparent_temperature: str | Unset = UNSET
    is_day: str | Unset = UNSET
    precipitation: str | Unset = UNSET
    rain: str | Unset = UNSET
    showers: str | Unset = UNSET
    snowfall: str | Unset = UNSET
    weather_code: str | Unset = UNSET
    cloud_cover: str | Unset = UNSET
    pressure_msl: str | Unset = UNSET
    surface_pressure: str | Unset = UNSET
    wind_speed_10m: str | Unset = UNSET
    wind_direction_10m: str | Unset = UNSET
    wind_gusts_10m: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        temperature_2m = self.temperature_2m

        relative_humidity_2m = self.relative_humidity_2m

        apparent_temperature = self.apparent_temperature

        is_day = self.is_day

        precipitation = self.precipitation

        rain = self.rain

        showers = self.showers

        snowfall = self.snowfall

        weather_code = self.weather_code

        cloud_cover = self.cloud_cover

        pressure_msl = self.pressure_msl

        surface_pressure = self.surface_pressure

        wind_speed_10m = self.wind_speed_10m

        wind_direction_10m = self.wind_direction_10m

        wind_gusts_10m = self.wind_gusts_10m

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if temperature_2m is not UNSET:
            field_dict["temperature_2m"] = temperature_2m
        if relative_humidity_2m is not UNSET:
            field_dict["relative_humidity_2m"] = relative_humidity_2m
        if apparent_temperature is not UNSET:
            field_dict["apparent_temperature"] = apparent_temperature
        if is_day is not UNSET:
            field_dict["is_day"] = is_day
        if precipitation is not UNSET:
            field_dict["precipitation"] = precipitation
        if rain is not UNSET:
            field_dict["rain"] = rain
        if showers is not UNSET:
            field_dict["showers"] = showers
        if snowfall is not UNSET:
            field_dict["snowfall"] = snowfall
        if weather_code is not UNSET:
            field_dict["weather_code"] = weather_code
        if cloud_cover is not UNSET:
            field_dict["cloud_cover"] = cloud_cover
        if pressure_msl is not UNSET:
            field_dict["pressure_msl"] = pressure_msl
        if surface_pressure is not UNSET:
            field_dict["surface_pressure"] = surface_pressure
        if wind_speed_10m is not UNSET:
            field_dict["wind_speed_10m"] = wind_speed_10m
        if wind_direction_10m is not UNSET:
            field_dict["wind_direction_10m"] = wind_direction_10m
        if wind_gusts_10m is not UNSET:
            field_dict["wind_gusts_10m"] = wind_gusts_10m

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time", UNSET)

        temperature_2m = d.pop("temperature_2m", UNSET)

        relative_humidity_2m = d.pop("relative_humidity_2m", UNSET)

        apparent_temperature = d.pop("apparent_temperature", UNSET)

        is_day = d.pop("is_day", UNSET)

        precipitation = d.pop("precipitation", UNSET)

        rain = d.pop("rain", UNSET)

        showers = d.pop("showers", UNSET)

        snowfall = d.pop("snowfall", UNSET)

        weather_code = d.pop("weather_code", UNSET)

        cloud_cover = d.pop("cloud_cover", UNSET)

        pressure_msl = d.pop("pressure_msl", UNSET)

        surface_pressure = d.pop("surface_pressure", UNSET)

        wind_speed_10m = d.pop("wind_speed_10m", UNSET)

        wind_direction_10m = d.pop("wind_direction_10m", UNSET)

        wind_gusts_10m = d.pop("wind_gusts_10m", UNSET)

        get_v1_forecast_response_200_current_units = cls(
            time=time,
            temperature_2m=temperature_2m,
            relative_humidity_2m=relative_humidity_2m,
            apparent_temperature=apparent_temperature,
            is_day=is_day,
            precipitation=precipitation,
            rain=rain,
            showers=showers,
            snowfall=snowfall,
            weather_code=weather_code,
            cloud_cover=cloud_cover,
            pressure_msl=pressure_msl,
            surface_pressure=surface_pressure,
            wind_speed_10m=wind_speed_10m,
            wind_direction_10m=wind_direction_10m,
            wind_gusts_10m=wind_gusts_10m,
        )

        get_v1_forecast_response_200_current_units.additional_properties = d
        return get_v1_forecast_response_200_current_units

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
