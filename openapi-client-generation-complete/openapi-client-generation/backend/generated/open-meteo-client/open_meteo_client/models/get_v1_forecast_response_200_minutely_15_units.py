from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200Minutely15Units")


@_attrs_define
class GetV1ForecastResponse200Minutely15Units:
    """
    Attributes:
        time (str | Unset):
        temperature_2m (str | Unset):
        relative_humidity_2m (str | Unset):
        dew_point_2m (str | Unset):
        apparent_temperature (str | Unset):
        precipitation (str | Unset):
        rain (str | Unset):
        snowfall (str | Unset):
        snowfall_height (str | Unset):
        freezing_level_height (str | Unset):
        sunshine_duration (str | Unset):
        weather_code (str | Unset):
        wind_speed_10m (str | Unset):
        wind_speed_20m (str | Unset):
        wind_speed_50m (str | Unset):
        wind_speed_80m (str | Unset):
        wind_speed_100m (str | Unset):
        wind_direction_10m (str | Unset):
        wind_direction_20m (str | Unset):
        wind_direction_50m (str | Unset):
        wind_direction_80m (str | Unset):
        wind_direction_100m (str | Unset):
        wind_gusts_10m (str | Unset):
        visibility (str | Unset):
        cape (str | Unset):
        lightning_potential (str | Unset):
        is_day (str | Unset):
    """

    time: str | Unset = UNSET
    temperature_2m: str | Unset = UNSET
    relative_humidity_2m: str | Unset = UNSET
    dew_point_2m: str | Unset = UNSET
    apparent_temperature: str | Unset = UNSET
    precipitation: str | Unset = UNSET
    rain: str | Unset = UNSET
    snowfall: str | Unset = UNSET
    snowfall_height: str | Unset = UNSET
    freezing_level_height: str | Unset = UNSET
    sunshine_duration: str | Unset = UNSET
    weather_code: str | Unset = UNSET
    wind_speed_10m: str | Unset = UNSET
    wind_speed_20m: str | Unset = UNSET
    wind_speed_50m: str | Unset = UNSET
    wind_speed_80m: str | Unset = UNSET
    wind_speed_100m: str | Unset = UNSET
    wind_direction_10m: str | Unset = UNSET
    wind_direction_20m: str | Unset = UNSET
    wind_direction_50m: str | Unset = UNSET
    wind_direction_80m: str | Unset = UNSET
    wind_direction_100m: str | Unset = UNSET
    wind_gusts_10m: str | Unset = UNSET
    visibility: str | Unset = UNSET
    cape: str | Unset = UNSET
    lightning_potential: str | Unset = UNSET
    is_day: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        temperature_2m = self.temperature_2m

        relative_humidity_2m = self.relative_humidity_2m

        dew_point_2m = self.dew_point_2m

        apparent_temperature = self.apparent_temperature

        precipitation = self.precipitation

        rain = self.rain

        snowfall = self.snowfall

        snowfall_height = self.snowfall_height

        freezing_level_height = self.freezing_level_height

        sunshine_duration = self.sunshine_duration

        weather_code = self.weather_code

        wind_speed_10m = self.wind_speed_10m

        wind_speed_20m = self.wind_speed_20m

        wind_speed_50m = self.wind_speed_50m

        wind_speed_80m = self.wind_speed_80m

        wind_speed_100m = self.wind_speed_100m

        wind_direction_10m = self.wind_direction_10m

        wind_direction_20m = self.wind_direction_20m

        wind_direction_50m = self.wind_direction_50m

        wind_direction_80m = self.wind_direction_80m

        wind_direction_100m = self.wind_direction_100m

        wind_gusts_10m = self.wind_gusts_10m

        visibility = self.visibility

        cape = self.cape

        lightning_potential = self.lightning_potential

        is_day = self.is_day

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if temperature_2m is not UNSET:
            field_dict["temperature_2m"] = temperature_2m
        if relative_humidity_2m is not UNSET:
            field_dict["relative_humidity_2m"] = relative_humidity_2m
        if dew_point_2m is not UNSET:
            field_dict["dew_point_2m"] = dew_point_2m
        if apparent_temperature is not UNSET:
            field_dict["apparent_temperature"] = apparent_temperature
        if precipitation is not UNSET:
            field_dict["precipitation"] = precipitation
        if rain is not UNSET:
            field_dict["rain"] = rain
        if snowfall is not UNSET:
            field_dict["snowfall"] = snowfall
        if snowfall_height is not UNSET:
            field_dict["snowfall_height"] = snowfall_height
        if freezing_level_height is not UNSET:
            field_dict["freezing_level_height"] = freezing_level_height
        if sunshine_duration is not UNSET:
            field_dict["sunshine_duration"] = sunshine_duration
        if weather_code is not UNSET:
            field_dict["weather_code"] = weather_code
        if wind_speed_10m is not UNSET:
            field_dict["wind_speed_10m"] = wind_speed_10m
        if wind_speed_20m is not UNSET:
            field_dict["wind_speed_20m"] = wind_speed_20m
        if wind_speed_50m is not UNSET:
            field_dict["wind_speed_50m"] = wind_speed_50m
        if wind_speed_80m is not UNSET:
            field_dict["wind_speed_80m"] = wind_speed_80m
        if wind_speed_100m is not UNSET:
            field_dict["wind_speed_100m"] = wind_speed_100m
        if wind_direction_10m is not UNSET:
            field_dict["wind_direction_10m"] = wind_direction_10m
        if wind_direction_20m is not UNSET:
            field_dict["wind_direction_20m"] = wind_direction_20m
        if wind_direction_50m is not UNSET:
            field_dict["wind_direction_50m"] = wind_direction_50m
        if wind_direction_80m is not UNSET:
            field_dict["wind_direction_80m"] = wind_direction_80m
        if wind_direction_100m is not UNSET:
            field_dict["wind_direction_100m"] = wind_direction_100m
        if wind_gusts_10m is not UNSET:
            field_dict["wind_gusts_10m"] = wind_gusts_10m
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if cape is not UNSET:
            field_dict["cape"] = cape
        if lightning_potential is not UNSET:
            field_dict["lightning_potential"] = lightning_potential
        if is_day is not UNSET:
            field_dict["is_day"] = is_day

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time", UNSET)

        temperature_2m = d.pop("temperature_2m", UNSET)

        relative_humidity_2m = d.pop("relative_humidity_2m", UNSET)

        dew_point_2m = d.pop("dew_point_2m", UNSET)

        apparent_temperature = d.pop("apparent_temperature", UNSET)

        precipitation = d.pop("precipitation", UNSET)

        rain = d.pop("rain", UNSET)

        snowfall = d.pop("snowfall", UNSET)

        snowfall_height = d.pop("snowfall_height", UNSET)

        freezing_level_height = d.pop("freezing_level_height", UNSET)

        sunshine_duration = d.pop("sunshine_duration", UNSET)

        weather_code = d.pop("weather_code", UNSET)

        wind_speed_10m = d.pop("wind_speed_10m", UNSET)

        wind_speed_20m = d.pop("wind_speed_20m", UNSET)

        wind_speed_50m = d.pop("wind_speed_50m", UNSET)

        wind_speed_80m = d.pop("wind_speed_80m", UNSET)

        wind_speed_100m = d.pop("wind_speed_100m", UNSET)

        wind_direction_10m = d.pop("wind_direction_10m", UNSET)

        wind_direction_20m = d.pop("wind_direction_20m", UNSET)

        wind_direction_50m = d.pop("wind_direction_50m", UNSET)

        wind_direction_80m = d.pop("wind_direction_80m", UNSET)

        wind_direction_100m = d.pop("wind_direction_100m", UNSET)

        wind_gusts_10m = d.pop("wind_gusts_10m", UNSET)

        visibility = d.pop("visibility", UNSET)

        cape = d.pop("cape", UNSET)

        lightning_potential = d.pop("lightning_potential", UNSET)

        is_day = d.pop("is_day", UNSET)

        get_v1_forecast_response_200_minutely_15_units = cls(
            time=time,
            temperature_2m=temperature_2m,
            relative_humidity_2m=relative_humidity_2m,
            dew_point_2m=dew_point_2m,
            apparent_temperature=apparent_temperature,
            precipitation=precipitation,
            rain=rain,
            snowfall=snowfall,
            snowfall_height=snowfall_height,
            freezing_level_height=freezing_level_height,
            sunshine_duration=sunshine_duration,
            weather_code=weather_code,
            wind_speed_10m=wind_speed_10m,
            wind_speed_20m=wind_speed_20m,
            wind_speed_50m=wind_speed_50m,
            wind_speed_80m=wind_speed_80m,
            wind_speed_100m=wind_speed_100m,
            wind_direction_10m=wind_direction_10m,
            wind_direction_20m=wind_direction_20m,
            wind_direction_50m=wind_direction_50m,
            wind_direction_80m=wind_direction_80m,
            wind_direction_100m=wind_direction_100m,
            wind_gusts_10m=wind_gusts_10m,
            visibility=visibility,
            cape=cape,
            lightning_potential=lightning_potential,
            is_day=is_day,
        )

        get_v1_forecast_response_200_minutely_15_units.additional_properties = d
        return get_v1_forecast_response_200_minutely_15_units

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
