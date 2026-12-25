from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200Minutely15")


@_attrs_define
class GetV1ForecastResponse200Minutely15:
    """
    Attributes:
        time (list[int | str] | Unset):
        temperature_2m (list[float] | Unset):
        relative_humidity_2m (list[float] | Unset):
        dew_point_2m (list[float] | Unset):
        apparent_temperature (list[float] | Unset):
        precipitation (list[float] | Unset):
        rain (list[float] | Unset):
        snowfall (list[float] | Unset):
        snowfall_height (list[float] | Unset):
        freezing_level_height (list[float] | Unset):
        sunshine_duration (list[float] | Unset):
        weather_code (list[int] | Unset):
        wind_speed_10m (list[float] | Unset):
        wind_speed_20m (list[float] | Unset):
        wind_speed_50m (list[float] | Unset):
        wind_speed_80m (list[float] | Unset):
        wind_speed_100m (list[float] | Unset):
        wind_direction_10m (list[float] | Unset):
        wind_direction_20m (list[float] | Unset):
        wind_direction_50m (list[float] | Unset):
        wind_direction_80m (list[float] | Unset):
        wind_direction_100m (list[float] | Unset):
        wind_gusts_10m (list[float] | Unset):
        visibility (list[float] | Unset):
        cape (list[float] | Unset):
        lightning_potential (list[float] | Unset):
        is_day (list[int] | Unset):
    """

    time: list[int | str] | Unset = UNSET
    temperature_2m: list[float] | Unset = UNSET
    relative_humidity_2m: list[float] | Unset = UNSET
    dew_point_2m: list[float] | Unset = UNSET
    apparent_temperature: list[float] | Unset = UNSET
    precipitation: list[float] | Unset = UNSET
    rain: list[float] | Unset = UNSET
    snowfall: list[float] | Unset = UNSET
    snowfall_height: list[float] | Unset = UNSET
    freezing_level_height: list[float] | Unset = UNSET
    sunshine_duration: list[float] | Unset = UNSET
    weather_code: list[int] | Unset = UNSET
    wind_speed_10m: list[float] | Unset = UNSET
    wind_speed_20m: list[float] | Unset = UNSET
    wind_speed_50m: list[float] | Unset = UNSET
    wind_speed_80m: list[float] | Unset = UNSET
    wind_speed_100m: list[float] | Unset = UNSET
    wind_direction_10m: list[float] | Unset = UNSET
    wind_direction_20m: list[float] | Unset = UNSET
    wind_direction_50m: list[float] | Unset = UNSET
    wind_direction_80m: list[float] | Unset = UNSET
    wind_direction_100m: list[float] | Unset = UNSET
    wind_gusts_10m: list[float] | Unset = UNSET
    visibility: list[float] | Unset = UNSET
    cape: list[float] | Unset = UNSET
    lightning_potential: list[float] | Unset = UNSET
    is_day: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time: list[int | str] | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = []
            for time_item_data in self.time:
                time_item: int | str
                time_item = time_item_data
                time.append(time_item)

        temperature_2m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_2m, Unset):
            temperature_2m = self.temperature_2m

        relative_humidity_2m: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_2m, Unset):
            relative_humidity_2m = self.relative_humidity_2m

        dew_point_2m: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_2m, Unset):
            dew_point_2m = self.dew_point_2m

        apparent_temperature: list[float] | Unset = UNSET
        if not isinstance(self.apparent_temperature, Unset):
            apparent_temperature = self.apparent_temperature

        precipitation: list[float] | Unset = UNSET
        if not isinstance(self.precipitation, Unset):
            precipitation = self.precipitation

        rain: list[float] | Unset = UNSET
        if not isinstance(self.rain, Unset):
            rain = self.rain

        snowfall: list[float] | Unset = UNSET
        if not isinstance(self.snowfall, Unset):
            snowfall = self.snowfall

        snowfall_height: list[float] | Unset = UNSET
        if not isinstance(self.snowfall_height, Unset):
            snowfall_height = self.snowfall_height

        freezing_level_height: list[float] | Unset = UNSET
        if not isinstance(self.freezing_level_height, Unset):
            freezing_level_height = self.freezing_level_height

        sunshine_duration: list[float] | Unset = UNSET
        if not isinstance(self.sunshine_duration, Unset):
            sunshine_duration = self.sunshine_duration

        weather_code: list[int] | Unset = UNSET
        if not isinstance(self.weather_code, Unset):
            weather_code = self.weather_code

        wind_speed_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_10m, Unset):
            wind_speed_10m = self.wind_speed_10m

        wind_speed_20m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_20m, Unset):
            wind_speed_20m = self.wind_speed_20m

        wind_speed_50m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_50m, Unset):
            wind_speed_50m = self.wind_speed_50m

        wind_speed_80m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_80m, Unset):
            wind_speed_80m = self.wind_speed_80m

        wind_speed_100m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_100m, Unset):
            wind_speed_100m = self.wind_speed_100m

        wind_direction_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_10m, Unset):
            wind_direction_10m = self.wind_direction_10m

        wind_direction_20m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_20m, Unset):
            wind_direction_20m = self.wind_direction_20m

        wind_direction_50m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_50m, Unset):
            wind_direction_50m = self.wind_direction_50m

        wind_direction_80m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_80m, Unset):
            wind_direction_80m = self.wind_direction_80m

        wind_direction_100m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_100m, Unset):
            wind_direction_100m = self.wind_direction_100m

        wind_gusts_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_gusts_10m, Unset):
            wind_gusts_10m = self.wind_gusts_10m

        visibility: list[float] | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility

        cape: list[float] | Unset = UNSET
        if not isinstance(self.cape, Unset):
            cape = self.cape

        lightning_potential: list[float] | Unset = UNSET
        if not isinstance(self.lightning_potential, Unset):
            lightning_potential = self.lightning_potential

        is_day: list[int] | Unset = UNSET
        if not isinstance(self.is_day, Unset):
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
        _time = d.pop("time", UNSET)
        time: list[int | str] | Unset = UNSET
        if _time is not UNSET:
            time = []
            for time_item_data in _time:

                def _parse_time_item(data: object) -> int | str:
                    return cast(int | str, data)

                time_item = _parse_time_item(time_item_data)

                time.append(time_item)

        temperature_2m = cast(list[float], d.pop("temperature_2m", UNSET))

        relative_humidity_2m = cast(list[float], d.pop("relative_humidity_2m", UNSET))

        dew_point_2m = cast(list[float], d.pop("dew_point_2m", UNSET))

        apparent_temperature = cast(list[float], d.pop("apparent_temperature", UNSET))

        precipitation = cast(list[float], d.pop("precipitation", UNSET))

        rain = cast(list[float], d.pop("rain", UNSET))

        snowfall = cast(list[float], d.pop("snowfall", UNSET))

        snowfall_height = cast(list[float], d.pop("snowfall_height", UNSET))

        freezing_level_height = cast(list[float], d.pop("freezing_level_height", UNSET))

        sunshine_duration = cast(list[float], d.pop("sunshine_duration", UNSET))

        weather_code = cast(list[int], d.pop("weather_code", UNSET))

        wind_speed_10m = cast(list[float], d.pop("wind_speed_10m", UNSET))

        wind_speed_20m = cast(list[float], d.pop("wind_speed_20m", UNSET))

        wind_speed_50m = cast(list[float], d.pop("wind_speed_50m", UNSET))

        wind_speed_80m = cast(list[float], d.pop("wind_speed_80m", UNSET))

        wind_speed_100m = cast(list[float], d.pop("wind_speed_100m", UNSET))

        wind_direction_10m = cast(list[float], d.pop("wind_direction_10m", UNSET))

        wind_direction_20m = cast(list[float], d.pop("wind_direction_20m", UNSET))

        wind_direction_50m = cast(list[float], d.pop("wind_direction_50m", UNSET))

        wind_direction_80m = cast(list[float], d.pop("wind_direction_80m", UNSET))

        wind_direction_100m = cast(list[float], d.pop("wind_direction_100m", UNSET))

        wind_gusts_10m = cast(list[float], d.pop("wind_gusts_10m", UNSET))

        visibility = cast(list[float], d.pop("visibility", UNSET))

        cape = cast(list[float], d.pop("cape", UNSET))

        lightning_potential = cast(list[float], d.pop("lightning_potential", UNSET))

        is_day = cast(list[int], d.pop("is_day", UNSET))

        get_v1_forecast_response_200_minutely_15 = cls(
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

        get_v1_forecast_response_200_minutely_15.additional_properties = d
        return get_v1_forecast_response_200_minutely_15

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
