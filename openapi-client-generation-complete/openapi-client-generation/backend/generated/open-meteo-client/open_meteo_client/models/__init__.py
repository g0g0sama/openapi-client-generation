"""Contains all the data models used in inputs/outputs"""

from .get_v1_forecast_cell_selection import GetV1ForecastCellSelection
from .get_v1_forecast_current_item import GetV1ForecastCurrentItem
from .get_v1_forecast_daily_item import GetV1ForecastDailyItem
from .get_v1_forecast_hourly_item import GetV1ForecastHourlyItem
from .get_v1_forecast_minutely_15_item import GetV1ForecastMinutely15Item
from .get_v1_forecast_models_item import GetV1ForecastModelsItem
from .get_v1_forecast_precipitation_unit import GetV1ForecastPrecipitationUnit
from .get_v1_forecast_response_200 import GetV1ForecastResponse200
from .get_v1_forecast_response_200_current import GetV1ForecastResponse200Current
from .get_v1_forecast_response_200_current_units import GetV1ForecastResponse200CurrentUnits
from .get_v1_forecast_response_200_daily import GetV1ForecastResponse200Daily
from .get_v1_forecast_response_200_daily_units import GetV1ForecastResponse200DailyUnits
from .get_v1_forecast_response_200_hourly import GetV1ForecastResponse200Hourly
from .get_v1_forecast_response_200_hourly_units import GetV1ForecastResponse200HourlyUnits
from .get_v1_forecast_response_200_minutely_15 import GetV1ForecastResponse200Minutely15
from .get_v1_forecast_response_200_minutely_15_units import GetV1ForecastResponse200Minutely15Units
from .get_v1_forecast_response_400 import GetV1ForecastResponse400
from .get_v1_forecast_temperature_unit import GetV1ForecastTemperatureUnit
from .get_v1_forecast_timeformat import GetV1ForecastTimeformat
from .get_v1_forecast_wind_speed_unit import GetV1ForecastWindSpeedUnit

__all__ = (
    "GetV1ForecastCellSelection",
    "GetV1ForecastCurrentItem",
    "GetV1ForecastDailyItem",
    "GetV1ForecastHourlyItem",
    "GetV1ForecastMinutely15Item",
    "GetV1ForecastModelsItem",
    "GetV1ForecastPrecipitationUnit",
    "GetV1ForecastResponse200",
    "GetV1ForecastResponse200Current",
    "GetV1ForecastResponse200CurrentUnits",
    "GetV1ForecastResponse200Daily",
    "GetV1ForecastResponse200DailyUnits",
    "GetV1ForecastResponse200Hourly",
    "GetV1ForecastResponse200HourlyUnits",
    "GetV1ForecastResponse200Minutely15",
    "GetV1ForecastResponse200Minutely15Units",
    "GetV1ForecastResponse400",
    "GetV1ForecastTemperatureUnit",
    "GetV1ForecastTimeformat",
    "GetV1ForecastWindSpeedUnit",
)
