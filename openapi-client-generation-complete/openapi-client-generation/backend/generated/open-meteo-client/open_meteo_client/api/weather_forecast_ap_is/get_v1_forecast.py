import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_forecast_cell_selection import GetV1ForecastCellSelection
from ...models.get_v1_forecast_current_item import GetV1ForecastCurrentItem
from ...models.get_v1_forecast_daily_item import GetV1ForecastDailyItem
from ...models.get_v1_forecast_hourly_item import GetV1ForecastHourlyItem
from ...models.get_v1_forecast_minutely_15_item import GetV1ForecastMinutely15Item
from ...models.get_v1_forecast_models_item import GetV1ForecastModelsItem
from ...models.get_v1_forecast_precipitation_unit import GetV1ForecastPrecipitationUnit
from ...models.get_v1_forecast_response_200 import GetV1ForecastResponse200
from ...models.get_v1_forecast_response_400 import GetV1ForecastResponse400
from ...models.get_v1_forecast_temperature_unit import GetV1ForecastTemperatureUnit
from ...models.get_v1_forecast_timeformat import GetV1ForecastTimeformat
from ...models.get_v1_forecast_wind_speed_unit import GetV1ForecastWindSpeedUnit
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    latitude: str,
    longitude: str,
    hourly: list[GetV1ForecastHourlyItem] | Unset = UNSET,
    daily: list[GetV1ForecastDailyItem] | Unset = UNSET,
    current: list[GetV1ForecastCurrentItem] | Unset = UNSET,
    minutely_15: list[GetV1ForecastMinutely15Item] | Unset = UNSET,
    elevation: float | Unset = UNSET,
    temperature_unit: GetV1ForecastTemperatureUnit | Unset = GetV1ForecastTemperatureUnit.CELSIUS,
    wind_speed_unit: GetV1ForecastWindSpeedUnit | Unset = GetV1ForecastWindSpeedUnit.KMH,
    precipitation_unit: GetV1ForecastPrecipitationUnit | Unset = GetV1ForecastPrecipitationUnit.MM,
    timeformat: GetV1ForecastTimeformat | Unset = GetV1ForecastTimeformat.ISO8601,
    timezone: str | Unset = UNSET,
    past_days: int | Unset = 0,
    forecast_days: int | Unset = 7,
    past_hours: int | Unset = UNSET,
    forecast_hours: int | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    tilt: float | Unset = 0.0,
    azimuth: float | Unset = 0.0,
    cell_selection: GetV1ForecastCellSelection | Unset = UNSET,
    apikey: str | Unset = UNSET,
    models: list[GetV1ForecastModelsItem] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["latitude"] = latitude

    params["longitude"] = longitude

    json_hourly: list[str] | Unset = UNSET
    if not isinstance(hourly, Unset):
        json_hourly = []
        for hourly_item_data in hourly:
            hourly_item = hourly_item_data.value
            json_hourly.append(hourly_item)

    params["hourly"] = json_hourly

    json_daily: list[str] | Unset = UNSET
    if not isinstance(daily, Unset):
        json_daily = []
        for daily_item_data in daily:
            daily_item = daily_item_data.value
            json_daily.append(daily_item)

    params["daily"] = json_daily

    json_current: list[str] | Unset = UNSET
    if not isinstance(current, Unset):
        json_current = []
        for current_item_data in current:
            current_item = current_item_data.value
            json_current.append(current_item)

    params["current"] = json_current

    json_minutely_15: list[str] | Unset = UNSET
    if not isinstance(minutely_15, Unset):
        json_minutely_15 = []
        for minutely_15_item_data in minutely_15:
            minutely_15_item = minutely_15_item_data.value
            json_minutely_15.append(minutely_15_item)

    params["minutely_15"] = json_minutely_15

    params["elevation"] = elevation

    json_temperature_unit: str | Unset = UNSET
    if not isinstance(temperature_unit, Unset):
        json_temperature_unit = temperature_unit.value

    params["temperature_unit"] = json_temperature_unit

    json_wind_speed_unit: str | Unset = UNSET
    if not isinstance(wind_speed_unit, Unset):
        json_wind_speed_unit = wind_speed_unit.value

    params["wind_speed_unit"] = json_wind_speed_unit

    json_precipitation_unit: str | Unset = UNSET
    if not isinstance(precipitation_unit, Unset):
        json_precipitation_unit = precipitation_unit.value

    params["precipitation_unit"] = json_precipitation_unit

    json_timeformat: str | Unset = UNSET
    if not isinstance(timeformat, Unset):
        json_timeformat = timeformat.value

    params["timeformat"] = json_timeformat

    params["timezone"] = timezone

    params["past_days"] = past_days

    params["forecast_days"] = forecast_days

    params["past_hours"] = past_hours

    params["forecast_hours"] = forecast_hours

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

    params["tilt"] = tilt

    params["azimuth"] = azimuth

    json_cell_selection: str | Unset = UNSET
    if not isinstance(cell_selection, Unset):
        json_cell_selection = cell_selection.value

    params["cell_selection"] = json_cell_selection

    params["apikey"] = apikey

    json_models: list[str] | Unset = UNSET
    if not isinstance(models, Unset):
        json_models = []
        for models_item_data in models:
            models_item = models_item_data.value
            json_models.append(models_item)

    params["models"] = json_models

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/forecast",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetV1ForecastResponse200 | GetV1ForecastResponse400 | None:
    if response.status_code == 200:
        response_200 = GetV1ForecastResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1ForecastResponse400.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetV1ForecastResponse200 | GetV1ForecastResponse400]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    latitude: str,
    longitude: str,
    hourly: list[GetV1ForecastHourlyItem] | Unset = UNSET,
    daily: list[GetV1ForecastDailyItem] | Unset = UNSET,
    current: list[GetV1ForecastCurrentItem] | Unset = UNSET,
    minutely_15: list[GetV1ForecastMinutely15Item] | Unset = UNSET,
    elevation: float | Unset = UNSET,
    temperature_unit: GetV1ForecastTemperatureUnit | Unset = GetV1ForecastTemperatureUnit.CELSIUS,
    wind_speed_unit: GetV1ForecastWindSpeedUnit | Unset = GetV1ForecastWindSpeedUnit.KMH,
    precipitation_unit: GetV1ForecastPrecipitationUnit | Unset = GetV1ForecastPrecipitationUnit.MM,
    timeformat: GetV1ForecastTimeformat | Unset = GetV1ForecastTimeformat.ISO8601,
    timezone: str | Unset = UNSET,
    past_days: int | Unset = 0,
    forecast_days: int | Unset = 7,
    past_hours: int | Unset = UNSET,
    forecast_hours: int | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    tilt: float | Unset = 0.0,
    azimuth: float | Unset = 0.0,
    cell_selection: GetV1ForecastCellSelection | Unset = UNSET,
    apikey: str | Unset = UNSET,
    models: list[GetV1ForecastModelsItem] | Unset = UNSET,
) -> Response[GetV1ForecastResponse200 | GetV1ForecastResponse400]:
    """Open-Meteo Weather Forecast API

     Open-Meteo offers free weather forecast APIs for open-source developers and non-commercial use.

    Args:
        latitude (str):
        longitude (str):
        hourly (list[GetV1ForecastHourlyItem] | Unset):
        daily (list[GetV1ForecastDailyItem] | Unset):
        current (list[GetV1ForecastCurrentItem] | Unset):
        minutely_15 (list[GetV1ForecastMinutely15Item] | Unset):
        elevation (float | Unset):
        temperature_unit (GetV1ForecastTemperatureUnit | Unset):  Default:
            GetV1ForecastTemperatureUnit.CELSIUS.
        wind_speed_unit (GetV1ForecastWindSpeedUnit | Unset):  Default:
            GetV1ForecastWindSpeedUnit.KMH.
        precipitation_unit (GetV1ForecastPrecipitationUnit | Unset):  Default:
            GetV1ForecastPrecipitationUnit.MM.
        timeformat (GetV1ForecastTimeformat | Unset):  Default: GetV1ForecastTimeformat.ISO8601.
        timezone (str | Unset):
        past_days (int | Unset):  Default: 0.
        forecast_days (int | Unset):  Default: 7.
        past_hours (int | Unset):
        forecast_hours (int | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        tilt (float | Unset):  Default: 0.0.
        azimuth (float | Unset):  Default: 0.0.
        cell_selection (GetV1ForecastCellSelection | Unset):
        apikey (str | Unset):
        models (list[GetV1ForecastModelsItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetV1ForecastResponse200 | GetV1ForecastResponse400]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
        hourly=hourly,
        daily=daily,
        current=current,
        minutely_15=minutely_15,
        elevation=elevation,
        temperature_unit=temperature_unit,
        wind_speed_unit=wind_speed_unit,
        precipitation_unit=precipitation_unit,
        timeformat=timeformat,
        timezone=timezone,
        past_days=past_days,
        forecast_days=forecast_days,
        past_hours=past_hours,
        forecast_hours=forecast_hours,
        start_date=start_date,
        end_date=end_date,
        tilt=tilt,
        azimuth=azimuth,
        cell_selection=cell_selection,
        apikey=apikey,
        models=models,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    latitude: str,
    longitude: str,
    hourly: list[GetV1ForecastHourlyItem] | Unset = UNSET,
    daily: list[GetV1ForecastDailyItem] | Unset = UNSET,
    current: list[GetV1ForecastCurrentItem] | Unset = UNSET,
    minutely_15: list[GetV1ForecastMinutely15Item] | Unset = UNSET,
    elevation: float | Unset = UNSET,
    temperature_unit: GetV1ForecastTemperatureUnit | Unset = GetV1ForecastTemperatureUnit.CELSIUS,
    wind_speed_unit: GetV1ForecastWindSpeedUnit | Unset = GetV1ForecastWindSpeedUnit.KMH,
    precipitation_unit: GetV1ForecastPrecipitationUnit | Unset = GetV1ForecastPrecipitationUnit.MM,
    timeformat: GetV1ForecastTimeformat | Unset = GetV1ForecastTimeformat.ISO8601,
    timezone: str | Unset = UNSET,
    past_days: int | Unset = 0,
    forecast_days: int | Unset = 7,
    past_hours: int | Unset = UNSET,
    forecast_hours: int | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    tilt: float | Unset = 0.0,
    azimuth: float | Unset = 0.0,
    cell_selection: GetV1ForecastCellSelection | Unset = UNSET,
    apikey: str | Unset = UNSET,
    models: list[GetV1ForecastModelsItem] | Unset = UNSET,
) -> GetV1ForecastResponse200 | GetV1ForecastResponse400 | None:
    """Open-Meteo Weather Forecast API

     Open-Meteo offers free weather forecast APIs for open-source developers and non-commercial use.

    Args:
        latitude (str):
        longitude (str):
        hourly (list[GetV1ForecastHourlyItem] | Unset):
        daily (list[GetV1ForecastDailyItem] | Unset):
        current (list[GetV1ForecastCurrentItem] | Unset):
        minutely_15 (list[GetV1ForecastMinutely15Item] | Unset):
        elevation (float | Unset):
        temperature_unit (GetV1ForecastTemperatureUnit | Unset):  Default:
            GetV1ForecastTemperatureUnit.CELSIUS.
        wind_speed_unit (GetV1ForecastWindSpeedUnit | Unset):  Default:
            GetV1ForecastWindSpeedUnit.KMH.
        precipitation_unit (GetV1ForecastPrecipitationUnit | Unset):  Default:
            GetV1ForecastPrecipitationUnit.MM.
        timeformat (GetV1ForecastTimeformat | Unset):  Default: GetV1ForecastTimeformat.ISO8601.
        timezone (str | Unset):
        past_days (int | Unset):  Default: 0.
        forecast_days (int | Unset):  Default: 7.
        past_hours (int | Unset):
        forecast_hours (int | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        tilt (float | Unset):  Default: 0.0.
        azimuth (float | Unset):  Default: 0.0.
        cell_selection (GetV1ForecastCellSelection | Unset):
        apikey (str | Unset):
        models (list[GetV1ForecastModelsItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetV1ForecastResponse200 | GetV1ForecastResponse400
    """

    return sync_detailed(
        client=client,
        latitude=latitude,
        longitude=longitude,
        hourly=hourly,
        daily=daily,
        current=current,
        minutely_15=minutely_15,
        elevation=elevation,
        temperature_unit=temperature_unit,
        wind_speed_unit=wind_speed_unit,
        precipitation_unit=precipitation_unit,
        timeformat=timeformat,
        timezone=timezone,
        past_days=past_days,
        forecast_days=forecast_days,
        past_hours=past_hours,
        forecast_hours=forecast_hours,
        start_date=start_date,
        end_date=end_date,
        tilt=tilt,
        azimuth=azimuth,
        cell_selection=cell_selection,
        apikey=apikey,
        models=models,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    latitude: str,
    longitude: str,
    hourly: list[GetV1ForecastHourlyItem] | Unset = UNSET,
    daily: list[GetV1ForecastDailyItem] | Unset = UNSET,
    current: list[GetV1ForecastCurrentItem] | Unset = UNSET,
    minutely_15: list[GetV1ForecastMinutely15Item] | Unset = UNSET,
    elevation: float | Unset = UNSET,
    temperature_unit: GetV1ForecastTemperatureUnit | Unset = GetV1ForecastTemperatureUnit.CELSIUS,
    wind_speed_unit: GetV1ForecastWindSpeedUnit | Unset = GetV1ForecastWindSpeedUnit.KMH,
    precipitation_unit: GetV1ForecastPrecipitationUnit | Unset = GetV1ForecastPrecipitationUnit.MM,
    timeformat: GetV1ForecastTimeformat | Unset = GetV1ForecastTimeformat.ISO8601,
    timezone: str | Unset = UNSET,
    past_days: int | Unset = 0,
    forecast_days: int | Unset = 7,
    past_hours: int | Unset = UNSET,
    forecast_hours: int | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    tilt: float | Unset = 0.0,
    azimuth: float | Unset = 0.0,
    cell_selection: GetV1ForecastCellSelection | Unset = UNSET,
    apikey: str | Unset = UNSET,
    models: list[GetV1ForecastModelsItem] | Unset = UNSET,
) -> Response[GetV1ForecastResponse200 | GetV1ForecastResponse400]:
    """Open-Meteo Weather Forecast API

     Open-Meteo offers free weather forecast APIs for open-source developers and non-commercial use.

    Args:
        latitude (str):
        longitude (str):
        hourly (list[GetV1ForecastHourlyItem] | Unset):
        daily (list[GetV1ForecastDailyItem] | Unset):
        current (list[GetV1ForecastCurrentItem] | Unset):
        minutely_15 (list[GetV1ForecastMinutely15Item] | Unset):
        elevation (float | Unset):
        temperature_unit (GetV1ForecastTemperatureUnit | Unset):  Default:
            GetV1ForecastTemperatureUnit.CELSIUS.
        wind_speed_unit (GetV1ForecastWindSpeedUnit | Unset):  Default:
            GetV1ForecastWindSpeedUnit.KMH.
        precipitation_unit (GetV1ForecastPrecipitationUnit | Unset):  Default:
            GetV1ForecastPrecipitationUnit.MM.
        timeformat (GetV1ForecastTimeformat | Unset):  Default: GetV1ForecastTimeformat.ISO8601.
        timezone (str | Unset):
        past_days (int | Unset):  Default: 0.
        forecast_days (int | Unset):  Default: 7.
        past_hours (int | Unset):
        forecast_hours (int | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        tilt (float | Unset):  Default: 0.0.
        azimuth (float | Unset):  Default: 0.0.
        cell_selection (GetV1ForecastCellSelection | Unset):
        apikey (str | Unset):
        models (list[GetV1ForecastModelsItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetV1ForecastResponse200 | GetV1ForecastResponse400]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
        hourly=hourly,
        daily=daily,
        current=current,
        minutely_15=minutely_15,
        elevation=elevation,
        temperature_unit=temperature_unit,
        wind_speed_unit=wind_speed_unit,
        precipitation_unit=precipitation_unit,
        timeformat=timeformat,
        timezone=timezone,
        past_days=past_days,
        forecast_days=forecast_days,
        past_hours=past_hours,
        forecast_hours=forecast_hours,
        start_date=start_date,
        end_date=end_date,
        tilt=tilt,
        azimuth=azimuth,
        cell_selection=cell_selection,
        apikey=apikey,
        models=models,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    latitude: str,
    longitude: str,
    hourly: list[GetV1ForecastHourlyItem] | Unset = UNSET,
    daily: list[GetV1ForecastDailyItem] | Unset = UNSET,
    current: list[GetV1ForecastCurrentItem] | Unset = UNSET,
    minutely_15: list[GetV1ForecastMinutely15Item] | Unset = UNSET,
    elevation: float | Unset = UNSET,
    temperature_unit: GetV1ForecastTemperatureUnit | Unset = GetV1ForecastTemperatureUnit.CELSIUS,
    wind_speed_unit: GetV1ForecastWindSpeedUnit | Unset = GetV1ForecastWindSpeedUnit.KMH,
    precipitation_unit: GetV1ForecastPrecipitationUnit | Unset = GetV1ForecastPrecipitationUnit.MM,
    timeformat: GetV1ForecastTimeformat | Unset = GetV1ForecastTimeformat.ISO8601,
    timezone: str | Unset = UNSET,
    past_days: int | Unset = 0,
    forecast_days: int | Unset = 7,
    past_hours: int | Unset = UNSET,
    forecast_hours: int | Unset = UNSET,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    tilt: float | Unset = 0.0,
    azimuth: float | Unset = 0.0,
    cell_selection: GetV1ForecastCellSelection | Unset = UNSET,
    apikey: str | Unset = UNSET,
    models: list[GetV1ForecastModelsItem] | Unset = UNSET,
) -> GetV1ForecastResponse200 | GetV1ForecastResponse400 | None:
    """Open-Meteo Weather Forecast API

     Open-Meteo offers free weather forecast APIs for open-source developers and non-commercial use.

    Args:
        latitude (str):
        longitude (str):
        hourly (list[GetV1ForecastHourlyItem] | Unset):
        daily (list[GetV1ForecastDailyItem] | Unset):
        current (list[GetV1ForecastCurrentItem] | Unset):
        minutely_15 (list[GetV1ForecastMinutely15Item] | Unset):
        elevation (float | Unset):
        temperature_unit (GetV1ForecastTemperatureUnit | Unset):  Default:
            GetV1ForecastTemperatureUnit.CELSIUS.
        wind_speed_unit (GetV1ForecastWindSpeedUnit | Unset):  Default:
            GetV1ForecastWindSpeedUnit.KMH.
        precipitation_unit (GetV1ForecastPrecipitationUnit | Unset):  Default:
            GetV1ForecastPrecipitationUnit.MM.
        timeformat (GetV1ForecastTimeformat | Unset):  Default: GetV1ForecastTimeformat.ISO8601.
        timezone (str | Unset):
        past_days (int | Unset):  Default: 0.
        forecast_days (int | Unset):  Default: 7.
        past_hours (int | Unset):
        forecast_hours (int | Unset):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        tilt (float | Unset):  Default: 0.0.
        azimuth (float | Unset):  Default: 0.0.
        cell_selection (GetV1ForecastCellSelection | Unset):
        apikey (str | Unset):
        models (list[GetV1ForecastModelsItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetV1ForecastResponse200 | GetV1ForecastResponse400
    """

    return (
        await asyncio_detailed(
            client=client,
            latitude=latitude,
            longitude=longitude,
            hourly=hourly,
            daily=daily,
            current=current,
            minutely_15=minutely_15,
            elevation=elevation,
            temperature_unit=temperature_unit,
            wind_speed_unit=wind_speed_unit,
            precipitation_unit=precipitation_unit,
            timeformat=timeformat,
            timezone=timezone,
            past_days=past_days,
            forecast_days=forecast_days,
            past_hours=past_hours,
            forecast_hours=forecast_hours,
            start_date=start_date,
            end_date=end_date,
            tilt=tilt,
            azimuth=azimuth,
            cell_selection=cell_selection,
            apikey=apikey,
            models=models,
        )
    ).parsed
