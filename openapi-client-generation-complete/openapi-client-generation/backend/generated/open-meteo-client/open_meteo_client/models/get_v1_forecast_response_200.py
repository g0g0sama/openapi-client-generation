from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_forecast_response_200_current import GetV1ForecastResponse200Current
    from ..models.get_v1_forecast_response_200_current_units import GetV1ForecastResponse200CurrentUnits
    from ..models.get_v1_forecast_response_200_daily import GetV1ForecastResponse200Daily
    from ..models.get_v1_forecast_response_200_daily_units import GetV1ForecastResponse200DailyUnits
    from ..models.get_v1_forecast_response_200_hourly import GetV1ForecastResponse200Hourly
    from ..models.get_v1_forecast_response_200_hourly_units import GetV1ForecastResponse200HourlyUnits
    from ..models.get_v1_forecast_response_200_minutely_15 import GetV1ForecastResponse200Minutely15
    from ..models.get_v1_forecast_response_200_minutely_15_units import GetV1ForecastResponse200Minutely15Units


T = TypeVar("T", bound="GetV1ForecastResponse200")


@_attrs_define
class GetV1ForecastResponse200:
    """
    Attributes:
        latitude (float | Unset):
        longitude (float | Unset):
        elevation (float | Unset):
        generationtime_ms (float | Unset):
        utc_offset_seconds (int | Unset):
        timezone (str | Unset):
        timezone_abbreviation (str | Unset):
        hourly (GetV1ForecastResponse200Hourly | Unset):
        hourly_units (GetV1ForecastResponse200HourlyUnits | Unset):
        daily (GetV1ForecastResponse200Daily | Unset):
        daily_units (GetV1ForecastResponse200DailyUnits | Unset):
        current (GetV1ForecastResponse200Current | Unset):
        current_units (GetV1ForecastResponse200CurrentUnits | Unset):
        minutely_15 (GetV1ForecastResponse200Minutely15 | Unset):
        minutely_15_units (GetV1ForecastResponse200Minutely15Units | Unset):
    """

    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    elevation: float | Unset = UNSET
    generationtime_ms: float | Unset = UNSET
    utc_offset_seconds: int | Unset = UNSET
    timezone: str | Unset = UNSET
    timezone_abbreviation: str | Unset = UNSET
    hourly: GetV1ForecastResponse200Hourly | Unset = UNSET
    hourly_units: GetV1ForecastResponse200HourlyUnits | Unset = UNSET
    daily: GetV1ForecastResponse200Daily | Unset = UNSET
    daily_units: GetV1ForecastResponse200DailyUnits | Unset = UNSET
    current: GetV1ForecastResponse200Current | Unset = UNSET
    current_units: GetV1ForecastResponse200CurrentUnits | Unset = UNSET
    minutely_15: GetV1ForecastResponse200Minutely15 | Unset = UNSET
    minutely_15_units: GetV1ForecastResponse200Minutely15Units | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        latitude = self.latitude

        longitude = self.longitude

        elevation = self.elevation

        generationtime_ms = self.generationtime_ms

        utc_offset_seconds = self.utc_offset_seconds

        timezone = self.timezone

        timezone_abbreviation = self.timezone_abbreviation

        hourly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hourly, Unset):
            hourly = self.hourly.to_dict()

        hourly_units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hourly_units, Unset):
            hourly_units = self.hourly_units.to_dict()

        daily: dict[str, Any] | Unset = UNSET
        if not isinstance(self.daily, Unset):
            daily = self.daily.to_dict()

        daily_units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.daily_units, Unset):
            daily_units = self.daily_units.to_dict()

        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()

        current_units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_units, Unset):
            current_units = self.current_units.to_dict()

        minutely_15: dict[str, Any] | Unset = UNSET
        if not isinstance(self.minutely_15, Unset):
            minutely_15 = self.minutely_15.to_dict()

        minutely_15_units: dict[str, Any] | Unset = UNSET
        if not isinstance(self.minutely_15_units, Unset):
            minutely_15_units = self.minutely_15_units.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if elevation is not UNSET:
            field_dict["elevation"] = elevation
        if generationtime_ms is not UNSET:
            field_dict["generationtime_ms"] = generationtime_ms
        if utc_offset_seconds is not UNSET:
            field_dict["utc_offset_seconds"] = utc_offset_seconds
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if timezone_abbreviation is not UNSET:
            field_dict["timezone_abbreviation"] = timezone_abbreviation
        if hourly is not UNSET:
            field_dict["hourly"] = hourly
        if hourly_units is not UNSET:
            field_dict["hourly_units"] = hourly_units
        if daily is not UNSET:
            field_dict["daily"] = daily
        if daily_units is not UNSET:
            field_dict["daily_units"] = daily_units
        if current is not UNSET:
            field_dict["current"] = current
        if current_units is not UNSET:
            field_dict["current_units"] = current_units
        if minutely_15 is not UNSET:
            field_dict["minutely_15"] = minutely_15
        if minutely_15_units is not UNSET:
            field_dict["minutely_15_units"] = minutely_15_units

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_forecast_response_200_current import GetV1ForecastResponse200Current
        from ..models.get_v1_forecast_response_200_current_units import GetV1ForecastResponse200CurrentUnits
        from ..models.get_v1_forecast_response_200_daily import GetV1ForecastResponse200Daily
        from ..models.get_v1_forecast_response_200_daily_units import GetV1ForecastResponse200DailyUnits
        from ..models.get_v1_forecast_response_200_hourly import GetV1ForecastResponse200Hourly
        from ..models.get_v1_forecast_response_200_hourly_units import GetV1ForecastResponse200HourlyUnits
        from ..models.get_v1_forecast_response_200_minutely_15 import GetV1ForecastResponse200Minutely15
        from ..models.get_v1_forecast_response_200_minutely_15_units import GetV1ForecastResponse200Minutely15Units

        d = dict(src_dict)
        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        elevation = d.pop("elevation", UNSET)

        generationtime_ms = d.pop("generationtime_ms", UNSET)

        utc_offset_seconds = d.pop("utc_offset_seconds", UNSET)

        timezone = d.pop("timezone", UNSET)

        timezone_abbreviation = d.pop("timezone_abbreviation", UNSET)

        _hourly = d.pop("hourly", UNSET)
        hourly: GetV1ForecastResponse200Hourly | Unset
        if isinstance(_hourly, Unset):
            hourly = UNSET
        else:
            hourly = GetV1ForecastResponse200Hourly.from_dict(_hourly)

        _hourly_units = d.pop("hourly_units", UNSET)
        hourly_units: GetV1ForecastResponse200HourlyUnits | Unset
        if isinstance(_hourly_units, Unset):
            hourly_units = UNSET
        else:
            hourly_units = GetV1ForecastResponse200HourlyUnits.from_dict(_hourly_units)

        _daily = d.pop("daily", UNSET)
        daily: GetV1ForecastResponse200Daily | Unset
        if isinstance(_daily, Unset):
            daily = UNSET
        else:
            daily = GetV1ForecastResponse200Daily.from_dict(_daily)

        _daily_units = d.pop("daily_units", UNSET)
        daily_units: GetV1ForecastResponse200DailyUnits | Unset
        if isinstance(_daily_units, Unset):
            daily_units = UNSET
        else:
            daily_units = GetV1ForecastResponse200DailyUnits.from_dict(_daily_units)

        _current = d.pop("current", UNSET)
        current: GetV1ForecastResponse200Current | Unset
        if isinstance(_current, Unset):
            current = UNSET
        else:
            current = GetV1ForecastResponse200Current.from_dict(_current)

        _current_units = d.pop("current_units", UNSET)
        current_units: GetV1ForecastResponse200CurrentUnits | Unset
        if isinstance(_current_units, Unset):
            current_units = UNSET
        else:
            current_units = GetV1ForecastResponse200CurrentUnits.from_dict(_current_units)

        _minutely_15 = d.pop("minutely_15", UNSET)
        minutely_15: GetV1ForecastResponse200Minutely15 | Unset
        if isinstance(_minutely_15, Unset):
            minutely_15 = UNSET
        else:
            minutely_15 = GetV1ForecastResponse200Minutely15.from_dict(_minutely_15)

        _minutely_15_units = d.pop("minutely_15_units", UNSET)
        minutely_15_units: GetV1ForecastResponse200Minutely15Units | Unset
        if isinstance(_minutely_15_units, Unset):
            minutely_15_units = UNSET
        else:
            minutely_15_units = GetV1ForecastResponse200Minutely15Units.from_dict(_minutely_15_units)

        get_v1_forecast_response_200 = cls(
            latitude=latitude,
            longitude=longitude,
            elevation=elevation,
            generationtime_ms=generationtime_ms,
            utc_offset_seconds=utc_offset_seconds,
            timezone=timezone,
            timezone_abbreviation=timezone_abbreviation,
            hourly=hourly,
            hourly_units=hourly_units,
            daily=daily,
            daily_units=daily_units,
            current=current,
            current_units=current_units,
            minutely_15=minutely_15,
            minutely_15_units=minutely_15_units,
        )

        get_v1_forecast_response_200.additional_properties = d
        return get_v1_forecast_response_200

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
