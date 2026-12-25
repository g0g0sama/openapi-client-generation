from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200Hourly")


@_attrs_define
class GetV1ForecastResponse200Hourly:
    """
    Attributes:
        time (list[int | str] | Unset):
        temperature_2m (list[float] | Unset):
        temperature_2m_min (list[float] | Unset):
        temperature_2m_max (list[float] | Unset):
        relative_humidity_2m (list[float] | Unset):
        dew_point_2m (list[float] | Unset):
        apparent_temperature (list[float] | Unset):
        precipitation_probability (list[float] | Unset):
        precipitation (list[float] | Unset):
        rain (list[float] | Unset):
        showers (list[float] | Unset):
        snowfall (list[float] | Unset):
        snow_depth (list[float] | Unset):
        snowfall_water_equivalent (list[float] | Unset):
        snow_depth_water_equivalent (list[float] | Unset):
        weather_code (list[int] | Unset):
        pressure_msl (list[float] | Unset):
        surface_pressure (list[float] | Unset):
        cloud_cover (list[float] | Unset):
        cloud_cover_low (list[float] | Unset):
        cloud_cover_mid (list[float] | Unset):
        cloud_cover_high (list[float] | Unset):
        visibility (list[float] | Unset):
        evapotranspiration (list[float] | Unset):
        et0_fao_evapotranspiration (list[float] | Unset):
        vapour_pressure_deficit (list[float] | Unset):
        runoff (list[float] | Unset):
        precipitation_type (list[int] | Unset):
        rain_probability (list[float] | Unset):
        snowfall_probability (list[float] | Unset):
        freezing_rain_probability (list[float] | Unset):
        ice_pellets_probability (list[float] | Unset):
        thunderstorm_probability (list[float] | Unset):
        wind_speed_10m (list[float] | Unset):
        wind_speed_20m (list[float] | Unset):
        wind_speed_30m (list[float] | Unset):
        wind_speed_40m (list[float] | Unset):
        wind_speed_50m (list[float] | Unset):
        wind_speed_70m (list[float] | Unset):
        wind_speed_80m (list[float] | Unset):
        wind_speed_100m (list[float] | Unset):
        wind_speed_120m (list[float] | Unset):
        wind_speed_140m (list[float] | Unset):
        wind_speed_150m (list[float] | Unset):
        wind_speed_160m (list[float] | Unset):
        wind_speed_180m (list[float] | Unset):
        wind_speed_200m (list[float] | Unset):
        wind_direction_10m (list[float] | Unset):
        wind_direction_20m (list[float] | Unset):
        wind_direction_30m (list[float] | Unset):
        wind_direction_40m (list[float] | Unset):
        wind_direction_50m (list[float] | Unset):
        wind_direction_70m (list[float] | Unset):
        wind_direction_80m (list[float] | Unset):
        wind_direction_100m (list[float] | Unset):
        wind_direction_120m (list[float] | Unset):
        wind_direction_140m (list[float] | Unset):
        wind_direction_150m (list[float] | Unset):
        wind_direction_160m (list[float] | Unset):
        wind_direction_180m (list[float] | Unset):
        wind_direction_200m (list[float] | Unset):
        wind_gusts_10m (list[float] | Unset):
        temperature_20m (list[float] | Unset):
        temperature_40m (list[float] | Unset):
        temperature_50m (list[float] | Unset):
        temperature_80m (list[float] | Unset):
        temperature_100m (list[float] | Unset):
        temperature_120m (list[float] | Unset):
        temperature_150m (list[float] | Unset):
        temperature_180m (list[float] | Unset):
        temperature_200m (list[float] | Unset):
        soil_temperature_0cm (list[float] | Unset):
        soil_temperature_6cm (list[float] | Unset):
        soil_temperature_18cm (list[float] | Unset):
        soil_temperature_54cm (list[float] | Unset):
        soil_temperature_162cm (list[float] | Unset):
        soil_temperature_486cm (list[float] | Unset):
        soil_temperature_1458cm (list[float] | Unset):
        soil_temperature_0_to_7cm (list[float] | Unset):
        soil_temperature_7_to_28cm (list[float] | Unset):
        soil_temperature_28_to_100cm (list[float] | Unset):
        soil_temperature_100_to_255cm (list[float] | Unset):
        soil_temperature_0_to_10cm (list[float] | Unset):
        soil_temperature_10_to_40cm (list[float] | Unset):
        soil_temperature_40_to_100cm (list[float] | Unset):
        soil_temperature_100_to_200cm (list[float] | Unset):
        soil_temperature_10_to_35cm (list[float] | Unset):
        soil_temperature_35_to_100cm (list[float] | Unset):
        soil_temperature_100_to_300cm (list[float] | Unset):
        soil_moisture_0_to_1cm (list[float] | Unset):
        soil_moisture_1_to_3cm (list[float] | Unset):
        soil_moisture_3_to_9cm (list[float] | Unset):
        soil_moisture_9_to_27cm (list[float] | Unset):
        soil_moisture_27_to_81cm (list[float] | Unset):
        soil_moisture_81_to_243cm (list[float] | Unset):
        soil_moisture_243_to_729cm (list[float] | Unset):
        soil_moisture_729_to_2187cm (list[float] | Unset):
        soil_moisture_0_to_7cm (list[float] | Unset):
        soil_moisture_7_to_28cm (list[float] | Unset):
        soil_moisture_28_to_100cm (list[float] | Unset):
        soil_moisture_100_to_255cm (list[float] | Unset):
        soil_moisture_0_to_10cm (list[float] | Unset):
        soil_moisture_10_to_40cm (list[float] | Unset):
        soil_moisture_40_to_100cm (list[float] | Unset):
        soil_moisture_100_to_200cm (list[float] | Unset):
        soil_moisture_10_to_35cm (list[float] | Unset):
        soil_moisture_35_to_100cm (list[float] | Unset):
        soil_moisture_100_to_300cm (list[float] | Unset):
        uv_index (list[float] | Unset):
        uv_index_clear_sky (list[float] | Unset):
        is_day (list[int] | Unset):
        sunshine_duration (list[float] | Unset):
        wet_bulb_temperature_2m (list[float] | Unset):
        total_column_integrated_water_vapour (list[float] | Unset):
        cape (list[float] | Unset):
        lifted_index (list[float] | Unset):
        convective_inhibition (list[float] | Unset):
        freezing_level_height (list[float] | Unset):
        boundary_layer_height (list[float] | Unset):
        surface_temperature (list[float] | Unset):
        mass_density_8m (list[float] | Unset):
        snowfall_height (list[float] | Unset):
        convective_cloud_base (list[float] | Unset):
        convective_cloud_top (list[float] | Unset):
        updraft (list[float] | Unset):
        lightning_potential (list[float] | Unset):
        lightning_density (list[float] | Unset):
        snow_height (list[float] | Unset):
        roughness_length (list[float] | Unset):
        albedo (list[float] | Unset):
        k_index (list[float] | Unset):
        sea_level_height_msl (list[float] | Unset):
        sea_ice_thickness (list[float] | Unset):
        sea_surface_temperature (list[float] | Unset):
        ocean_current_velocity (list[float] | Unset):
        ocean_current_direction (list[float] | Unset):
        shortwave_radiation (list[float] | Unset):
        direct_radiation (list[float] | Unset):
        diffuse_radiation (list[float] | Unset):
        direct_normal_irradiance (list[float] | Unset):
        global_tilted_irradiance (list[float] | Unset):
        terrestrial_radiation (list[float] | Unset):
        shortwave_radiation_instant (list[float] | Unset):
        direct_radiation_instant (list[float] | Unset):
        diffuse_radiation_instant (list[float] | Unset):
        direct_normal_irradiance_instant (list[float] | Unset):
        global_tilted_irradiance_instant (list[float] | Unset):
        terrestrial_radiation_instant (list[float] | Unset):
        temperature_1000_h_pa (list[float] | Unset):
        temperature_950_h_pa (list[float] | Unset):
        temperature_925_h_pa (list[float] | Unset):
        temperature_900_h_pa (list[float] | Unset):
        temperature_850_h_pa (list[float] | Unset):
        temperature_800_h_pa (list[float] | Unset):
        temperature_750_h_pa (list[float] | Unset):
        temperature_700_h_pa (list[float] | Unset):
        temperature_650_h_pa (list[float] | Unset):
        temperature_600_h_pa (list[float] | Unset):
        temperature_550_h_pa (list[float] | Unset):
        temperature_500_h_pa (list[float] | Unset):
        temperature_450_h_pa (list[float] | Unset):
        temperature_400_h_pa (list[float] | Unset):
        temperature_350_h_pa (list[float] | Unset):
        temperature_300_h_pa (list[float] | Unset):
        temperature_275_h_pa (list[float] | Unset):
        temperature_250_h_pa (list[float] | Unset):
        temperature_225_h_pa (list[float] | Unset):
        temperature_200_h_pa (list[float] | Unset):
        temperature_175_h_pa (list[float] | Unset):
        temperature_150_h_pa (list[float] | Unset):
        temperature_125_h_pa (list[float] | Unset):
        temperature_100_h_pa (list[float] | Unset):
        temperature_50_h_pa (list[float] | Unset):
        temperature_10_h_pa (list[float] | Unset):
        dew_point_1000_h_pa (list[float] | Unset):
        dew_point_950_h_pa (list[float] | Unset):
        dew_point_925_h_pa (list[float] | Unset):
        dew_point_900_h_pa (list[float] | Unset):
        dew_point_850_h_pa (list[float] | Unset):
        dew_point_800_h_pa (list[float] | Unset):
        dew_point_750_h_pa (list[float] | Unset):
        dew_point_700_h_pa (list[float] | Unset):
        dew_point_650_h_pa (list[float] | Unset):
        dew_point_600_h_pa (list[float] | Unset):
        dew_point_550_h_pa (list[float] | Unset):
        dew_point_500_h_pa (list[float] | Unset):
        dew_point_450_h_pa (list[float] | Unset):
        dew_point_400_h_pa (list[float] | Unset):
        dew_point_350_h_pa (list[float] | Unset):
        dew_point_300_h_pa (list[float] | Unset):
        dew_point_275_h_pa (list[float] | Unset):
        dew_point_250_h_pa (list[float] | Unset):
        dew_point_225_h_pa (list[float] | Unset):
        dew_point_200_h_pa (list[float] | Unset):
        dew_point_175_h_pa (list[float] | Unset):
        dew_point_150_h_pa (list[float] | Unset):
        dew_point_125_h_pa (list[float] | Unset):
        dew_point_100_h_pa (list[float] | Unset):
        dew_point_50_h_pa (list[float] | Unset):
        dew_point_10_h_pa (list[float] | Unset):
        relative_humidity_1000_h_pa (list[float] | Unset):
        relative_humidity_950_h_pa (list[float] | Unset):
        relative_humidity_925_h_pa (list[float] | Unset):
        relative_humidity_900_h_pa (list[float] | Unset):
        relative_humidity_850_h_pa (list[float] | Unset):
        relative_humidity_800_h_pa (list[float] | Unset):
        relative_humidity_750_h_pa (list[float] | Unset):
        relative_humidity_700_h_pa (list[float] | Unset):
        relative_humidity_650_h_pa (list[float] | Unset):
        relative_humidity_600_h_pa (list[float] | Unset):
        relative_humidity_550_h_pa (list[float] | Unset):
        relative_humidity_500_h_pa (list[float] | Unset):
        relative_humidity_450_h_pa (list[float] | Unset):
        relative_humidity_400_h_pa (list[float] | Unset):
        relative_humidity_350_h_pa (list[float] | Unset):
        relative_humidity_300_h_pa (list[float] | Unset):
        relative_humidity_275_h_pa (list[float] | Unset):
        relative_humidity_250_h_pa (list[float] | Unset):
        relative_humidity_225_h_pa (list[float] | Unset):
        relative_humidity_200_h_pa (list[float] | Unset):
        relative_humidity_175_h_pa (list[float] | Unset):
        relative_humidity_150_h_pa (list[float] | Unset):
        relative_humidity_125_h_pa (list[float] | Unset):
        relative_humidity_100_h_pa (list[float] | Unset):
        relative_humidity_50_h_pa (list[float] | Unset):
        relative_humidity_10_h_pa (list[float] | Unset):
        cloud_cover_1000_h_pa (list[float] | Unset):
        cloud_cover_950_h_pa (list[float] | Unset):
        cloud_cover_925_h_pa (list[float] | Unset):
        cloud_cover_900_h_pa (list[float] | Unset):
        cloud_cover_850_h_pa (list[float] | Unset):
        cloud_cover_800_h_pa (list[float] | Unset):
        cloud_cover_750_h_pa (list[float] | Unset):
        cloud_cover_700_h_pa (list[float] | Unset):
        cloud_cover_650_h_pa (list[float] | Unset):
        cloud_cover_600_h_pa (list[float] | Unset):
        cloud_cover_550_h_pa (list[float] | Unset):
        cloud_cover_500_h_pa (list[float] | Unset):
        cloud_cover_450_h_pa (list[float] | Unset):
        cloud_cover_400_h_pa (list[float] | Unset):
        cloud_cover_350_h_pa (list[float] | Unset):
        cloud_cover_300_h_pa (list[float] | Unset):
        cloud_cover_275_h_pa (list[float] | Unset):
        cloud_cover_250_h_pa (list[float] | Unset):
        cloud_cover_225_h_pa (list[float] | Unset):
        cloud_cover_200_h_pa (list[float] | Unset):
        cloud_cover_175_h_pa (list[float] | Unset):
        cloud_cover_150_h_pa (list[float] | Unset):
        cloud_cover_125_h_pa (list[float] | Unset):
        cloud_cover_100_h_pa (list[float] | Unset):
        cloud_cover_50_h_pa (list[float] | Unset):
        cloud_cover_10_h_pa (list[float] | Unset):
        wind_speed_1000_h_pa (list[float] | Unset):
        wind_speed_950_h_pa (list[float] | Unset):
        wind_speed_925_h_pa (list[float] | Unset):
        wind_speed_900_h_pa (list[float] | Unset):
        wind_speed_850_h_pa (list[float] | Unset):
        wind_speed_800_h_pa (list[float] | Unset):
        wind_speed_750_h_pa (list[float] | Unset):
        wind_speed_700_h_pa (list[float] | Unset):
        wind_speed_650_h_pa (list[float] | Unset):
        wind_speed_600_h_pa (list[float] | Unset):
        wind_speed_550_h_pa (list[float] | Unset):
        wind_speed_500_h_pa (list[float] | Unset):
        wind_speed_450_h_pa (list[float] | Unset):
        wind_speed_400_h_pa (list[float] | Unset):
        wind_speed_350_h_pa (list[float] | Unset):
        wind_speed_300_h_pa (list[float] | Unset):
        wind_speed_275_h_pa (list[float] | Unset):
        wind_speed_250_h_pa (list[float] | Unset):
        wind_speed_225_h_pa (list[float] | Unset):
        wind_speed_200_h_pa (list[float] | Unset):
        wind_speed_175_h_pa (list[float] | Unset):
        wind_speed_150_h_pa (list[float] | Unset):
        wind_speed_125_h_pa (list[float] | Unset):
        wind_speed_100_h_pa (list[float] | Unset):
        wind_speed_50_h_pa (list[float] | Unset):
        wind_speed_10_h_pa (list[float] | Unset):
        wind_direction_1000_h_pa (list[float] | Unset):
        wind_direction_950_h_pa (list[float] | Unset):
        wind_direction_925_h_pa (list[float] | Unset):
        wind_direction_900_h_pa (list[float] | Unset):
        wind_direction_850_h_pa (list[float] | Unset):
        wind_direction_800_h_pa (list[float] | Unset):
        wind_direction_750_h_pa (list[float] | Unset):
        wind_direction_700_h_pa (list[float] | Unset):
        wind_direction_650_h_pa (list[float] | Unset):
        wind_direction_600_h_pa (list[float] | Unset):
        wind_direction_550_h_pa (list[float] | Unset):
        wind_direction_500_h_pa (list[float] | Unset):
        wind_direction_450_h_pa (list[float] | Unset):
        wind_direction_400_h_pa (list[float] | Unset):
        wind_direction_350_h_pa (list[float] | Unset):
        wind_direction_300_h_pa (list[float] | Unset):
        wind_direction_275_h_pa (list[float] | Unset):
        wind_direction_250_h_pa (list[float] | Unset):
        wind_direction_225_h_pa (list[float] | Unset):
        wind_direction_200_h_pa (list[float] | Unset):
        wind_direction_175_h_pa (list[float] | Unset):
        wind_direction_150_h_pa (list[float] | Unset):
        wind_direction_125_h_pa (list[float] | Unset):
        wind_direction_100_h_pa (list[float] | Unset):
        wind_direction_50_h_pa (list[float] | Unset):
        wind_direction_10_h_pa (list[float] | Unset):
        vertical_velocity_1000_h_pa (list[float] | Unset):
        vertical_velocity_950_h_pa (list[float] | Unset):
        vertical_velocity_925_h_pa (list[float] | Unset):
        vertical_velocity_900_h_pa (list[float] | Unset):
        vertical_velocity_850_h_pa (list[float] | Unset):
        vertical_velocity_800_h_pa (list[float] | Unset):
        vertical_velocity_750_h_pa (list[float] | Unset):
        vertical_velocity_700_h_pa (list[float] | Unset):
        vertical_velocity_650_h_pa (list[float] | Unset):
        vertical_velocity_600_h_pa (list[float] | Unset):
        vertical_velocity_550_h_pa (list[float] | Unset):
        vertical_velocity_500_h_pa (list[float] | Unset):
        vertical_velocity_450_h_pa (list[float] | Unset):
        vertical_velocity_400_h_pa (list[float] | Unset):
        vertical_velocity_350_h_pa (list[float] | Unset):
        vertical_velocity_300_h_pa (list[float] | Unset):
        vertical_velocity_275_h_pa (list[float] | Unset):
        vertical_velocity_250_h_pa (list[float] | Unset):
        vertical_velocity_225_h_pa (list[float] | Unset):
        vertical_velocity_200_h_pa (list[float] | Unset):
        vertical_velocity_175_h_pa (list[float] | Unset):
        vertical_velocity_150_h_pa (list[float] | Unset):
        vertical_velocity_125_h_pa (list[float] | Unset):
        vertical_velocity_100_h_pa (list[float] | Unset):
        vertical_velocity_50_h_pa (list[float] | Unset):
        vertical_velocity_10_h_pa (list[float] | Unset):
        geopotential_height_1000_h_pa (list[float] | Unset):
        geopotential_height_950_h_pa (list[float] | Unset):
        geopotential_height_925_h_pa (list[float] | Unset):
        geopotential_height_900_h_pa (list[float] | Unset):
        geopotential_height_850_h_pa (list[float] | Unset):
        geopotential_height_800_h_pa (list[float] | Unset):
        geopotential_height_750_h_pa (list[float] | Unset):
        geopotential_height_700_h_pa (list[float] | Unset):
        geopotential_height_650_h_pa (list[float] | Unset):
        geopotential_height_600_h_pa (list[float] | Unset):
        geopotential_height_550_h_pa (list[float] | Unset):
        geopotential_height_500_h_pa (list[float] | Unset):
        geopotential_height_450_h_pa (list[float] | Unset):
        geopotential_height_400_h_pa (list[float] | Unset):
        geopotential_height_350_h_pa (list[float] | Unset):
        geopotential_height_300_h_pa (list[float] | Unset):
        geopotential_height_275_h_pa (list[float] | Unset):
        geopotential_height_250_h_pa (list[float] | Unset):
        geopotential_height_225_h_pa (list[float] | Unset):
        geopotential_height_200_h_pa (list[float] | Unset):
        geopotential_height_175_h_pa (list[float] | Unset):
        geopotential_height_150_h_pa (list[float] | Unset):
        geopotential_height_125_h_pa (list[float] | Unset):
        geopotential_height_100_h_pa (list[float] | Unset):
        geopotential_height_50_h_pa (list[float] | Unset):
        geopotential_height_10_h_pa (list[float] | Unset):
    """

    time: list[int | str] | Unset = UNSET
    temperature_2m: list[float] | Unset = UNSET
    temperature_2m_min: list[float] | Unset = UNSET
    temperature_2m_max: list[float] | Unset = UNSET
    relative_humidity_2m: list[float] | Unset = UNSET
    dew_point_2m: list[float] | Unset = UNSET
    apparent_temperature: list[float] | Unset = UNSET
    precipitation_probability: list[float] | Unset = UNSET
    precipitation: list[float] | Unset = UNSET
    rain: list[float] | Unset = UNSET
    showers: list[float] | Unset = UNSET
    snowfall: list[float] | Unset = UNSET
    snow_depth: list[float] | Unset = UNSET
    snowfall_water_equivalent: list[float] | Unset = UNSET
    snow_depth_water_equivalent: list[float] | Unset = UNSET
    weather_code: list[int] | Unset = UNSET
    pressure_msl: list[float] | Unset = UNSET
    surface_pressure: list[float] | Unset = UNSET
    cloud_cover: list[float] | Unset = UNSET
    cloud_cover_low: list[float] | Unset = UNSET
    cloud_cover_mid: list[float] | Unset = UNSET
    cloud_cover_high: list[float] | Unset = UNSET
    visibility: list[float] | Unset = UNSET
    evapotranspiration: list[float] | Unset = UNSET
    et0_fao_evapotranspiration: list[float] | Unset = UNSET
    vapour_pressure_deficit: list[float] | Unset = UNSET
    runoff: list[float] | Unset = UNSET
    precipitation_type: list[int] | Unset = UNSET
    rain_probability: list[float] | Unset = UNSET
    snowfall_probability: list[float] | Unset = UNSET
    freezing_rain_probability: list[float] | Unset = UNSET
    ice_pellets_probability: list[float] | Unset = UNSET
    thunderstorm_probability: list[float] | Unset = UNSET
    wind_speed_10m: list[float] | Unset = UNSET
    wind_speed_20m: list[float] | Unset = UNSET
    wind_speed_30m: list[float] | Unset = UNSET
    wind_speed_40m: list[float] | Unset = UNSET
    wind_speed_50m: list[float] | Unset = UNSET
    wind_speed_70m: list[float] | Unset = UNSET
    wind_speed_80m: list[float] | Unset = UNSET
    wind_speed_100m: list[float] | Unset = UNSET
    wind_speed_120m: list[float] | Unset = UNSET
    wind_speed_140m: list[float] | Unset = UNSET
    wind_speed_150m: list[float] | Unset = UNSET
    wind_speed_160m: list[float] | Unset = UNSET
    wind_speed_180m: list[float] | Unset = UNSET
    wind_speed_200m: list[float] | Unset = UNSET
    wind_direction_10m: list[float] | Unset = UNSET
    wind_direction_20m: list[float] | Unset = UNSET
    wind_direction_30m: list[float] | Unset = UNSET
    wind_direction_40m: list[float] | Unset = UNSET
    wind_direction_50m: list[float] | Unset = UNSET
    wind_direction_70m: list[float] | Unset = UNSET
    wind_direction_80m: list[float] | Unset = UNSET
    wind_direction_100m: list[float] | Unset = UNSET
    wind_direction_120m: list[float] | Unset = UNSET
    wind_direction_140m: list[float] | Unset = UNSET
    wind_direction_150m: list[float] | Unset = UNSET
    wind_direction_160m: list[float] | Unset = UNSET
    wind_direction_180m: list[float] | Unset = UNSET
    wind_direction_200m: list[float] | Unset = UNSET
    wind_gusts_10m: list[float] | Unset = UNSET
    temperature_20m: list[float] | Unset = UNSET
    temperature_40m: list[float] | Unset = UNSET
    temperature_50m: list[float] | Unset = UNSET
    temperature_80m: list[float] | Unset = UNSET
    temperature_100m: list[float] | Unset = UNSET
    temperature_120m: list[float] | Unset = UNSET
    temperature_150m: list[float] | Unset = UNSET
    temperature_180m: list[float] | Unset = UNSET
    temperature_200m: list[float] | Unset = UNSET
    soil_temperature_0cm: list[float] | Unset = UNSET
    soil_temperature_6cm: list[float] | Unset = UNSET
    soil_temperature_18cm: list[float] | Unset = UNSET
    soil_temperature_54cm: list[float] | Unset = UNSET
    soil_temperature_162cm: list[float] | Unset = UNSET
    soil_temperature_486cm: list[float] | Unset = UNSET
    soil_temperature_1458cm: list[float] | Unset = UNSET
    soil_temperature_0_to_7cm: list[float] | Unset = UNSET
    soil_temperature_7_to_28cm: list[float] | Unset = UNSET
    soil_temperature_28_to_100cm: list[float] | Unset = UNSET
    soil_temperature_100_to_255cm: list[float] | Unset = UNSET
    soil_temperature_0_to_10cm: list[float] | Unset = UNSET
    soil_temperature_10_to_40cm: list[float] | Unset = UNSET
    soil_temperature_40_to_100cm: list[float] | Unset = UNSET
    soil_temperature_100_to_200cm: list[float] | Unset = UNSET
    soil_temperature_10_to_35cm: list[float] | Unset = UNSET
    soil_temperature_35_to_100cm: list[float] | Unset = UNSET
    soil_temperature_100_to_300cm: list[float] | Unset = UNSET
    soil_moisture_0_to_1cm: list[float] | Unset = UNSET
    soil_moisture_1_to_3cm: list[float] | Unset = UNSET
    soil_moisture_3_to_9cm: list[float] | Unset = UNSET
    soil_moisture_9_to_27cm: list[float] | Unset = UNSET
    soil_moisture_27_to_81cm: list[float] | Unset = UNSET
    soil_moisture_81_to_243cm: list[float] | Unset = UNSET
    soil_moisture_243_to_729cm: list[float] | Unset = UNSET
    soil_moisture_729_to_2187cm: list[float] | Unset = UNSET
    soil_moisture_0_to_7cm: list[float] | Unset = UNSET
    soil_moisture_7_to_28cm: list[float] | Unset = UNSET
    soil_moisture_28_to_100cm: list[float] | Unset = UNSET
    soil_moisture_100_to_255cm: list[float] | Unset = UNSET
    soil_moisture_0_to_10cm: list[float] | Unset = UNSET
    soil_moisture_10_to_40cm: list[float] | Unset = UNSET
    soil_moisture_40_to_100cm: list[float] | Unset = UNSET
    soil_moisture_100_to_200cm: list[float] | Unset = UNSET
    soil_moisture_10_to_35cm: list[float] | Unset = UNSET
    soil_moisture_35_to_100cm: list[float] | Unset = UNSET
    soil_moisture_100_to_300cm: list[float] | Unset = UNSET
    uv_index: list[float] | Unset = UNSET
    uv_index_clear_sky: list[float] | Unset = UNSET
    is_day: list[int] | Unset = UNSET
    sunshine_duration: list[float] | Unset = UNSET
    wet_bulb_temperature_2m: list[float] | Unset = UNSET
    total_column_integrated_water_vapour: list[float] | Unset = UNSET
    cape: list[float] | Unset = UNSET
    lifted_index: list[float] | Unset = UNSET
    convective_inhibition: list[float] | Unset = UNSET
    freezing_level_height: list[float] | Unset = UNSET
    boundary_layer_height: list[float] | Unset = UNSET
    surface_temperature: list[float] | Unset = UNSET
    mass_density_8m: list[float] | Unset = UNSET
    snowfall_height: list[float] | Unset = UNSET
    convective_cloud_base: list[float] | Unset = UNSET
    convective_cloud_top: list[float] | Unset = UNSET
    updraft: list[float] | Unset = UNSET
    lightning_potential: list[float] | Unset = UNSET
    lightning_density: list[float] | Unset = UNSET
    snow_height: list[float] | Unset = UNSET
    roughness_length: list[float] | Unset = UNSET
    albedo: list[float] | Unset = UNSET
    k_index: list[float] | Unset = UNSET
    sea_level_height_msl: list[float] | Unset = UNSET
    sea_ice_thickness: list[float] | Unset = UNSET
    sea_surface_temperature: list[float] | Unset = UNSET
    ocean_current_velocity: list[float] | Unset = UNSET
    ocean_current_direction: list[float] | Unset = UNSET
    shortwave_radiation: list[float] | Unset = UNSET
    direct_radiation: list[float] | Unset = UNSET
    diffuse_radiation: list[float] | Unset = UNSET
    direct_normal_irradiance: list[float] | Unset = UNSET
    global_tilted_irradiance: list[float] | Unset = UNSET
    terrestrial_radiation: list[float] | Unset = UNSET
    shortwave_radiation_instant: list[float] | Unset = UNSET
    direct_radiation_instant: list[float] | Unset = UNSET
    diffuse_radiation_instant: list[float] | Unset = UNSET
    direct_normal_irradiance_instant: list[float] | Unset = UNSET
    global_tilted_irradiance_instant: list[float] | Unset = UNSET
    terrestrial_radiation_instant: list[float] | Unset = UNSET
    temperature_1000_h_pa: list[float] | Unset = UNSET
    temperature_950_h_pa: list[float] | Unset = UNSET
    temperature_925_h_pa: list[float] | Unset = UNSET
    temperature_900_h_pa: list[float] | Unset = UNSET
    temperature_850_h_pa: list[float] | Unset = UNSET
    temperature_800_h_pa: list[float] | Unset = UNSET
    temperature_750_h_pa: list[float] | Unset = UNSET
    temperature_700_h_pa: list[float] | Unset = UNSET
    temperature_650_h_pa: list[float] | Unset = UNSET
    temperature_600_h_pa: list[float] | Unset = UNSET
    temperature_550_h_pa: list[float] | Unset = UNSET
    temperature_500_h_pa: list[float] | Unset = UNSET
    temperature_450_h_pa: list[float] | Unset = UNSET
    temperature_400_h_pa: list[float] | Unset = UNSET
    temperature_350_h_pa: list[float] | Unset = UNSET
    temperature_300_h_pa: list[float] | Unset = UNSET
    temperature_275_h_pa: list[float] | Unset = UNSET
    temperature_250_h_pa: list[float] | Unset = UNSET
    temperature_225_h_pa: list[float] | Unset = UNSET
    temperature_200_h_pa: list[float] | Unset = UNSET
    temperature_175_h_pa: list[float] | Unset = UNSET
    temperature_150_h_pa: list[float] | Unset = UNSET
    temperature_125_h_pa: list[float] | Unset = UNSET
    temperature_100_h_pa: list[float] | Unset = UNSET
    temperature_50_h_pa: list[float] | Unset = UNSET
    temperature_10_h_pa: list[float] | Unset = UNSET
    dew_point_1000_h_pa: list[float] | Unset = UNSET
    dew_point_950_h_pa: list[float] | Unset = UNSET
    dew_point_925_h_pa: list[float] | Unset = UNSET
    dew_point_900_h_pa: list[float] | Unset = UNSET
    dew_point_850_h_pa: list[float] | Unset = UNSET
    dew_point_800_h_pa: list[float] | Unset = UNSET
    dew_point_750_h_pa: list[float] | Unset = UNSET
    dew_point_700_h_pa: list[float] | Unset = UNSET
    dew_point_650_h_pa: list[float] | Unset = UNSET
    dew_point_600_h_pa: list[float] | Unset = UNSET
    dew_point_550_h_pa: list[float] | Unset = UNSET
    dew_point_500_h_pa: list[float] | Unset = UNSET
    dew_point_450_h_pa: list[float] | Unset = UNSET
    dew_point_400_h_pa: list[float] | Unset = UNSET
    dew_point_350_h_pa: list[float] | Unset = UNSET
    dew_point_300_h_pa: list[float] | Unset = UNSET
    dew_point_275_h_pa: list[float] | Unset = UNSET
    dew_point_250_h_pa: list[float] | Unset = UNSET
    dew_point_225_h_pa: list[float] | Unset = UNSET
    dew_point_200_h_pa: list[float] | Unset = UNSET
    dew_point_175_h_pa: list[float] | Unset = UNSET
    dew_point_150_h_pa: list[float] | Unset = UNSET
    dew_point_125_h_pa: list[float] | Unset = UNSET
    dew_point_100_h_pa: list[float] | Unset = UNSET
    dew_point_50_h_pa: list[float] | Unset = UNSET
    dew_point_10_h_pa: list[float] | Unset = UNSET
    relative_humidity_1000_h_pa: list[float] | Unset = UNSET
    relative_humidity_950_h_pa: list[float] | Unset = UNSET
    relative_humidity_925_h_pa: list[float] | Unset = UNSET
    relative_humidity_900_h_pa: list[float] | Unset = UNSET
    relative_humidity_850_h_pa: list[float] | Unset = UNSET
    relative_humidity_800_h_pa: list[float] | Unset = UNSET
    relative_humidity_750_h_pa: list[float] | Unset = UNSET
    relative_humidity_700_h_pa: list[float] | Unset = UNSET
    relative_humidity_650_h_pa: list[float] | Unset = UNSET
    relative_humidity_600_h_pa: list[float] | Unset = UNSET
    relative_humidity_550_h_pa: list[float] | Unset = UNSET
    relative_humidity_500_h_pa: list[float] | Unset = UNSET
    relative_humidity_450_h_pa: list[float] | Unset = UNSET
    relative_humidity_400_h_pa: list[float] | Unset = UNSET
    relative_humidity_350_h_pa: list[float] | Unset = UNSET
    relative_humidity_300_h_pa: list[float] | Unset = UNSET
    relative_humidity_275_h_pa: list[float] | Unset = UNSET
    relative_humidity_250_h_pa: list[float] | Unset = UNSET
    relative_humidity_225_h_pa: list[float] | Unset = UNSET
    relative_humidity_200_h_pa: list[float] | Unset = UNSET
    relative_humidity_175_h_pa: list[float] | Unset = UNSET
    relative_humidity_150_h_pa: list[float] | Unset = UNSET
    relative_humidity_125_h_pa: list[float] | Unset = UNSET
    relative_humidity_100_h_pa: list[float] | Unset = UNSET
    relative_humidity_50_h_pa: list[float] | Unset = UNSET
    relative_humidity_10_h_pa: list[float] | Unset = UNSET
    cloud_cover_1000_h_pa: list[float] | Unset = UNSET
    cloud_cover_950_h_pa: list[float] | Unset = UNSET
    cloud_cover_925_h_pa: list[float] | Unset = UNSET
    cloud_cover_900_h_pa: list[float] | Unset = UNSET
    cloud_cover_850_h_pa: list[float] | Unset = UNSET
    cloud_cover_800_h_pa: list[float] | Unset = UNSET
    cloud_cover_750_h_pa: list[float] | Unset = UNSET
    cloud_cover_700_h_pa: list[float] | Unset = UNSET
    cloud_cover_650_h_pa: list[float] | Unset = UNSET
    cloud_cover_600_h_pa: list[float] | Unset = UNSET
    cloud_cover_550_h_pa: list[float] | Unset = UNSET
    cloud_cover_500_h_pa: list[float] | Unset = UNSET
    cloud_cover_450_h_pa: list[float] | Unset = UNSET
    cloud_cover_400_h_pa: list[float] | Unset = UNSET
    cloud_cover_350_h_pa: list[float] | Unset = UNSET
    cloud_cover_300_h_pa: list[float] | Unset = UNSET
    cloud_cover_275_h_pa: list[float] | Unset = UNSET
    cloud_cover_250_h_pa: list[float] | Unset = UNSET
    cloud_cover_225_h_pa: list[float] | Unset = UNSET
    cloud_cover_200_h_pa: list[float] | Unset = UNSET
    cloud_cover_175_h_pa: list[float] | Unset = UNSET
    cloud_cover_150_h_pa: list[float] | Unset = UNSET
    cloud_cover_125_h_pa: list[float] | Unset = UNSET
    cloud_cover_100_h_pa: list[float] | Unset = UNSET
    cloud_cover_50_h_pa: list[float] | Unset = UNSET
    cloud_cover_10_h_pa: list[float] | Unset = UNSET
    wind_speed_1000_h_pa: list[float] | Unset = UNSET
    wind_speed_950_h_pa: list[float] | Unset = UNSET
    wind_speed_925_h_pa: list[float] | Unset = UNSET
    wind_speed_900_h_pa: list[float] | Unset = UNSET
    wind_speed_850_h_pa: list[float] | Unset = UNSET
    wind_speed_800_h_pa: list[float] | Unset = UNSET
    wind_speed_750_h_pa: list[float] | Unset = UNSET
    wind_speed_700_h_pa: list[float] | Unset = UNSET
    wind_speed_650_h_pa: list[float] | Unset = UNSET
    wind_speed_600_h_pa: list[float] | Unset = UNSET
    wind_speed_550_h_pa: list[float] | Unset = UNSET
    wind_speed_500_h_pa: list[float] | Unset = UNSET
    wind_speed_450_h_pa: list[float] | Unset = UNSET
    wind_speed_400_h_pa: list[float] | Unset = UNSET
    wind_speed_350_h_pa: list[float] | Unset = UNSET
    wind_speed_300_h_pa: list[float] | Unset = UNSET
    wind_speed_275_h_pa: list[float] | Unset = UNSET
    wind_speed_250_h_pa: list[float] | Unset = UNSET
    wind_speed_225_h_pa: list[float] | Unset = UNSET
    wind_speed_200_h_pa: list[float] | Unset = UNSET
    wind_speed_175_h_pa: list[float] | Unset = UNSET
    wind_speed_150_h_pa: list[float] | Unset = UNSET
    wind_speed_125_h_pa: list[float] | Unset = UNSET
    wind_speed_100_h_pa: list[float] | Unset = UNSET
    wind_speed_50_h_pa: list[float] | Unset = UNSET
    wind_speed_10_h_pa: list[float] | Unset = UNSET
    wind_direction_1000_h_pa: list[float] | Unset = UNSET
    wind_direction_950_h_pa: list[float] | Unset = UNSET
    wind_direction_925_h_pa: list[float] | Unset = UNSET
    wind_direction_900_h_pa: list[float] | Unset = UNSET
    wind_direction_850_h_pa: list[float] | Unset = UNSET
    wind_direction_800_h_pa: list[float] | Unset = UNSET
    wind_direction_750_h_pa: list[float] | Unset = UNSET
    wind_direction_700_h_pa: list[float] | Unset = UNSET
    wind_direction_650_h_pa: list[float] | Unset = UNSET
    wind_direction_600_h_pa: list[float] | Unset = UNSET
    wind_direction_550_h_pa: list[float] | Unset = UNSET
    wind_direction_500_h_pa: list[float] | Unset = UNSET
    wind_direction_450_h_pa: list[float] | Unset = UNSET
    wind_direction_400_h_pa: list[float] | Unset = UNSET
    wind_direction_350_h_pa: list[float] | Unset = UNSET
    wind_direction_300_h_pa: list[float] | Unset = UNSET
    wind_direction_275_h_pa: list[float] | Unset = UNSET
    wind_direction_250_h_pa: list[float] | Unset = UNSET
    wind_direction_225_h_pa: list[float] | Unset = UNSET
    wind_direction_200_h_pa: list[float] | Unset = UNSET
    wind_direction_175_h_pa: list[float] | Unset = UNSET
    wind_direction_150_h_pa: list[float] | Unset = UNSET
    wind_direction_125_h_pa: list[float] | Unset = UNSET
    wind_direction_100_h_pa: list[float] | Unset = UNSET
    wind_direction_50_h_pa: list[float] | Unset = UNSET
    wind_direction_10_h_pa: list[float] | Unset = UNSET
    vertical_velocity_1000_h_pa: list[float] | Unset = UNSET
    vertical_velocity_950_h_pa: list[float] | Unset = UNSET
    vertical_velocity_925_h_pa: list[float] | Unset = UNSET
    vertical_velocity_900_h_pa: list[float] | Unset = UNSET
    vertical_velocity_850_h_pa: list[float] | Unset = UNSET
    vertical_velocity_800_h_pa: list[float] | Unset = UNSET
    vertical_velocity_750_h_pa: list[float] | Unset = UNSET
    vertical_velocity_700_h_pa: list[float] | Unset = UNSET
    vertical_velocity_650_h_pa: list[float] | Unset = UNSET
    vertical_velocity_600_h_pa: list[float] | Unset = UNSET
    vertical_velocity_550_h_pa: list[float] | Unset = UNSET
    vertical_velocity_500_h_pa: list[float] | Unset = UNSET
    vertical_velocity_450_h_pa: list[float] | Unset = UNSET
    vertical_velocity_400_h_pa: list[float] | Unset = UNSET
    vertical_velocity_350_h_pa: list[float] | Unset = UNSET
    vertical_velocity_300_h_pa: list[float] | Unset = UNSET
    vertical_velocity_275_h_pa: list[float] | Unset = UNSET
    vertical_velocity_250_h_pa: list[float] | Unset = UNSET
    vertical_velocity_225_h_pa: list[float] | Unset = UNSET
    vertical_velocity_200_h_pa: list[float] | Unset = UNSET
    vertical_velocity_175_h_pa: list[float] | Unset = UNSET
    vertical_velocity_150_h_pa: list[float] | Unset = UNSET
    vertical_velocity_125_h_pa: list[float] | Unset = UNSET
    vertical_velocity_100_h_pa: list[float] | Unset = UNSET
    vertical_velocity_50_h_pa: list[float] | Unset = UNSET
    vertical_velocity_10_h_pa: list[float] | Unset = UNSET
    geopotential_height_1000_h_pa: list[float] | Unset = UNSET
    geopotential_height_950_h_pa: list[float] | Unset = UNSET
    geopotential_height_925_h_pa: list[float] | Unset = UNSET
    geopotential_height_900_h_pa: list[float] | Unset = UNSET
    geopotential_height_850_h_pa: list[float] | Unset = UNSET
    geopotential_height_800_h_pa: list[float] | Unset = UNSET
    geopotential_height_750_h_pa: list[float] | Unset = UNSET
    geopotential_height_700_h_pa: list[float] | Unset = UNSET
    geopotential_height_650_h_pa: list[float] | Unset = UNSET
    geopotential_height_600_h_pa: list[float] | Unset = UNSET
    geopotential_height_550_h_pa: list[float] | Unset = UNSET
    geopotential_height_500_h_pa: list[float] | Unset = UNSET
    geopotential_height_450_h_pa: list[float] | Unset = UNSET
    geopotential_height_400_h_pa: list[float] | Unset = UNSET
    geopotential_height_350_h_pa: list[float] | Unset = UNSET
    geopotential_height_300_h_pa: list[float] | Unset = UNSET
    geopotential_height_275_h_pa: list[float] | Unset = UNSET
    geopotential_height_250_h_pa: list[float] | Unset = UNSET
    geopotential_height_225_h_pa: list[float] | Unset = UNSET
    geopotential_height_200_h_pa: list[float] | Unset = UNSET
    geopotential_height_175_h_pa: list[float] | Unset = UNSET
    geopotential_height_150_h_pa: list[float] | Unset = UNSET
    geopotential_height_125_h_pa: list[float] | Unset = UNSET
    geopotential_height_100_h_pa: list[float] | Unset = UNSET
    geopotential_height_50_h_pa: list[float] | Unset = UNSET
    geopotential_height_10_h_pa: list[float] | Unset = UNSET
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

        temperature_2m_min: list[float] | Unset = UNSET
        if not isinstance(self.temperature_2m_min, Unset):
            temperature_2m_min = self.temperature_2m_min

        temperature_2m_max: list[float] | Unset = UNSET
        if not isinstance(self.temperature_2m_max, Unset):
            temperature_2m_max = self.temperature_2m_max

        relative_humidity_2m: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_2m, Unset):
            relative_humidity_2m = self.relative_humidity_2m

        dew_point_2m: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_2m, Unset):
            dew_point_2m = self.dew_point_2m

        apparent_temperature: list[float] | Unset = UNSET
        if not isinstance(self.apparent_temperature, Unset):
            apparent_temperature = self.apparent_temperature

        precipitation_probability: list[float] | Unset = UNSET
        if not isinstance(self.precipitation_probability, Unset):
            precipitation_probability = self.precipitation_probability

        precipitation: list[float] | Unset = UNSET
        if not isinstance(self.precipitation, Unset):
            precipitation = self.precipitation

        rain: list[float] | Unset = UNSET
        if not isinstance(self.rain, Unset):
            rain = self.rain

        showers: list[float] | Unset = UNSET
        if not isinstance(self.showers, Unset):
            showers = self.showers

        snowfall: list[float] | Unset = UNSET
        if not isinstance(self.snowfall, Unset):
            snowfall = self.snowfall

        snow_depth: list[float] | Unset = UNSET
        if not isinstance(self.snow_depth, Unset):
            snow_depth = self.snow_depth

        snowfall_water_equivalent: list[float] | Unset = UNSET
        if not isinstance(self.snowfall_water_equivalent, Unset):
            snowfall_water_equivalent = self.snowfall_water_equivalent

        snow_depth_water_equivalent: list[float] | Unset = UNSET
        if not isinstance(self.snow_depth_water_equivalent, Unset):
            snow_depth_water_equivalent = self.snow_depth_water_equivalent

        weather_code: list[int] | Unset = UNSET
        if not isinstance(self.weather_code, Unset):
            weather_code = self.weather_code

        pressure_msl: list[float] | Unset = UNSET
        if not isinstance(self.pressure_msl, Unset):
            pressure_msl = self.pressure_msl

        surface_pressure: list[float] | Unset = UNSET
        if not isinstance(self.surface_pressure, Unset):
            surface_pressure = self.surface_pressure

        cloud_cover: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover, Unset):
            cloud_cover = self.cloud_cover

        cloud_cover_low: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_low, Unset):
            cloud_cover_low = self.cloud_cover_low

        cloud_cover_mid: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_mid, Unset):
            cloud_cover_mid = self.cloud_cover_mid

        cloud_cover_high: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_high, Unset):
            cloud_cover_high = self.cloud_cover_high

        visibility: list[float] | Unset = UNSET
        if not isinstance(self.visibility, Unset):
            visibility = self.visibility

        evapotranspiration: list[float] | Unset = UNSET
        if not isinstance(self.evapotranspiration, Unset):
            evapotranspiration = self.evapotranspiration

        et0_fao_evapotranspiration: list[float] | Unset = UNSET
        if not isinstance(self.et0_fao_evapotranspiration, Unset):
            et0_fao_evapotranspiration = self.et0_fao_evapotranspiration

        vapour_pressure_deficit: list[float] | Unset = UNSET
        if not isinstance(self.vapour_pressure_deficit, Unset):
            vapour_pressure_deficit = self.vapour_pressure_deficit

        runoff: list[float] | Unset = UNSET
        if not isinstance(self.runoff, Unset):
            runoff = self.runoff

        precipitation_type: list[int] | Unset = UNSET
        if not isinstance(self.precipitation_type, Unset):
            precipitation_type = self.precipitation_type

        rain_probability: list[float] | Unset = UNSET
        if not isinstance(self.rain_probability, Unset):
            rain_probability = self.rain_probability

        snowfall_probability: list[float] | Unset = UNSET
        if not isinstance(self.snowfall_probability, Unset):
            snowfall_probability = self.snowfall_probability

        freezing_rain_probability: list[float] | Unset = UNSET
        if not isinstance(self.freezing_rain_probability, Unset):
            freezing_rain_probability = self.freezing_rain_probability

        ice_pellets_probability: list[float] | Unset = UNSET
        if not isinstance(self.ice_pellets_probability, Unset):
            ice_pellets_probability = self.ice_pellets_probability

        thunderstorm_probability: list[float] | Unset = UNSET
        if not isinstance(self.thunderstorm_probability, Unset):
            thunderstorm_probability = self.thunderstorm_probability

        wind_speed_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_10m, Unset):
            wind_speed_10m = self.wind_speed_10m

        wind_speed_20m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_20m, Unset):
            wind_speed_20m = self.wind_speed_20m

        wind_speed_30m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_30m, Unset):
            wind_speed_30m = self.wind_speed_30m

        wind_speed_40m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_40m, Unset):
            wind_speed_40m = self.wind_speed_40m

        wind_speed_50m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_50m, Unset):
            wind_speed_50m = self.wind_speed_50m

        wind_speed_70m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_70m, Unset):
            wind_speed_70m = self.wind_speed_70m

        wind_speed_80m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_80m, Unset):
            wind_speed_80m = self.wind_speed_80m

        wind_speed_100m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_100m, Unset):
            wind_speed_100m = self.wind_speed_100m

        wind_speed_120m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_120m, Unset):
            wind_speed_120m = self.wind_speed_120m

        wind_speed_140m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_140m, Unset):
            wind_speed_140m = self.wind_speed_140m

        wind_speed_150m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_150m, Unset):
            wind_speed_150m = self.wind_speed_150m

        wind_speed_160m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_160m, Unset):
            wind_speed_160m = self.wind_speed_160m

        wind_speed_180m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_180m, Unset):
            wind_speed_180m = self.wind_speed_180m

        wind_speed_200m: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_200m, Unset):
            wind_speed_200m = self.wind_speed_200m

        wind_direction_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_10m, Unset):
            wind_direction_10m = self.wind_direction_10m

        wind_direction_20m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_20m, Unset):
            wind_direction_20m = self.wind_direction_20m

        wind_direction_30m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_30m, Unset):
            wind_direction_30m = self.wind_direction_30m

        wind_direction_40m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_40m, Unset):
            wind_direction_40m = self.wind_direction_40m

        wind_direction_50m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_50m, Unset):
            wind_direction_50m = self.wind_direction_50m

        wind_direction_70m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_70m, Unset):
            wind_direction_70m = self.wind_direction_70m

        wind_direction_80m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_80m, Unset):
            wind_direction_80m = self.wind_direction_80m

        wind_direction_100m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_100m, Unset):
            wind_direction_100m = self.wind_direction_100m

        wind_direction_120m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_120m, Unset):
            wind_direction_120m = self.wind_direction_120m

        wind_direction_140m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_140m, Unset):
            wind_direction_140m = self.wind_direction_140m

        wind_direction_150m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_150m, Unset):
            wind_direction_150m = self.wind_direction_150m

        wind_direction_160m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_160m, Unset):
            wind_direction_160m = self.wind_direction_160m

        wind_direction_180m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_180m, Unset):
            wind_direction_180m = self.wind_direction_180m

        wind_direction_200m: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_200m, Unset):
            wind_direction_200m = self.wind_direction_200m

        wind_gusts_10m: list[float] | Unset = UNSET
        if not isinstance(self.wind_gusts_10m, Unset):
            wind_gusts_10m = self.wind_gusts_10m

        temperature_20m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_20m, Unset):
            temperature_20m = self.temperature_20m

        temperature_40m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_40m, Unset):
            temperature_40m = self.temperature_40m

        temperature_50m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_50m, Unset):
            temperature_50m = self.temperature_50m

        temperature_80m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_80m, Unset):
            temperature_80m = self.temperature_80m

        temperature_100m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_100m, Unset):
            temperature_100m = self.temperature_100m

        temperature_120m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_120m, Unset):
            temperature_120m = self.temperature_120m

        temperature_150m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_150m, Unset):
            temperature_150m = self.temperature_150m

        temperature_180m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_180m, Unset):
            temperature_180m = self.temperature_180m

        temperature_200m: list[float] | Unset = UNSET
        if not isinstance(self.temperature_200m, Unset):
            temperature_200m = self.temperature_200m

        soil_temperature_0cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_0cm, Unset):
            soil_temperature_0cm = self.soil_temperature_0cm

        soil_temperature_6cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_6cm, Unset):
            soil_temperature_6cm = self.soil_temperature_6cm

        soil_temperature_18cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_18cm, Unset):
            soil_temperature_18cm = self.soil_temperature_18cm

        soil_temperature_54cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_54cm, Unset):
            soil_temperature_54cm = self.soil_temperature_54cm

        soil_temperature_162cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_162cm, Unset):
            soil_temperature_162cm = self.soil_temperature_162cm

        soil_temperature_486cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_486cm, Unset):
            soil_temperature_486cm = self.soil_temperature_486cm

        soil_temperature_1458cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_1458cm, Unset):
            soil_temperature_1458cm = self.soil_temperature_1458cm

        soil_temperature_0_to_7cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_0_to_7cm, Unset):
            soil_temperature_0_to_7cm = self.soil_temperature_0_to_7cm

        soil_temperature_7_to_28cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_7_to_28cm, Unset):
            soil_temperature_7_to_28cm = self.soil_temperature_7_to_28cm

        soil_temperature_28_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_28_to_100cm, Unset):
            soil_temperature_28_to_100cm = self.soil_temperature_28_to_100cm

        soil_temperature_100_to_255cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_100_to_255cm, Unset):
            soil_temperature_100_to_255cm = self.soil_temperature_100_to_255cm

        soil_temperature_0_to_10cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_0_to_10cm, Unset):
            soil_temperature_0_to_10cm = self.soil_temperature_0_to_10cm

        soil_temperature_10_to_40cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_10_to_40cm, Unset):
            soil_temperature_10_to_40cm = self.soil_temperature_10_to_40cm

        soil_temperature_40_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_40_to_100cm, Unset):
            soil_temperature_40_to_100cm = self.soil_temperature_40_to_100cm

        soil_temperature_100_to_200cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_100_to_200cm, Unset):
            soil_temperature_100_to_200cm = self.soil_temperature_100_to_200cm

        soil_temperature_10_to_35cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_10_to_35cm, Unset):
            soil_temperature_10_to_35cm = self.soil_temperature_10_to_35cm

        soil_temperature_35_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_35_to_100cm, Unset):
            soil_temperature_35_to_100cm = self.soil_temperature_35_to_100cm

        soil_temperature_100_to_300cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_temperature_100_to_300cm, Unset):
            soil_temperature_100_to_300cm = self.soil_temperature_100_to_300cm

        soil_moisture_0_to_1cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_0_to_1cm, Unset):
            soil_moisture_0_to_1cm = self.soil_moisture_0_to_1cm

        soil_moisture_1_to_3cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_1_to_3cm, Unset):
            soil_moisture_1_to_3cm = self.soil_moisture_1_to_3cm

        soil_moisture_3_to_9cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_3_to_9cm, Unset):
            soil_moisture_3_to_9cm = self.soil_moisture_3_to_9cm

        soil_moisture_9_to_27cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_9_to_27cm, Unset):
            soil_moisture_9_to_27cm = self.soil_moisture_9_to_27cm

        soil_moisture_27_to_81cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_27_to_81cm, Unset):
            soil_moisture_27_to_81cm = self.soil_moisture_27_to_81cm

        soil_moisture_81_to_243cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_81_to_243cm, Unset):
            soil_moisture_81_to_243cm = self.soil_moisture_81_to_243cm

        soil_moisture_243_to_729cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_243_to_729cm, Unset):
            soil_moisture_243_to_729cm = self.soil_moisture_243_to_729cm

        soil_moisture_729_to_2187cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_729_to_2187cm, Unset):
            soil_moisture_729_to_2187cm = self.soil_moisture_729_to_2187cm

        soil_moisture_0_to_7cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_0_to_7cm, Unset):
            soil_moisture_0_to_7cm = self.soil_moisture_0_to_7cm

        soil_moisture_7_to_28cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_7_to_28cm, Unset):
            soil_moisture_7_to_28cm = self.soil_moisture_7_to_28cm

        soil_moisture_28_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_28_to_100cm, Unset):
            soil_moisture_28_to_100cm = self.soil_moisture_28_to_100cm

        soil_moisture_100_to_255cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_100_to_255cm, Unset):
            soil_moisture_100_to_255cm = self.soil_moisture_100_to_255cm

        soil_moisture_0_to_10cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_0_to_10cm, Unset):
            soil_moisture_0_to_10cm = self.soil_moisture_0_to_10cm

        soil_moisture_10_to_40cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_10_to_40cm, Unset):
            soil_moisture_10_to_40cm = self.soil_moisture_10_to_40cm

        soil_moisture_40_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_40_to_100cm, Unset):
            soil_moisture_40_to_100cm = self.soil_moisture_40_to_100cm

        soil_moisture_100_to_200cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_100_to_200cm, Unset):
            soil_moisture_100_to_200cm = self.soil_moisture_100_to_200cm

        soil_moisture_10_to_35cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_10_to_35cm, Unset):
            soil_moisture_10_to_35cm = self.soil_moisture_10_to_35cm

        soil_moisture_35_to_100cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_35_to_100cm, Unset):
            soil_moisture_35_to_100cm = self.soil_moisture_35_to_100cm

        soil_moisture_100_to_300cm: list[float] | Unset = UNSET
        if not isinstance(self.soil_moisture_100_to_300cm, Unset):
            soil_moisture_100_to_300cm = self.soil_moisture_100_to_300cm

        uv_index: list[float] | Unset = UNSET
        if not isinstance(self.uv_index, Unset):
            uv_index = self.uv_index

        uv_index_clear_sky: list[float] | Unset = UNSET
        if not isinstance(self.uv_index_clear_sky, Unset):
            uv_index_clear_sky = self.uv_index_clear_sky

        is_day: list[int] | Unset = UNSET
        if not isinstance(self.is_day, Unset):
            is_day = self.is_day

        sunshine_duration: list[float] | Unset = UNSET
        if not isinstance(self.sunshine_duration, Unset):
            sunshine_duration = self.sunshine_duration

        wet_bulb_temperature_2m: list[float] | Unset = UNSET
        if not isinstance(self.wet_bulb_temperature_2m, Unset):
            wet_bulb_temperature_2m = self.wet_bulb_temperature_2m

        total_column_integrated_water_vapour: list[float] | Unset = UNSET
        if not isinstance(self.total_column_integrated_water_vapour, Unset):
            total_column_integrated_water_vapour = self.total_column_integrated_water_vapour

        cape: list[float] | Unset = UNSET
        if not isinstance(self.cape, Unset):
            cape = self.cape

        lifted_index: list[float] | Unset = UNSET
        if not isinstance(self.lifted_index, Unset):
            lifted_index = self.lifted_index

        convective_inhibition: list[float] | Unset = UNSET
        if not isinstance(self.convective_inhibition, Unset):
            convective_inhibition = self.convective_inhibition

        freezing_level_height: list[float] | Unset = UNSET
        if not isinstance(self.freezing_level_height, Unset):
            freezing_level_height = self.freezing_level_height

        boundary_layer_height: list[float] | Unset = UNSET
        if not isinstance(self.boundary_layer_height, Unset):
            boundary_layer_height = self.boundary_layer_height

        surface_temperature: list[float] | Unset = UNSET
        if not isinstance(self.surface_temperature, Unset):
            surface_temperature = self.surface_temperature

        mass_density_8m: list[float] | Unset = UNSET
        if not isinstance(self.mass_density_8m, Unset):
            mass_density_8m = self.mass_density_8m

        snowfall_height: list[float] | Unset = UNSET
        if not isinstance(self.snowfall_height, Unset):
            snowfall_height = self.snowfall_height

        convective_cloud_base: list[float] | Unset = UNSET
        if not isinstance(self.convective_cloud_base, Unset):
            convective_cloud_base = self.convective_cloud_base

        convective_cloud_top: list[float] | Unset = UNSET
        if not isinstance(self.convective_cloud_top, Unset):
            convective_cloud_top = self.convective_cloud_top

        updraft: list[float] | Unset = UNSET
        if not isinstance(self.updraft, Unset):
            updraft = self.updraft

        lightning_potential: list[float] | Unset = UNSET
        if not isinstance(self.lightning_potential, Unset):
            lightning_potential = self.lightning_potential

        lightning_density: list[float] | Unset = UNSET
        if not isinstance(self.lightning_density, Unset):
            lightning_density = self.lightning_density

        snow_height: list[float] | Unset = UNSET
        if not isinstance(self.snow_height, Unset):
            snow_height = self.snow_height

        roughness_length: list[float] | Unset = UNSET
        if not isinstance(self.roughness_length, Unset):
            roughness_length = self.roughness_length

        albedo: list[float] | Unset = UNSET
        if not isinstance(self.albedo, Unset):
            albedo = self.albedo

        k_index: list[float] | Unset = UNSET
        if not isinstance(self.k_index, Unset):
            k_index = self.k_index

        sea_level_height_msl: list[float] | Unset = UNSET
        if not isinstance(self.sea_level_height_msl, Unset):
            sea_level_height_msl = self.sea_level_height_msl

        sea_ice_thickness: list[float] | Unset = UNSET
        if not isinstance(self.sea_ice_thickness, Unset):
            sea_ice_thickness = self.sea_ice_thickness

        sea_surface_temperature: list[float] | Unset = UNSET
        if not isinstance(self.sea_surface_temperature, Unset):
            sea_surface_temperature = self.sea_surface_temperature

        ocean_current_velocity: list[float] | Unset = UNSET
        if not isinstance(self.ocean_current_velocity, Unset):
            ocean_current_velocity = self.ocean_current_velocity

        ocean_current_direction: list[float] | Unset = UNSET
        if not isinstance(self.ocean_current_direction, Unset):
            ocean_current_direction = self.ocean_current_direction

        shortwave_radiation: list[float] | Unset = UNSET
        if not isinstance(self.shortwave_radiation, Unset):
            shortwave_radiation = self.shortwave_radiation

        direct_radiation: list[float] | Unset = UNSET
        if not isinstance(self.direct_radiation, Unset):
            direct_radiation = self.direct_radiation

        diffuse_radiation: list[float] | Unset = UNSET
        if not isinstance(self.diffuse_radiation, Unset):
            diffuse_radiation = self.diffuse_radiation

        direct_normal_irradiance: list[float] | Unset = UNSET
        if not isinstance(self.direct_normal_irradiance, Unset):
            direct_normal_irradiance = self.direct_normal_irradiance

        global_tilted_irradiance: list[float] | Unset = UNSET
        if not isinstance(self.global_tilted_irradiance, Unset):
            global_tilted_irradiance = self.global_tilted_irradiance

        terrestrial_radiation: list[float] | Unset = UNSET
        if not isinstance(self.terrestrial_radiation, Unset):
            terrestrial_radiation = self.terrestrial_radiation

        shortwave_radiation_instant: list[float] | Unset = UNSET
        if not isinstance(self.shortwave_radiation_instant, Unset):
            shortwave_radiation_instant = self.shortwave_radiation_instant

        direct_radiation_instant: list[float] | Unset = UNSET
        if not isinstance(self.direct_radiation_instant, Unset):
            direct_radiation_instant = self.direct_radiation_instant

        diffuse_radiation_instant: list[float] | Unset = UNSET
        if not isinstance(self.diffuse_radiation_instant, Unset):
            diffuse_radiation_instant = self.diffuse_radiation_instant

        direct_normal_irradiance_instant: list[float] | Unset = UNSET
        if not isinstance(self.direct_normal_irradiance_instant, Unset):
            direct_normal_irradiance_instant = self.direct_normal_irradiance_instant

        global_tilted_irradiance_instant: list[float] | Unset = UNSET
        if not isinstance(self.global_tilted_irradiance_instant, Unset):
            global_tilted_irradiance_instant = self.global_tilted_irradiance_instant

        terrestrial_radiation_instant: list[float] | Unset = UNSET
        if not isinstance(self.terrestrial_radiation_instant, Unset):
            terrestrial_radiation_instant = self.terrestrial_radiation_instant

        temperature_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_1000_h_pa, Unset):
            temperature_1000_h_pa = self.temperature_1000_h_pa

        temperature_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_950_h_pa, Unset):
            temperature_950_h_pa = self.temperature_950_h_pa

        temperature_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_925_h_pa, Unset):
            temperature_925_h_pa = self.temperature_925_h_pa

        temperature_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_900_h_pa, Unset):
            temperature_900_h_pa = self.temperature_900_h_pa

        temperature_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_850_h_pa, Unset):
            temperature_850_h_pa = self.temperature_850_h_pa

        temperature_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_800_h_pa, Unset):
            temperature_800_h_pa = self.temperature_800_h_pa

        temperature_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_750_h_pa, Unset):
            temperature_750_h_pa = self.temperature_750_h_pa

        temperature_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_700_h_pa, Unset):
            temperature_700_h_pa = self.temperature_700_h_pa

        temperature_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_650_h_pa, Unset):
            temperature_650_h_pa = self.temperature_650_h_pa

        temperature_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_600_h_pa, Unset):
            temperature_600_h_pa = self.temperature_600_h_pa

        temperature_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_550_h_pa, Unset):
            temperature_550_h_pa = self.temperature_550_h_pa

        temperature_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_500_h_pa, Unset):
            temperature_500_h_pa = self.temperature_500_h_pa

        temperature_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_450_h_pa, Unset):
            temperature_450_h_pa = self.temperature_450_h_pa

        temperature_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_400_h_pa, Unset):
            temperature_400_h_pa = self.temperature_400_h_pa

        temperature_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_350_h_pa, Unset):
            temperature_350_h_pa = self.temperature_350_h_pa

        temperature_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_300_h_pa, Unset):
            temperature_300_h_pa = self.temperature_300_h_pa

        temperature_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_275_h_pa, Unset):
            temperature_275_h_pa = self.temperature_275_h_pa

        temperature_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_250_h_pa, Unset):
            temperature_250_h_pa = self.temperature_250_h_pa

        temperature_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_225_h_pa, Unset):
            temperature_225_h_pa = self.temperature_225_h_pa

        temperature_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_200_h_pa, Unset):
            temperature_200_h_pa = self.temperature_200_h_pa

        temperature_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_175_h_pa, Unset):
            temperature_175_h_pa = self.temperature_175_h_pa

        temperature_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_150_h_pa, Unset):
            temperature_150_h_pa = self.temperature_150_h_pa

        temperature_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_125_h_pa, Unset):
            temperature_125_h_pa = self.temperature_125_h_pa

        temperature_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_100_h_pa, Unset):
            temperature_100_h_pa = self.temperature_100_h_pa

        temperature_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_50_h_pa, Unset):
            temperature_50_h_pa = self.temperature_50_h_pa

        temperature_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.temperature_10_h_pa, Unset):
            temperature_10_h_pa = self.temperature_10_h_pa

        dew_point_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_1000_h_pa, Unset):
            dew_point_1000_h_pa = self.dew_point_1000_h_pa

        dew_point_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_950_h_pa, Unset):
            dew_point_950_h_pa = self.dew_point_950_h_pa

        dew_point_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_925_h_pa, Unset):
            dew_point_925_h_pa = self.dew_point_925_h_pa

        dew_point_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_900_h_pa, Unset):
            dew_point_900_h_pa = self.dew_point_900_h_pa

        dew_point_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_850_h_pa, Unset):
            dew_point_850_h_pa = self.dew_point_850_h_pa

        dew_point_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_800_h_pa, Unset):
            dew_point_800_h_pa = self.dew_point_800_h_pa

        dew_point_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_750_h_pa, Unset):
            dew_point_750_h_pa = self.dew_point_750_h_pa

        dew_point_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_700_h_pa, Unset):
            dew_point_700_h_pa = self.dew_point_700_h_pa

        dew_point_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_650_h_pa, Unset):
            dew_point_650_h_pa = self.dew_point_650_h_pa

        dew_point_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_600_h_pa, Unset):
            dew_point_600_h_pa = self.dew_point_600_h_pa

        dew_point_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_550_h_pa, Unset):
            dew_point_550_h_pa = self.dew_point_550_h_pa

        dew_point_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_500_h_pa, Unset):
            dew_point_500_h_pa = self.dew_point_500_h_pa

        dew_point_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_450_h_pa, Unset):
            dew_point_450_h_pa = self.dew_point_450_h_pa

        dew_point_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_400_h_pa, Unset):
            dew_point_400_h_pa = self.dew_point_400_h_pa

        dew_point_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_350_h_pa, Unset):
            dew_point_350_h_pa = self.dew_point_350_h_pa

        dew_point_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_300_h_pa, Unset):
            dew_point_300_h_pa = self.dew_point_300_h_pa

        dew_point_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_275_h_pa, Unset):
            dew_point_275_h_pa = self.dew_point_275_h_pa

        dew_point_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_250_h_pa, Unset):
            dew_point_250_h_pa = self.dew_point_250_h_pa

        dew_point_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_225_h_pa, Unset):
            dew_point_225_h_pa = self.dew_point_225_h_pa

        dew_point_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_200_h_pa, Unset):
            dew_point_200_h_pa = self.dew_point_200_h_pa

        dew_point_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_175_h_pa, Unset):
            dew_point_175_h_pa = self.dew_point_175_h_pa

        dew_point_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_150_h_pa, Unset):
            dew_point_150_h_pa = self.dew_point_150_h_pa

        dew_point_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_125_h_pa, Unset):
            dew_point_125_h_pa = self.dew_point_125_h_pa

        dew_point_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_100_h_pa, Unset):
            dew_point_100_h_pa = self.dew_point_100_h_pa

        dew_point_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_50_h_pa, Unset):
            dew_point_50_h_pa = self.dew_point_50_h_pa

        dew_point_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.dew_point_10_h_pa, Unset):
            dew_point_10_h_pa = self.dew_point_10_h_pa

        relative_humidity_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_1000_h_pa, Unset):
            relative_humidity_1000_h_pa = self.relative_humidity_1000_h_pa

        relative_humidity_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_950_h_pa, Unset):
            relative_humidity_950_h_pa = self.relative_humidity_950_h_pa

        relative_humidity_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_925_h_pa, Unset):
            relative_humidity_925_h_pa = self.relative_humidity_925_h_pa

        relative_humidity_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_900_h_pa, Unset):
            relative_humidity_900_h_pa = self.relative_humidity_900_h_pa

        relative_humidity_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_850_h_pa, Unset):
            relative_humidity_850_h_pa = self.relative_humidity_850_h_pa

        relative_humidity_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_800_h_pa, Unset):
            relative_humidity_800_h_pa = self.relative_humidity_800_h_pa

        relative_humidity_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_750_h_pa, Unset):
            relative_humidity_750_h_pa = self.relative_humidity_750_h_pa

        relative_humidity_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_700_h_pa, Unset):
            relative_humidity_700_h_pa = self.relative_humidity_700_h_pa

        relative_humidity_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_650_h_pa, Unset):
            relative_humidity_650_h_pa = self.relative_humidity_650_h_pa

        relative_humidity_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_600_h_pa, Unset):
            relative_humidity_600_h_pa = self.relative_humidity_600_h_pa

        relative_humidity_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_550_h_pa, Unset):
            relative_humidity_550_h_pa = self.relative_humidity_550_h_pa

        relative_humidity_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_500_h_pa, Unset):
            relative_humidity_500_h_pa = self.relative_humidity_500_h_pa

        relative_humidity_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_450_h_pa, Unset):
            relative_humidity_450_h_pa = self.relative_humidity_450_h_pa

        relative_humidity_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_400_h_pa, Unset):
            relative_humidity_400_h_pa = self.relative_humidity_400_h_pa

        relative_humidity_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_350_h_pa, Unset):
            relative_humidity_350_h_pa = self.relative_humidity_350_h_pa

        relative_humidity_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_300_h_pa, Unset):
            relative_humidity_300_h_pa = self.relative_humidity_300_h_pa

        relative_humidity_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_275_h_pa, Unset):
            relative_humidity_275_h_pa = self.relative_humidity_275_h_pa

        relative_humidity_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_250_h_pa, Unset):
            relative_humidity_250_h_pa = self.relative_humidity_250_h_pa

        relative_humidity_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_225_h_pa, Unset):
            relative_humidity_225_h_pa = self.relative_humidity_225_h_pa

        relative_humidity_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_200_h_pa, Unset):
            relative_humidity_200_h_pa = self.relative_humidity_200_h_pa

        relative_humidity_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_175_h_pa, Unset):
            relative_humidity_175_h_pa = self.relative_humidity_175_h_pa

        relative_humidity_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_150_h_pa, Unset):
            relative_humidity_150_h_pa = self.relative_humidity_150_h_pa

        relative_humidity_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_125_h_pa, Unset):
            relative_humidity_125_h_pa = self.relative_humidity_125_h_pa

        relative_humidity_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_100_h_pa, Unset):
            relative_humidity_100_h_pa = self.relative_humidity_100_h_pa

        relative_humidity_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_50_h_pa, Unset):
            relative_humidity_50_h_pa = self.relative_humidity_50_h_pa

        relative_humidity_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.relative_humidity_10_h_pa, Unset):
            relative_humidity_10_h_pa = self.relative_humidity_10_h_pa

        cloud_cover_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_1000_h_pa, Unset):
            cloud_cover_1000_h_pa = self.cloud_cover_1000_h_pa

        cloud_cover_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_950_h_pa, Unset):
            cloud_cover_950_h_pa = self.cloud_cover_950_h_pa

        cloud_cover_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_925_h_pa, Unset):
            cloud_cover_925_h_pa = self.cloud_cover_925_h_pa

        cloud_cover_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_900_h_pa, Unset):
            cloud_cover_900_h_pa = self.cloud_cover_900_h_pa

        cloud_cover_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_850_h_pa, Unset):
            cloud_cover_850_h_pa = self.cloud_cover_850_h_pa

        cloud_cover_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_800_h_pa, Unset):
            cloud_cover_800_h_pa = self.cloud_cover_800_h_pa

        cloud_cover_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_750_h_pa, Unset):
            cloud_cover_750_h_pa = self.cloud_cover_750_h_pa

        cloud_cover_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_700_h_pa, Unset):
            cloud_cover_700_h_pa = self.cloud_cover_700_h_pa

        cloud_cover_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_650_h_pa, Unset):
            cloud_cover_650_h_pa = self.cloud_cover_650_h_pa

        cloud_cover_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_600_h_pa, Unset):
            cloud_cover_600_h_pa = self.cloud_cover_600_h_pa

        cloud_cover_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_550_h_pa, Unset):
            cloud_cover_550_h_pa = self.cloud_cover_550_h_pa

        cloud_cover_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_500_h_pa, Unset):
            cloud_cover_500_h_pa = self.cloud_cover_500_h_pa

        cloud_cover_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_450_h_pa, Unset):
            cloud_cover_450_h_pa = self.cloud_cover_450_h_pa

        cloud_cover_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_400_h_pa, Unset):
            cloud_cover_400_h_pa = self.cloud_cover_400_h_pa

        cloud_cover_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_350_h_pa, Unset):
            cloud_cover_350_h_pa = self.cloud_cover_350_h_pa

        cloud_cover_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_300_h_pa, Unset):
            cloud_cover_300_h_pa = self.cloud_cover_300_h_pa

        cloud_cover_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_275_h_pa, Unset):
            cloud_cover_275_h_pa = self.cloud_cover_275_h_pa

        cloud_cover_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_250_h_pa, Unset):
            cloud_cover_250_h_pa = self.cloud_cover_250_h_pa

        cloud_cover_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_225_h_pa, Unset):
            cloud_cover_225_h_pa = self.cloud_cover_225_h_pa

        cloud_cover_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_200_h_pa, Unset):
            cloud_cover_200_h_pa = self.cloud_cover_200_h_pa

        cloud_cover_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_175_h_pa, Unset):
            cloud_cover_175_h_pa = self.cloud_cover_175_h_pa

        cloud_cover_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_150_h_pa, Unset):
            cloud_cover_150_h_pa = self.cloud_cover_150_h_pa

        cloud_cover_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_125_h_pa, Unset):
            cloud_cover_125_h_pa = self.cloud_cover_125_h_pa

        cloud_cover_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_100_h_pa, Unset):
            cloud_cover_100_h_pa = self.cloud_cover_100_h_pa

        cloud_cover_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_50_h_pa, Unset):
            cloud_cover_50_h_pa = self.cloud_cover_50_h_pa

        cloud_cover_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.cloud_cover_10_h_pa, Unset):
            cloud_cover_10_h_pa = self.cloud_cover_10_h_pa

        wind_speed_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_1000_h_pa, Unset):
            wind_speed_1000_h_pa = self.wind_speed_1000_h_pa

        wind_speed_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_950_h_pa, Unset):
            wind_speed_950_h_pa = self.wind_speed_950_h_pa

        wind_speed_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_925_h_pa, Unset):
            wind_speed_925_h_pa = self.wind_speed_925_h_pa

        wind_speed_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_900_h_pa, Unset):
            wind_speed_900_h_pa = self.wind_speed_900_h_pa

        wind_speed_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_850_h_pa, Unset):
            wind_speed_850_h_pa = self.wind_speed_850_h_pa

        wind_speed_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_800_h_pa, Unset):
            wind_speed_800_h_pa = self.wind_speed_800_h_pa

        wind_speed_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_750_h_pa, Unset):
            wind_speed_750_h_pa = self.wind_speed_750_h_pa

        wind_speed_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_700_h_pa, Unset):
            wind_speed_700_h_pa = self.wind_speed_700_h_pa

        wind_speed_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_650_h_pa, Unset):
            wind_speed_650_h_pa = self.wind_speed_650_h_pa

        wind_speed_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_600_h_pa, Unset):
            wind_speed_600_h_pa = self.wind_speed_600_h_pa

        wind_speed_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_550_h_pa, Unset):
            wind_speed_550_h_pa = self.wind_speed_550_h_pa

        wind_speed_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_500_h_pa, Unset):
            wind_speed_500_h_pa = self.wind_speed_500_h_pa

        wind_speed_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_450_h_pa, Unset):
            wind_speed_450_h_pa = self.wind_speed_450_h_pa

        wind_speed_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_400_h_pa, Unset):
            wind_speed_400_h_pa = self.wind_speed_400_h_pa

        wind_speed_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_350_h_pa, Unset):
            wind_speed_350_h_pa = self.wind_speed_350_h_pa

        wind_speed_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_300_h_pa, Unset):
            wind_speed_300_h_pa = self.wind_speed_300_h_pa

        wind_speed_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_275_h_pa, Unset):
            wind_speed_275_h_pa = self.wind_speed_275_h_pa

        wind_speed_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_250_h_pa, Unset):
            wind_speed_250_h_pa = self.wind_speed_250_h_pa

        wind_speed_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_225_h_pa, Unset):
            wind_speed_225_h_pa = self.wind_speed_225_h_pa

        wind_speed_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_200_h_pa, Unset):
            wind_speed_200_h_pa = self.wind_speed_200_h_pa

        wind_speed_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_175_h_pa, Unset):
            wind_speed_175_h_pa = self.wind_speed_175_h_pa

        wind_speed_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_150_h_pa, Unset):
            wind_speed_150_h_pa = self.wind_speed_150_h_pa

        wind_speed_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_125_h_pa, Unset):
            wind_speed_125_h_pa = self.wind_speed_125_h_pa

        wind_speed_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_100_h_pa, Unset):
            wind_speed_100_h_pa = self.wind_speed_100_h_pa

        wind_speed_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_50_h_pa, Unset):
            wind_speed_50_h_pa = self.wind_speed_50_h_pa

        wind_speed_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_speed_10_h_pa, Unset):
            wind_speed_10_h_pa = self.wind_speed_10_h_pa

        wind_direction_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_1000_h_pa, Unset):
            wind_direction_1000_h_pa = self.wind_direction_1000_h_pa

        wind_direction_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_950_h_pa, Unset):
            wind_direction_950_h_pa = self.wind_direction_950_h_pa

        wind_direction_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_925_h_pa, Unset):
            wind_direction_925_h_pa = self.wind_direction_925_h_pa

        wind_direction_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_900_h_pa, Unset):
            wind_direction_900_h_pa = self.wind_direction_900_h_pa

        wind_direction_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_850_h_pa, Unset):
            wind_direction_850_h_pa = self.wind_direction_850_h_pa

        wind_direction_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_800_h_pa, Unset):
            wind_direction_800_h_pa = self.wind_direction_800_h_pa

        wind_direction_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_750_h_pa, Unset):
            wind_direction_750_h_pa = self.wind_direction_750_h_pa

        wind_direction_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_700_h_pa, Unset):
            wind_direction_700_h_pa = self.wind_direction_700_h_pa

        wind_direction_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_650_h_pa, Unset):
            wind_direction_650_h_pa = self.wind_direction_650_h_pa

        wind_direction_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_600_h_pa, Unset):
            wind_direction_600_h_pa = self.wind_direction_600_h_pa

        wind_direction_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_550_h_pa, Unset):
            wind_direction_550_h_pa = self.wind_direction_550_h_pa

        wind_direction_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_500_h_pa, Unset):
            wind_direction_500_h_pa = self.wind_direction_500_h_pa

        wind_direction_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_450_h_pa, Unset):
            wind_direction_450_h_pa = self.wind_direction_450_h_pa

        wind_direction_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_400_h_pa, Unset):
            wind_direction_400_h_pa = self.wind_direction_400_h_pa

        wind_direction_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_350_h_pa, Unset):
            wind_direction_350_h_pa = self.wind_direction_350_h_pa

        wind_direction_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_300_h_pa, Unset):
            wind_direction_300_h_pa = self.wind_direction_300_h_pa

        wind_direction_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_275_h_pa, Unset):
            wind_direction_275_h_pa = self.wind_direction_275_h_pa

        wind_direction_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_250_h_pa, Unset):
            wind_direction_250_h_pa = self.wind_direction_250_h_pa

        wind_direction_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_225_h_pa, Unset):
            wind_direction_225_h_pa = self.wind_direction_225_h_pa

        wind_direction_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_200_h_pa, Unset):
            wind_direction_200_h_pa = self.wind_direction_200_h_pa

        wind_direction_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_175_h_pa, Unset):
            wind_direction_175_h_pa = self.wind_direction_175_h_pa

        wind_direction_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_150_h_pa, Unset):
            wind_direction_150_h_pa = self.wind_direction_150_h_pa

        wind_direction_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_125_h_pa, Unset):
            wind_direction_125_h_pa = self.wind_direction_125_h_pa

        wind_direction_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_100_h_pa, Unset):
            wind_direction_100_h_pa = self.wind_direction_100_h_pa

        wind_direction_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_50_h_pa, Unset):
            wind_direction_50_h_pa = self.wind_direction_50_h_pa

        wind_direction_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.wind_direction_10_h_pa, Unset):
            wind_direction_10_h_pa = self.wind_direction_10_h_pa

        vertical_velocity_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_1000_h_pa, Unset):
            vertical_velocity_1000_h_pa = self.vertical_velocity_1000_h_pa

        vertical_velocity_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_950_h_pa, Unset):
            vertical_velocity_950_h_pa = self.vertical_velocity_950_h_pa

        vertical_velocity_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_925_h_pa, Unset):
            vertical_velocity_925_h_pa = self.vertical_velocity_925_h_pa

        vertical_velocity_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_900_h_pa, Unset):
            vertical_velocity_900_h_pa = self.vertical_velocity_900_h_pa

        vertical_velocity_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_850_h_pa, Unset):
            vertical_velocity_850_h_pa = self.vertical_velocity_850_h_pa

        vertical_velocity_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_800_h_pa, Unset):
            vertical_velocity_800_h_pa = self.vertical_velocity_800_h_pa

        vertical_velocity_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_750_h_pa, Unset):
            vertical_velocity_750_h_pa = self.vertical_velocity_750_h_pa

        vertical_velocity_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_700_h_pa, Unset):
            vertical_velocity_700_h_pa = self.vertical_velocity_700_h_pa

        vertical_velocity_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_650_h_pa, Unset):
            vertical_velocity_650_h_pa = self.vertical_velocity_650_h_pa

        vertical_velocity_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_600_h_pa, Unset):
            vertical_velocity_600_h_pa = self.vertical_velocity_600_h_pa

        vertical_velocity_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_550_h_pa, Unset):
            vertical_velocity_550_h_pa = self.vertical_velocity_550_h_pa

        vertical_velocity_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_500_h_pa, Unset):
            vertical_velocity_500_h_pa = self.vertical_velocity_500_h_pa

        vertical_velocity_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_450_h_pa, Unset):
            vertical_velocity_450_h_pa = self.vertical_velocity_450_h_pa

        vertical_velocity_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_400_h_pa, Unset):
            vertical_velocity_400_h_pa = self.vertical_velocity_400_h_pa

        vertical_velocity_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_350_h_pa, Unset):
            vertical_velocity_350_h_pa = self.vertical_velocity_350_h_pa

        vertical_velocity_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_300_h_pa, Unset):
            vertical_velocity_300_h_pa = self.vertical_velocity_300_h_pa

        vertical_velocity_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_275_h_pa, Unset):
            vertical_velocity_275_h_pa = self.vertical_velocity_275_h_pa

        vertical_velocity_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_250_h_pa, Unset):
            vertical_velocity_250_h_pa = self.vertical_velocity_250_h_pa

        vertical_velocity_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_225_h_pa, Unset):
            vertical_velocity_225_h_pa = self.vertical_velocity_225_h_pa

        vertical_velocity_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_200_h_pa, Unset):
            vertical_velocity_200_h_pa = self.vertical_velocity_200_h_pa

        vertical_velocity_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_175_h_pa, Unset):
            vertical_velocity_175_h_pa = self.vertical_velocity_175_h_pa

        vertical_velocity_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_150_h_pa, Unset):
            vertical_velocity_150_h_pa = self.vertical_velocity_150_h_pa

        vertical_velocity_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_125_h_pa, Unset):
            vertical_velocity_125_h_pa = self.vertical_velocity_125_h_pa

        vertical_velocity_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_100_h_pa, Unset):
            vertical_velocity_100_h_pa = self.vertical_velocity_100_h_pa

        vertical_velocity_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_50_h_pa, Unset):
            vertical_velocity_50_h_pa = self.vertical_velocity_50_h_pa

        vertical_velocity_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.vertical_velocity_10_h_pa, Unset):
            vertical_velocity_10_h_pa = self.vertical_velocity_10_h_pa

        geopotential_height_1000_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_1000_h_pa, Unset):
            geopotential_height_1000_h_pa = self.geopotential_height_1000_h_pa

        geopotential_height_950_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_950_h_pa, Unset):
            geopotential_height_950_h_pa = self.geopotential_height_950_h_pa

        geopotential_height_925_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_925_h_pa, Unset):
            geopotential_height_925_h_pa = self.geopotential_height_925_h_pa

        geopotential_height_900_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_900_h_pa, Unset):
            geopotential_height_900_h_pa = self.geopotential_height_900_h_pa

        geopotential_height_850_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_850_h_pa, Unset):
            geopotential_height_850_h_pa = self.geopotential_height_850_h_pa

        geopotential_height_800_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_800_h_pa, Unset):
            geopotential_height_800_h_pa = self.geopotential_height_800_h_pa

        geopotential_height_750_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_750_h_pa, Unset):
            geopotential_height_750_h_pa = self.geopotential_height_750_h_pa

        geopotential_height_700_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_700_h_pa, Unset):
            geopotential_height_700_h_pa = self.geopotential_height_700_h_pa

        geopotential_height_650_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_650_h_pa, Unset):
            geopotential_height_650_h_pa = self.geopotential_height_650_h_pa

        geopotential_height_600_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_600_h_pa, Unset):
            geopotential_height_600_h_pa = self.geopotential_height_600_h_pa

        geopotential_height_550_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_550_h_pa, Unset):
            geopotential_height_550_h_pa = self.geopotential_height_550_h_pa

        geopotential_height_500_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_500_h_pa, Unset):
            geopotential_height_500_h_pa = self.geopotential_height_500_h_pa

        geopotential_height_450_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_450_h_pa, Unset):
            geopotential_height_450_h_pa = self.geopotential_height_450_h_pa

        geopotential_height_400_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_400_h_pa, Unset):
            geopotential_height_400_h_pa = self.geopotential_height_400_h_pa

        geopotential_height_350_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_350_h_pa, Unset):
            geopotential_height_350_h_pa = self.geopotential_height_350_h_pa

        geopotential_height_300_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_300_h_pa, Unset):
            geopotential_height_300_h_pa = self.geopotential_height_300_h_pa

        geopotential_height_275_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_275_h_pa, Unset):
            geopotential_height_275_h_pa = self.geopotential_height_275_h_pa

        geopotential_height_250_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_250_h_pa, Unset):
            geopotential_height_250_h_pa = self.geopotential_height_250_h_pa

        geopotential_height_225_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_225_h_pa, Unset):
            geopotential_height_225_h_pa = self.geopotential_height_225_h_pa

        geopotential_height_200_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_200_h_pa, Unset):
            geopotential_height_200_h_pa = self.geopotential_height_200_h_pa

        geopotential_height_175_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_175_h_pa, Unset):
            geopotential_height_175_h_pa = self.geopotential_height_175_h_pa

        geopotential_height_150_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_150_h_pa, Unset):
            geopotential_height_150_h_pa = self.geopotential_height_150_h_pa

        geopotential_height_125_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_125_h_pa, Unset):
            geopotential_height_125_h_pa = self.geopotential_height_125_h_pa

        geopotential_height_100_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_100_h_pa, Unset):
            geopotential_height_100_h_pa = self.geopotential_height_100_h_pa

        geopotential_height_50_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_50_h_pa, Unset):
            geopotential_height_50_h_pa = self.geopotential_height_50_h_pa

        geopotential_height_10_h_pa: list[float] | Unset = UNSET
        if not isinstance(self.geopotential_height_10_h_pa, Unset):
            geopotential_height_10_h_pa = self.geopotential_height_10_h_pa

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if temperature_2m is not UNSET:
            field_dict["temperature_2m"] = temperature_2m
        if temperature_2m_min is not UNSET:
            field_dict["temperature_2m_min"] = temperature_2m_min
        if temperature_2m_max is not UNSET:
            field_dict["temperature_2m_max"] = temperature_2m_max
        if relative_humidity_2m is not UNSET:
            field_dict["relative_humidity_2m"] = relative_humidity_2m
        if dew_point_2m is not UNSET:
            field_dict["dew_point_2m"] = dew_point_2m
        if apparent_temperature is not UNSET:
            field_dict["apparent_temperature"] = apparent_temperature
        if precipitation_probability is not UNSET:
            field_dict["precipitation_probability"] = precipitation_probability
        if precipitation is not UNSET:
            field_dict["precipitation"] = precipitation
        if rain is not UNSET:
            field_dict["rain"] = rain
        if showers is not UNSET:
            field_dict["showers"] = showers
        if snowfall is not UNSET:
            field_dict["snowfall"] = snowfall
        if snow_depth is not UNSET:
            field_dict["snow_depth"] = snow_depth
        if snowfall_water_equivalent is not UNSET:
            field_dict["snowfall_water_equivalent"] = snowfall_water_equivalent
        if snow_depth_water_equivalent is not UNSET:
            field_dict["snow_depth_water_equivalent"] = snow_depth_water_equivalent
        if weather_code is not UNSET:
            field_dict["weather_code"] = weather_code
        if pressure_msl is not UNSET:
            field_dict["pressure_msl"] = pressure_msl
        if surface_pressure is not UNSET:
            field_dict["surface_pressure"] = surface_pressure
        if cloud_cover is not UNSET:
            field_dict["cloud_cover"] = cloud_cover
        if cloud_cover_low is not UNSET:
            field_dict["cloud_cover_low"] = cloud_cover_low
        if cloud_cover_mid is not UNSET:
            field_dict["cloud_cover_mid"] = cloud_cover_mid
        if cloud_cover_high is not UNSET:
            field_dict["cloud_cover_high"] = cloud_cover_high
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if evapotranspiration is not UNSET:
            field_dict["evapotranspiration"] = evapotranspiration
        if et0_fao_evapotranspiration is not UNSET:
            field_dict["et0_fao_evapotranspiration"] = et0_fao_evapotranspiration
        if vapour_pressure_deficit is not UNSET:
            field_dict["vapour_pressure_deficit"] = vapour_pressure_deficit
        if runoff is not UNSET:
            field_dict["runoff"] = runoff
        if precipitation_type is not UNSET:
            field_dict["precipitation_type"] = precipitation_type
        if rain_probability is not UNSET:
            field_dict["rain_probability"] = rain_probability
        if snowfall_probability is not UNSET:
            field_dict["snowfall_probability"] = snowfall_probability
        if freezing_rain_probability is not UNSET:
            field_dict["freezing_rain_probability"] = freezing_rain_probability
        if ice_pellets_probability is not UNSET:
            field_dict["ice_pellets_probability"] = ice_pellets_probability
        if thunderstorm_probability is not UNSET:
            field_dict["thunderstorm_probability"] = thunderstorm_probability
        if wind_speed_10m is not UNSET:
            field_dict["wind_speed_10m"] = wind_speed_10m
        if wind_speed_20m is not UNSET:
            field_dict["wind_speed_20m"] = wind_speed_20m
        if wind_speed_30m is not UNSET:
            field_dict["wind_speed_30m"] = wind_speed_30m
        if wind_speed_40m is not UNSET:
            field_dict["wind_speed_40m"] = wind_speed_40m
        if wind_speed_50m is not UNSET:
            field_dict["wind_speed_50m"] = wind_speed_50m
        if wind_speed_70m is not UNSET:
            field_dict["wind_speed_70m"] = wind_speed_70m
        if wind_speed_80m is not UNSET:
            field_dict["wind_speed_80m"] = wind_speed_80m
        if wind_speed_100m is not UNSET:
            field_dict["wind_speed_100m"] = wind_speed_100m
        if wind_speed_120m is not UNSET:
            field_dict["wind_speed_120m"] = wind_speed_120m
        if wind_speed_140m is not UNSET:
            field_dict["wind_speed_140m"] = wind_speed_140m
        if wind_speed_150m is not UNSET:
            field_dict["wind_speed_150m"] = wind_speed_150m
        if wind_speed_160m is not UNSET:
            field_dict["wind_speed_160m"] = wind_speed_160m
        if wind_speed_180m is not UNSET:
            field_dict["wind_speed_180m"] = wind_speed_180m
        if wind_speed_200m is not UNSET:
            field_dict["wind_speed_200m"] = wind_speed_200m
        if wind_direction_10m is not UNSET:
            field_dict["wind_direction_10m"] = wind_direction_10m
        if wind_direction_20m is not UNSET:
            field_dict["wind_direction_20m"] = wind_direction_20m
        if wind_direction_30m is not UNSET:
            field_dict["wind_direction_30m"] = wind_direction_30m
        if wind_direction_40m is not UNSET:
            field_dict["wind_direction_40m"] = wind_direction_40m
        if wind_direction_50m is not UNSET:
            field_dict["wind_direction_50m"] = wind_direction_50m
        if wind_direction_70m is not UNSET:
            field_dict["wind_direction_70m"] = wind_direction_70m
        if wind_direction_80m is not UNSET:
            field_dict["wind_direction_80m"] = wind_direction_80m
        if wind_direction_100m is not UNSET:
            field_dict["wind_direction_100m"] = wind_direction_100m
        if wind_direction_120m is not UNSET:
            field_dict["wind_direction_120m"] = wind_direction_120m
        if wind_direction_140m is not UNSET:
            field_dict["wind_direction_140m"] = wind_direction_140m
        if wind_direction_150m is not UNSET:
            field_dict["wind_direction_150m"] = wind_direction_150m
        if wind_direction_160m is not UNSET:
            field_dict["wind_direction_160m"] = wind_direction_160m
        if wind_direction_180m is not UNSET:
            field_dict["wind_direction_180m"] = wind_direction_180m
        if wind_direction_200m is not UNSET:
            field_dict["wind_direction_200m"] = wind_direction_200m
        if wind_gusts_10m is not UNSET:
            field_dict["wind_gusts_10m"] = wind_gusts_10m
        if temperature_20m is not UNSET:
            field_dict["temperature_20m"] = temperature_20m
        if temperature_40m is not UNSET:
            field_dict["temperature_40m"] = temperature_40m
        if temperature_50m is not UNSET:
            field_dict["temperature_50m"] = temperature_50m
        if temperature_80m is not UNSET:
            field_dict["temperature_80m"] = temperature_80m
        if temperature_100m is not UNSET:
            field_dict["temperature_100m"] = temperature_100m
        if temperature_120m is not UNSET:
            field_dict["temperature_120m"] = temperature_120m
        if temperature_150m is not UNSET:
            field_dict["temperature_150m"] = temperature_150m
        if temperature_180m is not UNSET:
            field_dict["temperature_180m"] = temperature_180m
        if temperature_200m is not UNSET:
            field_dict["temperature_200m"] = temperature_200m
        if soil_temperature_0cm is not UNSET:
            field_dict["soil_temperature_0cm"] = soil_temperature_0cm
        if soil_temperature_6cm is not UNSET:
            field_dict["soil_temperature_6cm"] = soil_temperature_6cm
        if soil_temperature_18cm is not UNSET:
            field_dict["soil_temperature_18cm"] = soil_temperature_18cm
        if soil_temperature_54cm is not UNSET:
            field_dict["soil_temperature_54cm"] = soil_temperature_54cm
        if soil_temperature_162cm is not UNSET:
            field_dict["soil_temperature_162cm"] = soil_temperature_162cm
        if soil_temperature_486cm is not UNSET:
            field_dict["soil_temperature_486cm"] = soil_temperature_486cm
        if soil_temperature_1458cm is not UNSET:
            field_dict["soil_temperature_1458cm"] = soil_temperature_1458cm
        if soil_temperature_0_to_7cm is not UNSET:
            field_dict["soil_temperature_0_to_7cm"] = soil_temperature_0_to_7cm
        if soil_temperature_7_to_28cm is not UNSET:
            field_dict["soil_temperature_7_to_28cm"] = soil_temperature_7_to_28cm
        if soil_temperature_28_to_100cm is not UNSET:
            field_dict["soil_temperature_28_to_100cm"] = soil_temperature_28_to_100cm
        if soil_temperature_100_to_255cm is not UNSET:
            field_dict["soil_temperature_100_to_255cm"] = soil_temperature_100_to_255cm
        if soil_temperature_0_to_10cm is not UNSET:
            field_dict["soil_temperature_0_to_10cm"] = soil_temperature_0_to_10cm
        if soil_temperature_10_to_40cm is not UNSET:
            field_dict["soil_temperature_10_to_40cm"] = soil_temperature_10_to_40cm
        if soil_temperature_40_to_100cm is not UNSET:
            field_dict["soil_temperature_40_to_100cm"] = soil_temperature_40_to_100cm
        if soil_temperature_100_to_200cm is not UNSET:
            field_dict["soil_temperature_100_to_200cm"] = soil_temperature_100_to_200cm
        if soil_temperature_10_to_35cm is not UNSET:
            field_dict["soil_temperature_10_to_35cm"] = soil_temperature_10_to_35cm
        if soil_temperature_35_to_100cm is not UNSET:
            field_dict["soil_temperature_35_to_100cm"] = soil_temperature_35_to_100cm
        if soil_temperature_100_to_300cm is not UNSET:
            field_dict["soil_temperature_100_to_300cm"] = soil_temperature_100_to_300cm
        if soil_moisture_0_to_1cm is not UNSET:
            field_dict["soil_moisture_0_to_1cm"] = soil_moisture_0_to_1cm
        if soil_moisture_1_to_3cm is not UNSET:
            field_dict["soil_moisture_1_to_3cm"] = soil_moisture_1_to_3cm
        if soil_moisture_3_to_9cm is not UNSET:
            field_dict["soil_moisture_3_to_9cm"] = soil_moisture_3_to_9cm
        if soil_moisture_9_to_27cm is not UNSET:
            field_dict["soil_moisture_9_to_27cm"] = soil_moisture_9_to_27cm
        if soil_moisture_27_to_81cm is not UNSET:
            field_dict["soil_moisture_27_to_81cm"] = soil_moisture_27_to_81cm
        if soil_moisture_81_to_243cm is not UNSET:
            field_dict["soil_moisture_81_to_243cm"] = soil_moisture_81_to_243cm
        if soil_moisture_243_to_729cm is not UNSET:
            field_dict["soil_moisture_243_to_729cm"] = soil_moisture_243_to_729cm
        if soil_moisture_729_to_2187cm is not UNSET:
            field_dict["soil_moisture_729_to_2187cm"] = soil_moisture_729_to_2187cm
        if soil_moisture_0_to_7cm is not UNSET:
            field_dict["soil_moisture_0_to_7cm"] = soil_moisture_0_to_7cm
        if soil_moisture_7_to_28cm is not UNSET:
            field_dict["soil_moisture_7_to_28cm"] = soil_moisture_7_to_28cm
        if soil_moisture_28_to_100cm is not UNSET:
            field_dict["soil_moisture_28_to_100cm"] = soil_moisture_28_to_100cm
        if soil_moisture_100_to_255cm is not UNSET:
            field_dict["soil_moisture_100_to_255cm"] = soil_moisture_100_to_255cm
        if soil_moisture_0_to_10cm is not UNSET:
            field_dict["soil_moisture_0_to_10cm"] = soil_moisture_0_to_10cm
        if soil_moisture_10_to_40cm is not UNSET:
            field_dict["soil_moisture_10_to_40cm"] = soil_moisture_10_to_40cm
        if soil_moisture_40_to_100cm is not UNSET:
            field_dict["soil_moisture_40_to_100cm"] = soil_moisture_40_to_100cm
        if soil_moisture_100_to_200cm is not UNSET:
            field_dict["soil_moisture_100_to_200cm"] = soil_moisture_100_to_200cm
        if soil_moisture_10_to_35cm is not UNSET:
            field_dict["soil_moisture_10_to_35cm"] = soil_moisture_10_to_35cm
        if soil_moisture_35_to_100cm is not UNSET:
            field_dict["soil_moisture_35_to_100cm"] = soil_moisture_35_to_100cm
        if soil_moisture_100_to_300cm is not UNSET:
            field_dict["soil_moisture_100_to_300cm"] = soil_moisture_100_to_300cm
        if uv_index is not UNSET:
            field_dict["uv_index"] = uv_index
        if uv_index_clear_sky is not UNSET:
            field_dict["uv_index_clear_sky"] = uv_index_clear_sky
        if is_day is not UNSET:
            field_dict["is_day"] = is_day
        if sunshine_duration is not UNSET:
            field_dict["sunshine_duration"] = sunshine_duration
        if wet_bulb_temperature_2m is not UNSET:
            field_dict["wet_bulb_temperature_2m"] = wet_bulb_temperature_2m
        if total_column_integrated_water_vapour is not UNSET:
            field_dict["total_column_integrated_water_vapour"] = total_column_integrated_water_vapour
        if cape is not UNSET:
            field_dict["cape"] = cape
        if lifted_index is not UNSET:
            field_dict["lifted_index"] = lifted_index
        if convective_inhibition is not UNSET:
            field_dict["convective_inhibition"] = convective_inhibition
        if freezing_level_height is not UNSET:
            field_dict["freezing_level_height"] = freezing_level_height
        if boundary_layer_height is not UNSET:
            field_dict["boundary_layer_height"] = boundary_layer_height
        if surface_temperature is not UNSET:
            field_dict["surface_temperature"] = surface_temperature
        if mass_density_8m is not UNSET:
            field_dict["mass_density_8m"] = mass_density_8m
        if snowfall_height is not UNSET:
            field_dict["snowfall_height"] = snowfall_height
        if convective_cloud_base is not UNSET:
            field_dict["convective_cloud_base"] = convective_cloud_base
        if convective_cloud_top is not UNSET:
            field_dict["convective_cloud_top"] = convective_cloud_top
        if updraft is not UNSET:
            field_dict["updraft"] = updraft
        if lightning_potential is not UNSET:
            field_dict["lightning_potential"] = lightning_potential
        if lightning_density is not UNSET:
            field_dict["lightning_density"] = lightning_density
        if snow_height is not UNSET:
            field_dict["snow_height"] = snow_height
        if roughness_length is not UNSET:
            field_dict["roughness_length"] = roughness_length
        if albedo is not UNSET:
            field_dict["albedo"] = albedo
        if k_index is not UNSET:
            field_dict["k_index"] = k_index
        if sea_level_height_msl is not UNSET:
            field_dict["sea_level_height_msl"] = sea_level_height_msl
        if sea_ice_thickness is not UNSET:
            field_dict["sea_ice_thickness"] = sea_ice_thickness
        if sea_surface_temperature is not UNSET:
            field_dict["sea_surface_temperature"] = sea_surface_temperature
        if ocean_current_velocity is not UNSET:
            field_dict["ocean_current_velocity"] = ocean_current_velocity
        if ocean_current_direction is not UNSET:
            field_dict["ocean_current_direction"] = ocean_current_direction
        if shortwave_radiation is not UNSET:
            field_dict["shortwave_radiation"] = shortwave_radiation
        if direct_radiation is not UNSET:
            field_dict["direct_radiation"] = direct_radiation
        if diffuse_radiation is not UNSET:
            field_dict["diffuse_radiation"] = diffuse_radiation
        if direct_normal_irradiance is not UNSET:
            field_dict["direct_normal_irradiance"] = direct_normal_irradiance
        if global_tilted_irradiance is not UNSET:
            field_dict["global_tilted_irradiance"] = global_tilted_irradiance
        if terrestrial_radiation is not UNSET:
            field_dict["terrestrial_radiation"] = terrestrial_radiation
        if shortwave_radiation_instant is not UNSET:
            field_dict["shortwave_radiation_instant"] = shortwave_radiation_instant
        if direct_radiation_instant is not UNSET:
            field_dict["direct_radiation_instant"] = direct_radiation_instant
        if diffuse_radiation_instant is not UNSET:
            field_dict["diffuse_radiation_instant"] = diffuse_radiation_instant
        if direct_normal_irradiance_instant is not UNSET:
            field_dict["direct_normal_irradiance_instant"] = direct_normal_irradiance_instant
        if global_tilted_irradiance_instant is not UNSET:
            field_dict["global_tilted_irradiance_instant"] = global_tilted_irradiance_instant
        if terrestrial_radiation_instant is not UNSET:
            field_dict["terrestrial_radiation_instant"] = terrestrial_radiation_instant
        if temperature_1000_h_pa is not UNSET:
            field_dict["temperature_1000hPa"] = temperature_1000_h_pa
        if temperature_950_h_pa is not UNSET:
            field_dict["temperature_950hPa"] = temperature_950_h_pa
        if temperature_925_h_pa is not UNSET:
            field_dict["temperature_925hPa"] = temperature_925_h_pa
        if temperature_900_h_pa is not UNSET:
            field_dict["temperature_900hPa"] = temperature_900_h_pa
        if temperature_850_h_pa is not UNSET:
            field_dict["temperature_850hPa"] = temperature_850_h_pa
        if temperature_800_h_pa is not UNSET:
            field_dict["temperature_800hPa"] = temperature_800_h_pa
        if temperature_750_h_pa is not UNSET:
            field_dict["temperature_750hPa"] = temperature_750_h_pa
        if temperature_700_h_pa is not UNSET:
            field_dict["temperature_700hPa"] = temperature_700_h_pa
        if temperature_650_h_pa is not UNSET:
            field_dict["temperature_650hPa"] = temperature_650_h_pa
        if temperature_600_h_pa is not UNSET:
            field_dict["temperature_600hPa"] = temperature_600_h_pa
        if temperature_550_h_pa is not UNSET:
            field_dict["temperature_550hPa"] = temperature_550_h_pa
        if temperature_500_h_pa is not UNSET:
            field_dict["temperature_500hPa"] = temperature_500_h_pa
        if temperature_450_h_pa is not UNSET:
            field_dict["temperature_450hPa"] = temperature_450_h_pa
        if temperature_400_h_pa is not UNSET:
            field_dict["temperature_400hPa"] = temperature_400_h_pa
        if temperature_350_h_pa is not UNSET:
            field_dict["temperature_350hPa"] = temperature_350_h_pa
        if temperature_300_h_pa is not UNSET:
            field_dict["temperature_300hPa"] = temperature_300_h_pa
        if temperature_275_h_pa is not UNSET:
            field_dict["temperature_275hPa"] = temperature_275_h_pa
        if temperature_250_h_pa is not UNSET:
            field_dict["temperature_250hPa"] = temperature_250_h_pa
        if temperature_225_h_pa is not UNSET:
            field_dict["temperature_225hPa"] = temperature_225_h_pa
        if temperature_200_h_pa is not UNSET:
            field_dict["temperature_200hPa"] = temperature_200_h_pa
        if temperature_175_h_pa is not UNSET:
            field_dict["temperature_175hPa"] = temperature_175_h_pa
        if temperature_150_h_pa is not UNSET:
            field_dict["temperature_150hPa"] = temperature_150_h_pa
        if temperature_125_h_pa is not UNSET:
            field_dict["temperature_125hPa"] = temperature_125_h_pa
        if temperature_100_h_pa is not UNSET:
            field_dict["temperature_100hPa"] = temperature_100_h_pa
        if temperature_50_h_pa is not UNSET:
            field_dict["temperature_50hPa"] = temperature_50_h_pa
        if temperature_10_h_pa is not UNSET:
            field_dict["temperature_10hPa"] = temperature_10_h_pa
        if dew_point_1000_h_pa is not UNSET:
            field_dict["dew_point_1000hPa"] = dew_point_1000_h_pa
        if dew_point_950_h_pa is not UNSET:
            field_dict["dew_point_950hPa"] = dew_point_950_h_pa
        if dew_point_925_h_pa is not UNSET:
            field_dict["dew_point_925hPa"] = dew_point_925_h_pa
        if dew_point_900_h_pa is not UNSET:
            field_dict["dew_point_900hPa"] = dew_point_900_h_pa
        if dew_point_850_h_pa is not UNSET:
            field_dict["dew_point_850hPa"] = dew_point_850_h_pa
        if dew_point_800_h_pa is not UNSET:
            field_dict["dew_point_800hPa"] = dew_point_800_h_pa
        if dew_point_750_h_pa is not UNSET:
            field_dict["dew_point_750hPa"] = dew_point_750_h_pa
        if dew_point_700_h_pa is not UNSET:
            field_dict["dew_point_700hPa"] = dew_point_700_h_pa
        if dew_point_650_h_pa is not UNSET:
            field_dict["dew_point_650hPa"] = dew_point_650_h_pa
        if dew_point_600_h_pa is not UNSET:
            field_dict["dew_point_600hPa"] = dew_point_600_h_pa
        if dew_point_550_h_pa is not UNSET:
            field_dict["dew_point_550hPa"] = dew_point_550_h_pa
        if dew_point_500_h_pa is not UNSET:
            field_dict["dew_point_500hPa"] = dew_point_500_h_pa
        if dew_point_450_h_pa is not UNSET:
            field_dict["dew_point_450hPa"] = dew_point_450_h_pa
        if dew_point_400_h_pa is not UNSET:
            field_dict["dew_point_400hPa"] = dew_point_400_h_pa
        if dew_point_350_h_pa is not UNSET:
            field_dict["dew_point_350hPa"] = dew_point_350_h_pa
        if dew_point_300_h_pa is not UNSET:
            field_dict["dew_point_300hPa"] = dew_point_300_h_pa
        if dew_point_275_h_pa is not UNSET:
            field_dict["dew_point_275hPa"] = dew_point_275_h_pa
        if dew_point_250_h_pa is not UNSET:
            field_dict["dew_point_250hPa"] = dew_point_250_h_pa
        if dew_point_225_h_pa is not UNSET:
            field_dict["dew_point_225hPa"] = dew_point_225_h_pa
        if dew_point_200_h_pa is not UNSET:
            field_dict["dew_point_200hPa"] = dew_point_200_h_pa
        if dew_point_175_h_pa is not UNSET:
            field_dict["dew_point_175hPa"] = dew_point_175_h_pa
        if dew_point_150_h_pa is not UNSET:
            field_dict["dew_point_150hPa"] = dew_point_150_h_pa
        if dew_point_125_h_pa is not UNSET:
            field_dict["dew_point_125hPa"] = dew_point_125_h_pa
        if dew_point_100_h_pa is not UNSET:
            field_dict["dew_point_100hPa"] = dew_point_100_h_pa
        if dew_point_50_h_pa is not UNSET:
            field_dict["dew_point_50hPa"] = dew_point_50_h_pa
        if dew_point_10_h_pa is not UNSET:
            field_dict["dew_point_10hPa"] = dew_point_10_h_pa
        if relative_humidity_1000_h_pa is not UNSET:
            field_dict["relative_humidity_1000hPa"] = relative_humidity_1000_h_pa
        if relative_humidity_950_h_pa is not UNSET:
            field_dict["relative_humidity_950hPa"] = relative_humidity_950_h_pa
        if relative_humidity_925_h_pa is not UNSET:
            field_dict["relative_humidity_925hPa"] = relative_humidity_925_h_pa
        if relative_humidity_900_h_pa is not UNSET:
            field_dict["relative_humidity_900hPa"] = relative_humidity_900_h_pa
        if relative_humidity_850_h_pa is not UNSET:
            field_dict["relative_humidity_850hPa"] = relative_humidity_850_h_pa
        if relative_humidity_800_h_pa is not UNSET:
            field_dict["relative_humidity_800hPa"] = relative_humidity_800_h_pa
        if relative_humidity_750_h_pa is not UNSET:
            field_dict["relative_humidity_750hPa"] = relative_humidity_750_h_pa
        if relative_humidity_700_h_pa is not UNSET:
            field_dict["relative_humidity_700hPa"] = relative_humidity_700_h_pa
        if relative_humidity_650_h_pa is not UNSET:
            field_dict["relative_humidity_650hPa"] = relative_humidity_650_h_pa
        if relative_humidity_600_h_pa is not UNSET:
            field_dict["relative_humidity_600hPa"] = relative_humidity_600_h_pa
        if relative_humidity_550_h_pa is not UNSET:
            field_dict["relative_humidity_550hPa"] = relative_humidity_550_h_pa
        if relative_humidity_500_h_pa is not UNSET:
            field_dict["relative_humidity_500hPa"] = relative_humidity_500_h_pa
        if relative_humidity_450_h_pa is not UNSET:
            field_dict["relative_humidity_450hPa"] = relative_humidity_450_h_pa
        if relative_humidity_400_h_pa is not UNSET:
            field_dict["relative_humidity_400hPa"] = relative_humidity_400_h_pa
        if relative_humidity_350_h_pa is not UNSET:
            field_dict["relative_humidity_350hPa"] = relative_humidity_350_h_pa
        if relative_humidity_300_h_pa is not UNSET:
            field_dict["relative_humidity_300hPa"] = relative_humidity_300_h_pa
        if relative_humidity_275_h_pa is not UNSET:
            field_dict["relative_humidity_275hPa"] = relative_humidity_275_h_pa
        if relative_humidity_250_h_pa is not UNSET:
            field_dict["relative_humidity_250hPa"] = relative_humidity_250_h_pa
        if relative_humidity_225_h_pa is not UNSET:
            field_dict["relative_humidity_225hPa"] = relative_humidity_225_h_pa
        if relative_humidity_200_h_pa is not UNSET:
            field_dict["relative_humidity_200hPa"] = relative_humidity_200_h_pa
        if relative_humidity_175_h_pa is not UNSET:
            field_dict["relative_humidity_175hPa"] = relative_humidity_175_h_pa
        if relative_humidity_150_h_pa is not UNSET:
            field_dict["relative_humidity_150hPa"] = relative_humidity_150_h_pa
        if relative_humidity_125_h_pa is not UNSET:
            field_dict["relative_humidity_125hPa"] = relative_humidity_125_h_pa
        if relative_humidity_100_h_pa is not UNSET:
            field_dict["relative_humidity_100hPa"] = relative_humidity_100_h_pa
        if relative_humidity_50_h_pa is not UNSET:
            field_dict["relative_humidity_50hPa"] = relative_humidity_50_h_pa
        if relative_humidity_10_h_pa is not UNSET:
            field_dict["relative_humidity_10hPa"] = relative_humidity_10_h_pa
        if cloud_cover_1000_h_pa is not UNSET:
            field_dict["cloud_cover_1000hPa"] = cloud_cover_1000_h_pa
        if cloud_cover_950_h_pa is not UNSET:
            field_dict["cloud_cover_950hPa"] = cloud_cover_950_h_pa
        if cloud_cover_925_h_pa is not UNSET:
            field_dict["cloud_cover_925hPa"] = cloud_cover_925_h_pa
        if cloud_cover_900_h_pa is not UNSET:
            field_dict["cloud_cover_900hPa"] = cloud_cover_900_h_pa
        if cloud_cover_850_h_pa is not UNSET:
            field_dict["cloud_cover_850hPa"] = cloud_cover_850_h_pa
        if cloud_cover_800_h_pa is not UNSET:
            field_dict["cloud_cover_800hPa"] = cloud_cover_800_h_pa
        if cloud_cover_750_h_pa is not UNSET:
            field_dict["cloud_cover_750hPa"] = cloud_cover_750_h_pa
        if cloud_cover_700_h_pa is not UNSET:
            field_dict["cloud_cover_700hPa"] = cloud_cover_700_h_pa
        if cloud_cover_650_h_pa is not UNSET:
            field_dict["cloud_cover_650hPa"] = cloud_cover_650_h_pa
        if cloud_cover_600_h_pa is not UNSET:
            field_dict["cloud_cover_600hPa"] = cloud_cover_600_h_pa
        if cloud_cover_550_h_pa is not UNSET:
            field_dict["cloud_cover_550hPa"] = cloud_cover_550_h_pa
        if cloud_cover_500_h_pa is not UNSET:
            field_dict["cloud_cover_500hPa"] = cloud_cover_500_h_pa
        if cloud_cover_450_h_pa is not UNSET:
            field_dict["cloud_cover_450hPa"] = cloud_cover_450_h_pa
        if cloud_cover_400_h_pa is not UNSET:
            field_dict["cloud_cover_400hPa"] = cloud_cover_400_h_pa
        if cloud_cover_350_h_pa is not UNSET:
            field_dict["cloud_cover_350hPa"] = cloud_cover_350_h_pa
        if cloud_cover_300_h_pa is not UNSET:
            field_dict["cloud_cover_300hPa"] = cloud_cover_300_h_pa
        if cloud_cover_275_h_pa is not UNSET:
            field_dict["cloud_cover_275hPa"] = cloud_cover_275_h_pa
        if cloud_cover_250_h_pa is not UNSET:
            field_dict["cloud_cover_250hPa"] = cloud_cover_250_h_pa
        if cloud_cover_225_h_pa is not UNSET:
            field_dict["cloud_cover_225hPa"] = cloud_cover_225_h_pa
        if cloud_cover_200_h_pa is not UNSET:
            field_dict["cloud_cover_200hPa"] = cloud_cover_200_h_pa
        if cloud_cover_175_h_pa is not UNSET:
            field_dict["cloud_cover_175hPa"] = cloud_cover_175_h_pa
        if cloud_cover_150_h_pa is not UNSET:
            field_dict["cloud_cover_150hPa"] = cloud_cover_150_h_pa
        if cloud_cover_125_h_pa is not UNSET:
            field_dict["cloud_cover_125hPa"] = cloud_cover_125_h_pa
        if cloud_cover_100_h_pa is not UNSET:
            field_dict["cloud_cover_100hPa"] = cloud_cover_100_h_pa
        if cloud_cover_50_h_pa is not UNSET:
            field_dict["cloud_cover_50hPa"] = cloud_cover_50_h_pa
        if cloud_cover_10_h_pa is not UNSET:
            field_dict["cloud_cover_10hPa"] = cloud_cover_10_h_pa
        if wind_speed_1000_h_pa is not UNSET:
            field_dict["wind_speed_1000hPa"] = wind_speed_1000_h_pa
        if wind_speed_950_h_pa is not UNSET:
            field_dict["wind_speed_950hPa"] = wind_speed_950_h_pa
        if wind_speed_925_h_pa is not UNSET:
            field_dict["wind_speed_925hPa"] = wind_speed_925_h_pa
        if wind_speed_900_h_pa is not UNSET:
            field_dict["wind_speed_900hPa"] = wind_speed_900_h_pa
        if wind_speed_850_h_pa is not UNSET:
            field_dict["wind_speed_850hPa"] = wind_speed_850_h_pa
        if wind_speed_800_h_pa is not UNSET:
            field_dict["wind_speed_800hPa"] = wind_speed_800_h_pa
        if wind_speed_750_h_pa is not UNSET:
            field_dict["wind_speed_750hPa"] = wind_speed_750_h_pa
        if wind_speed_700_h_pa is not UNSET:
            field_dict["wind_speed_700hPa"] = wind_speed_700_h_pa
        if wind_speed_650_h_pa is not UNSET:
            field_dict["wind_speed_650hPa"] = wind_speed_650_h_pa
        if wind_speed_600_h_pa is not UNSET:
            field_dict["wind_speed_600hPa"] = wind_speed_600_h_pa
        if wind_speed_550_h_pa is not UNSET:
            field_dict["wind_speed_550hPa"] = wind_speed_550_h_pa
        if wind_speed_500_h_pa is not UNSET:
            field_dict["wind_speed_500hPa"] = wind_speed_500_h_pa
        if wind_speed_450_h_pa is not UNSET:
            field_dict["wind_speed_450hPa"] = wind_speed_450_h_pa
        if wind_speed_400_h_pa is not UNSET:
            field_dict["wind_speed_400hPa"] = wind_speed_400_h_pa
        if wind_speed_350_h_pa is not UNSET:
            field_dict["wind_speed_350hPa"] = wind_speed_350_h_pa
        if wind_speed_300_h_pa is not UNSET:
            field_dict["wind_speed_300hPa"] = wind_speed_300_h_pa
        if wind_speed_275_h_pa is not UNSET:
            field_dict["wind_speed_275hPa"] = wind_speed_275_h_pa
        if wind_speed_250_h_pa is not UNSET:
            field_dict["wind_speed_250hPa"] = wind_speed_250_h_pa
        if wind_speed_225_h_pa is not UNSET:
            field_dict["wind_speed_225hPa"] = wind_speed_225_h_pa
        if wind_speed_200_h_pa is not UNSET:
            field_dict["wind_speed_200hPa"] = wind_speed_200_h_pa
        if wind_speed_175_h_pa is not UNSET:
            field_dict["wind_speed_175hPa"] = wind_speed_175_h_pa
        if wind_speed_150_h_pa is not UNSET:
            field_dict["wind_speed_150hPa"] = wind_speed_150_h_pa
        if wind_speed_125_h_pa is not UNSET:
            field_dict["wind_speed_125hPa"] = wind_speed_125_h_pa
        if wind_speed_100_h_pa is not UNSET:
            field_dict["wind_speed_100hPa"] = wind_speed_100_h_pa
        if wind_speed_50_h_pa is not UNSET:
            field_dict["wind_speed_50hPa"] = wind_speed_50_h_pa
        if wind_speed_10_h_pa is not UNSET:
            field_dict["wind_speed_10hPa"] = wind_speed_10_h_pa
        if wind_direction_1000_h_pa is not UNSET:
            field_dict["wind_direction_1000hPa"] = wind_direction_1000_h_pa
        if wind_direction_950_h_pa is not UNSET:
            field_dict["wind_direction_950hPa"] = wind_direction_950_h_pa
        if wind_direction_925_h_pa is not UNSET:
            field_dict["wind_direction_925hPa"] = wind_direction_925_h_pa
        if wind_direction_900_h_pa is not UNSET:
            field_dict["wind_direction_900hPa"] = wind_direction_900_h_pa
        if wind_direction_850_h_pa is not UNSET:
            field_dict["wind_direction_850hPa"] = wind_direction_850_h_pa
        if wind_direction_800_h_pa is not UNSET:
            field_dict["wind_direction_800hPa"] = wind_direction_800_h_pa
        if wind_direction_750_h_pa is not UNSET:
            field_dict["wind_direction_750hPa"] = wind_direction_750_h_pa
        if wind_direction_700_h_pa is not UNSET:
            field_dict["wind_direction_700hPa"] = wind_direction_700_h_pa
        if wind_direction_650_h_pa is not UNSET:
            field_dict["wind_direction_650hPa"] = wind_direction_650_h_pa
        if wind_direction_600_h_pa is not UNSET:
            field_dict["wind_direction_600hPa"] = wind_direction_600_h_pa
        if wind_direction_550_h_pa is not UNSET:
            field_dict["wind_direction_550hPa"] = wind_direction_550_h_pa
        if wind_direction_500_h_pa is not UNSET:
            field_dict["wind_direction_500hPa"] = wind_direction_500_h_pa
        if wind_direction_450_h_pa is not UNSET:
            field_dict["wind_direction_450hPa"] = wind_direction_450_h_pa
        if wind_direction_400_h_pa is not UNSET:
            field_dict["wind_direction_400hPa"] = wind_direction_400_h_pa
        if wind_direction_350_h_pa is not UNSET:
            field_dict["wind_direction_350hPa"] = wind_direction_350_h_pa
        if wind_direction_300_h_pa is not UNSET:
            field_dict["wind_direction_300hPa"] = wind_direction_300_h_pa
        if wind_direction_275_h_pa is not UNSET:
            field_dict["wind_direction_275hPa"] = wind_direction_275_h_pa
        if wind_direction_250_h_pa is not UNSET:
            field_dict["wind_direction_250hPa"] = wind_direction_250_h_pa
        if wind_direction_225_h_pa is not UNSET:
            field_dict["wind_direction_225hPa"] = wind_direction_225_h_pa
        if wind_direction_200_h_pa is not UNSET:
            field_dict["wind_direction_200hPa"] = wind_direction_200_h_pa
        if wind_direction_175_h_pa is not UNSET:
            field_dict["wind_direction_175hPa"] = wind_direction_175_h_pa
        if wind_direction_150_h_pa is not UNSET:
            field_dict["wind_direction_150hPa"] = wind_direction_150_h_pa
        if wind_direction_125_h_pa is not UNSET:
            field_dict["wind_direction_125hPa"] = wind_direction_125_h_pa
        if wind_direction_100_h_pa is not UNSET:
            field_dict["wind_direction_100hPa"] = wind_direction_100_h_pa
        if wind_direction_50_h_pa is not UNSET:
            field_dict["wind_direction_50hPa"] = wind_direction_50_h_pa
        if wind_direction_10_h_pa is not UNSET:
            field_dict["wind_direction_10hPa"] = wind_direction_10_h_pa
        if vertical_velocity_1000_h_pa is not UNSET:
            field_dict["vertical_velocity_1000hPa"] = vertical_velocity_1000_h_pa
        if vertical_velocity_950_h_pa is not UNSET:
            field_dict["vertical_velocity_950hPa"] = vertical_velocity_950_h_pa
        if vertical_velocity_925_h_pa is not UNSET:
            field_dict["vertical_velocity_925hPa"] = vertical_velocity_925_h_pa
        if vertical_velocity_900_h_pa is not UNSET:
            field_dict["vertical_velocity_900hPa"] = vertical_velocity_900_h_pa
        if vertical_velocity_850_h_pa is not UNSET:
            field_dict["vertical_velocity_850hPa"] = vertical_velocity_850_h_pa
        if vertical_velocity_800_h_pa is not UNSET:
            field_dict["vertical_velocity_800hPa"] = vertical_velocity_800_h_pa
        if vertical_velocity_750_h_pa is not UNSET:
            field_dict["vertical_velocity_750hPa"] = vertical_velocity_750_h_pa
        if vertical_velocity_700_h_pa is not UNSET:
            field_dict["vertical_velocity_700hPa"] = vertical_velocity_700_h_pa
        if vertical_velocity_650_h_pa is not UNSET:
            field_dict["vertical_velocity_650hPa"] = vertical_velocity_650_h_pa
        if vertical_velocity_600_h_pa is not UNSET:
            field_dict["vertical_velocity_600hPa"] = vertical_velocity_600_h_pa
        if vertical_velocity_550_h_pa is not UNSET:
            field_dict["vertical_velocity_550hPa"] = vertical_velocity_550_h_pa
        if vertical_velocity_500_h_pa is not UNSET:
            field_dict["vertical_velocity_500hPa"] = vertical_velocity_500_h_pa
        if vertical_velocity_450_h_pa is not UNSET:
            field_dict["vertical_velocity_450hPa"] = vertical_velocity_450_h_pa
        if vertical_velocity_400_h_pa is not UNSET:
            field_dict["vertical_velocity_400hPa"] = vertical_velocity_400_h_pa
        if vertical_velocity_350_h_pa is not UNSET:
            field_dict["vertical_velocity_350hPa"] = vertical_velocity_350_h_pa
        if vertical_velocity_300_h_pa is not UNSET:
            field_dict["vertical_velocity_300hPa"] = vertical_velocity_300_h_pa
        if vertical_velocity_275_h_pa is not UNSET:
            field_dict["vertical_velocity_275hPa"] = vertical_velocity_275_h_pa
        if vertical_velocity_250_h_pa is not UNSET:
            field_dict["vertical_velocity_250hPa"] = vertical_velocity_250_h_pa
        if vertical_velocity_225_h_pa is not UNSET:
            field_dict["vertical_velocity_225hPa"] = vertical_velocity_225_h_pa
        if vertical_velocity_200_h_pa is not UNSET:
            field_dict["vertical_velocity_200hPa"] = vertical_velocity_200_h_pa
        if vertical_velocity_175_h_pa is not UNSET:
            field_dict["vertical_velocity_175hPa"] = vertical_velocity_175_h_pa
        if vertical_velocity_150_h_pa is not UNSET:
            field_dict["vertical_velocity_150hPa"] = vertical_velocity_150_h_pa
        if vertical_velocity_125_h_pa is not UNSET:
            field_dict["vertical_velocity_125hPa"] = vertical_velocity_125_h_pa
        if vertical_velocity_100_h_pa is not UNSET:
            field_dict["vertical_velocity_100hPa"] = vertical_velocity_100_h_pa
        if vertical_velocity_50_h_pa is not UNSET:
            field_dict["vertical_velocity_50hPa"] = vertical_velocity_50_h_pa
        if vertical_velocity_10_h_pa is not UNSET:
            field_dict["vertical_velocity_10hPa"] = vertical_velocity_10_h_pa
        if geopotential_height_1000_h_pa is not UNSET:
            field_dict["geopotential_height_1000hPa"] = geopotential_height_1000_h_pa
        if geopotential_height_950_h_pa is not UNSET:
            field_dict["geopotential_height_950hPa"] = geopotential_height_950_h_pa
        if geopotential_height_925_h_pa is not UNSET:
            field_dict["geopotential_height_925hPa"] = geopotential_height_925_h_pa
        if geopotential_height_900_h_pa is not UNSET:
            field_dict["geopotential_height_900hPa"] = geopotential_height_900_h_pa
        if geopotential_height_850_h_pa is not UNSET:
            field_dict["geopotential_height_850hPa"] = geopotential_height_850_h_pa
        if geopotential_height_800_h_pa is not UNSET:
            field_dict["geopotential_height_800hPa"] = geopotential_height_800_h_pa
        if geopotential_height_750_h_pa is not UNSET:
            field_dict["geopotential_height_750hPa"] = geopotential_height_750_h_pa
        if geopotential_height_700_h_pa is not UNSET:
            field_dict["geopotential_height_700hPa"] = geopotential_height_700_h_pa
        if geopotential_height_650_h_pa is not UNSET:
            field_dict["geopotential_height_650hPa"] = geopotential_height_650_h_pa
        if geopotential_height_600_h_pa is not UNSET:
            field_dict["geopotential_height_600hPa"] = geopotential_height_600_h_pa
        if geopotential_height_550_h_pa is not UNSET:
            field_dict["geopotential_height_550hPa"] = geopotential_height_550_h_pa
        if geopotential_height_500_h_pa is not UNSET:
            field_dict["geopotential_height_500hPa"] = geopotential_height_500_h_pa
        if geopotential_height_450_h_pa is not UNSET:
            field_dict["geopotential_height_450hPa"] = geopotential_height_450_h_pa
        if geopotential_height_400_h_pa is not UNSET:
            field_dict["geopotential_height_400hPa"] = geopotential_height_400_h_pa
        if geopotential_height_350_h_pa is not UNSET:
            field_dict["geopotential_height_350hPa"] = geopotential_height_350_h_pa
        if geopotential_height_300_h_pa is not UNSET:
            field_dict["geopotential_height_300hPa"] = geopotential_height_300_h_pa
        if geopotential_height_275_h_pa is not UNSET:
            field_dict["geopotential_height_275hPa"] = geopotential_height_275_h_pa
        if geopotential_height_250_h_pa is not UNSET:
            field_dict["geopotential_height_250hPa"] = geopotential_height_250_h_pa
        if geopotential_height_225_h_pa is not UNSET:
            field_dict["geopotential_height_225hPa"] = geopotential_height_225_h_pa
        if geopotential_height_200_h_pa is not UNSET:
            field_dict["geopotential_height_200hPa"] = geopotential_height_200_h_pa
        if geopotential_height_175_h_pa is not UNSET:
            field_dict["geopotential_height_175hPa"] = geopotential_height_175_h_pa
        if geopotential_height_150_h_pa is not UNSET:
            field_dict["geopotential_height_150hPa"] = geopotential_height_150_h_pa
        if geopotential_height_125_h_pa is not UNSET:
            field_dict["geopotential_height_125hPa"] = geopotential_height_125_h_pa
        if geopotential_height_100_h_pa is not UNSET:
            field_dict["geopotential_height_100hPa"] = geopotential_height_100_h_pa
        if geopotential_height_50_h_pa is not UNSET:
            field_dict["geopotential_height_50hPa"] = geopotential_height_50_h_pa
        if geopotential_height_10_h_pa is not UNSET:
            field_dict["geopotential_height_10hPa"] = geopotential_height_10_h_pa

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

        temperature_2m_min = cast(list[float], d.pop("temperature_2m_min", UNSET))

        temperature_2m_max = cast(list[float], d.pop("temperature_2m_max", UNSET))

        relative_humidity_2m = cast(list[float], d.pop("relative_humidity_2m", UNSET))

        dew_point_2m = cast(list[float], d.pop("dew_point_2m", UNSET))

        apparent_temperature = cast(list[float], d.pop("apparent_temperature", UNSET))

        precipitation_probability = cast(list[float], d.pop("precipitation_probability", UNSET))

        precipitation = cast(list[float], d.pop("precipitation", UNSET))

        rain = cast(list[float], d.pop("rain", UNSET))

        showers = cast(list[float], d.pop("showers", UNSET))

        snowfall = cast(list[float], d.pop("snowfall", UNSET))

        snow_depth = cast(list[float], d.pop("snow_depth", UNSET))

        snowfall_water_equivalent = cast(list[float], d.pop("snowfall_water_equivalent", UNSET))

        snow_depth_water_equivalent = cast(list[float], d.pop("snow_depth_water_equivalent", UNSET))

        weather_code = cast(list[int], d.pop("weather_code", UNSET))

        pressure_msl = cast(list[float], d.pop("pressure_msl", UNSET))

        surface_pressure = cast(list[float], d.pop("surface_pressure", UNSET))

        cloud_cover = cast(list[float], d.pop("cloud_cover", UNSET))

        cloud_cover_low = cast(list[float], d.pop("cloud_cover_low", UNSET))

        cloud_cover_mid = cast(list[float], d.pop("cloud_cover_mid", UNSET))

        cloud_cover_high = cast(list[float], d.pop("cloud_cover_high", UNSET))

        visibility = cast(list[float], d.pop("visibility", UNSET))

        evapotranspiration = cast(list[float], d.pop("evapotranspiration", UNSET))

        et0_fao_evapotranspiration = cast(list[float], d.pop("et0_fao_evapotranspiration", UNSET))

        vapour_pressure_deficit = cast(list[float], d.pop("vapour_pressure_deficit", UNSET))

        runoff = cast(list[float], d.pop("runoff", UNSET))

        precipitation_type = cast(list[int], d.pop("precipitation_type", UNSET))

        rain_probability = cast(list[float], d.pop("rain_probability", UNSET))

        snowfall_probability = cast(list[float], d.pop("snowfall_probability", UNSET))

        freezing_rain_probability = cast(list[float], d.pop("freezing_rain_probability", UNSET))

        ice_pellets_probability = cast(list[float], d.pop("ice_pellets_probability", UNSET))

        thunderstorm_probability = cast(list[float], d.pop("thunderstorm_probability", UNSET))

        wind_speed_10m = cast(list[float], d.pop("wind_speed_10m", UNSET))

        wind_speed_20m = cast(list[float], d.pop("wind_speed_20m", UNSET))

        wind_speed_30m = cast(list[float], d.pop("wind_speed_30m", UNSET))

        wind_speed_40m = cast(list[float], d.pop("wind_speed_40m", UNSET))

        wind_speed_50m = cast(list[float], d.pop("wind_speed_50m", UNSET))

        wind_speed_70m = cast(list[float], d.pop("wind_speed_70m", UNSET))

        wind_speed_80m = cast(list[float], d.pop("wind_speed_80m", UNSET))

        wind_speed_100m = cast(list[float], d.pop("wind_speed_100m", UNSET))

        wind_speed_120m = cast(list[float], d.pop("wind_speed_120m", UNSET))

        wind_speed_140m = cast(list[float], d.pop("wind_speed_140m", UNSET))

        wind_speed_150m = cast(list[float], d.pop("wind_speed_150m", UNSET))

        wind_speed_160m = cast(list[float], d.pop("wind_speed_160m", UNSET))

        wind_speed_180m = cast(list[float], d.pop("wind_speed_180m", UNSET))

        wind_speed_200m = cast(list[float], d.pop("wind_speed_200m", UNSET))

        wind_direction_10m = cast(list[float], d.pop("wind_direction_10m", UNSET))

        wind_direction_20m = cast(list[float], d.pop("wind_direction_20m", UNSET))

        wind_direction_30m = cast(list[float], d.pop("wind_direction_30m", UNSET))

        wind_direction_40m = cast(list[float], d.pop("wind_direction_40m", UNSET))

        wind_direction_50m = cast(list[float], d.pop("wind_direction_50m", UNSET))

        wind_direction_70m = cast(list[float], d.pop("wind_direction_70m", UNSET))

        wind_direction_80m = cast(list[float], d.pop("wind_direction_80m", UNSET))

        wind_direction_100m = cast(list[float], d.pop("wind_direction_100m", UNSET))

        wind_direction_120m = cast(list[float], d.pop("wind_direction_120m", UNSET))

        wind_direction_140m = cast(list[float], d.pop("wind_direction_140m", UNSET))

        wind_direction_150m = cast(list[float], d.pop("wind_direction_150m", UNSET))

        wind_direction_160m = cast(list[float], d.pop("wind_direction_160m", UNSET))

        wind_direction_180m = cast(list[float], d.pop("wind_direction_180m", UNSET))

        wind_direction_200m = cast(list[float], d.pop("wind_direction_200m", UNSET))

        wind_gusts_10m = cast(list[float], d.pop("wind_gusts_10m", UNSET))

        temperature_20m = cast(list[float], d.pop("temperature_20m", UNSET))

        temperature_40m = cast(list[float], d.pop("temperature_40m", UNSET))

        temperature_50m = cast(list[float], d.pop("temperature_50m", UNSET))

        temperature_80m = cast(list[float], d.pop("temperature_80m", UNSET))

        temperature_100m = cast(list[float], d.pop("temperature_100m", UNSET))

        temperature_120m = cast(list[float], d.pop("temperature_120m", UNSET))

        temperature_150m = cast(list[float], d.pop("temperature_150m", UNSET))

        temperature_180m = cast(list[float], d.pop("temperature_180m", UNSET))

        temperature_200m = cast(list[float], d.pop("temperature_200m", UNSET))

        soil_temperature_0cm = cast(list[float], d.pop("soil_temperature_0cm", UNSET))

        soil_temperature_6cm = cast(list[float], d.pop("soil_temperature_6cm", UNSET))

        soil_temperature_18cm = cast(list[float], d.pop("soil_temperature_18cm", UNSET))

        soil_temperature_54cm = cast(list[float], d.pop("soil_temperature_54cm", UNSET))

        soil_temperature_162cm = cast(list[float], d.pop("soil_temperature_162cm", UNSET))

        soil_temperature_486cm = cast(list[float], d.pop("soil_temperature_486cm", UNSET))

        soil_temperature_1458cm = cast(list[float], d.pop("soil_temperature_1458cm", UNSET))

        soil_temperature_0_to_7cm = cast(list[float], d.pop("soil_temperature_0_to_7cm", UNSET))

        soil_temperature_7_to_28cm = cast(list[float], d.pop("soil_temperature_7_to_28cm", UNSET))

        soil_temperature_28_to_100cm = cast(list[float], d.pop("soil_temperature_28_to_100cm", UNSET))

        soil_temperature_100_to_255cm = cast(list[float], d.pop("soil_temperature_100_to_255cm", UNSET))

        soil_temperature_0_to_10cm = cast(list[float], d.pop("soil_temperature_0_to_10cm", UNSET))

        soil_temperature_10_to_40cm = cast(list[float], d.pop("soil_temperature_10_to_40cm", UNSET))

        soil_temperature_40_to_100cm = cast(list[float], d.pop("soil_temperature_40_to_100cm", UNSET))

        soil_temperature_100_to_200cm = cast(list[float], d.pop("soil_temperature_100_to_200cm", UNSET))

        soil_temperature_10_to_35cm = cast(list[float], d.pop("soil_temperature_10_to_35cm", UNSET))

        soil_temperature_35_to_100cm = cast(list[float], d.pop("soil_temperature_35_to_100cm", UNSET))

        soil_temperature_100_to_300cm = cast(list[float], d.pop("soil_temperature_100_to_300cm", UNSET))

        soil_moisture_0_to_1cm = cast(list[float], d.pop("soil_moisture_0_to_1cm", UNSET))

        soil_moisture_1_to_3cm = cast(list[float], d.pop("soil_moisture_1_to_3cm", UNSET))

        soil_moisture_3_to_9cm = cast(list[float], d.pop("soil_moisture_3_to_9cm", UNSET))

        soil_moisture_9_to_27cm = cast(list[float], d.pop("soil_moisture_9_to_27cm", UNSET))

        soil_moisture_27_to_81cm = cast(list[float], d.pop("soil_moisture_27_to_81cm", UNSET))

        soil_moisture_81_to_243cm = cast(list[float], d.pop("soil_moisture_81_to_243cm", UNSET))

        soil_moisture_243_to_729cm = cast(list[float], d.pop("soil_moisture_243_to_729cm", UNSET))

        soil_moisture_729_to_2187cm = cast(list[float], d.pop("soil_moisture_729_to_2187cm", UNSET))

        soil_moisture_0_to_7cm = cast(list[float], d.pop("soil_moisture_0_to_7cm", UNSET))

        soil_moisture_7_to_28cm = cast(list[float], d.pop("soil_moisture_7_to_28cm", UNSET))

        soil_moisture_28_to_100cm = cast(list[float], d.pop("soil_moisture_28_to_100cm", UNSET))

        soil_moisture_100_to_255cm = cast(list[float], d.pop("soil_moisture_100_to_255cm", UNSET))

        soil_moisture_0_to_10cm = cast(list[float], d.pop("soil_moisture_0_to_10cm", UNSET))

        soil_moisture_10_to_40cm = cast(list[float], d.pop("soil_moisture_10_to_40cm", UNSET))

        soil_moisture_40_to_100cm = cast(list[float], d.pop("soil_moisture_40_to_100cm", UNSET))

        soil_moisture_100_to_200cm = cast(list[float], d.pop("soil_moisture_100_to_200cm", UNSET))

        soil_moisture_10_to_35cm = cast(list[float], d.pop("soil_moisture_10_to_35cm", UNSET))

        soil_moisture_35_to_100cm = cast(list[float], d.pop("soil_moisture_35_to_100cm", UNSET))

        soil_moisture_100_to_300cm = cast(list[float], d.pop("soil_moisture_100_to_300cm", UNSET))

        uv_index = cast(list[float], d.pop("uv_index", UNSET))

        uv_index_clear_sky = cast(list[float], d.pop("uv_index_clear_sky", UNSET))

        is_day = cast(list[int], d.pop("is_day", UNSET))

        sunshine_duration = cast(list[float], d.pop("sunshine_duration", UNSET))

        wet_bulb_temperature_2m = cast(list[float], d.pop("wet_bulb_temperature_2m", UNSET))

        total_column_integrated_water_vapour = cast(list[float], d.pop("total_column_integrated_water_vapour", UNSET))

        cape = cast(list[float], d.pop("cape", UNSET))

        lifted_index = cast(list[float], d.pop("lifted_index", UNSET))

        convective_inhibition = cast(list[float], d.pop("convective_inhibition", UNSET))

        freezing_level_height = cast(list[float], d.pop("freezing_level_height", UNSET))

        boundary_layer_height = cast(list[float], d.pop("boundary_layer_height", UNSET))

        surface_temperature = cast(list[float], d.pop("surface_temperature", UNSET))

        mass_density_8m = cast(list[float], d.pop("mass_density_8m", UNSET))

        snowfall_height = cast(list[float], d.pop("snowfall_height", UNSET))

        convective_cloud_base = cast(list[float], d.pop("convective_cloud_base", UNSET))

        convective_cloud_top = cast(list[float], d.pop("convective_cloud_top", UNSET))

        updraft = cast(list[float], d.pop("updraft", UNSET))

        lightning_potential = cast(list[float], d.pop("lightning_potential", UNSET))

        lightning_density = cast(list[float], d.pop("lightning_density", UNSET))

        snow_height = cast(list[float], d.pop("snow_height", UNSET))

        roughness_length = cast(list[float], d.pop("roughness_length", UNSET))

        albedo = cast(list[float], d.pop("albedo", UNSET))

        k_index = cast(list[float], d.pop("k_index", UNSET))

        sea_level_height_msl = cast(list[float], d.pop("sea_level_height_msl", UNSET))

        sea_ice_thickness = cast(list[float], d.pop("sea_ice_thickness", UNSET))

        sea_surface_temperature = cast(list[float], d.pop("sea_surface_temperature", UNSET))

        ocean_current_velocity = cast(list[float], d.pop("ocean_current_velocity", UNSET))

        ocean_current_direction = cast(list[float], d.pop("ocean_current_direction", UNSET))

        shortwave_radiation = cast(list[float], d.pop("shortwave_radiation", UNSET))

        direct_radiation = cast(list[float], d.pop("direct_radiation", UNSET))

        diffuse_radiation = cast(list[float], d.pop("diffuse_radiation", UNSET))

        direct_normal_irradiance = cast(list[float], d.pop("direct_normal_irradiance", UNSET))

        global_tilted_irradiance = cast(list[float], d.pop("global_tilted_irradiance", UNSET))

        terrestrial_radiation = cast(list[float], d.pop("terrestrial_radiation", UNSET))

        shortwave_radiation_instant = cast(list[float], d.pop("shortwave_radiation_instant", UNSET))

        direct_radiation_instant = cast(list[float], d.pop("direct_radiation_instant", UNSET))

        diffuse_radiation_instant = cast(list[float], d.pop("diffuse_radiation_instant", UNSET))

        direct_normal_irradiance_instant = cast(list[float], d.pop("direct_normal_irradiance_instant", UNSET))

        global_tilted_irradiance_instant = cast(list[float], d.pop("global_tilted_irradiance_instant", UNSET))

        terrestrial_radiation_instant = cast(list[float], d.pop("terrestrial_radiation_instant", UNSET))

        temperature_1000_h_pa = cast(list[float], d.pop("temperature_1000hPa", UNSET))

        temperature_950_h_pa = cast(list[float], d.pop("temperature_950hPa", UNSET))

        temperature_925_h_pa = cast(list[float], d.pop("temperature_925hPa", UNSET))

        temperature_900_h_pa = cast(list[float], d.pop("temperature_900hPa", UNSET))

        temperature_850_h_pa = cast(list[float], d.pop("temperature_850hPa", UNSET))

        temperature_800_h_pa = cast(list[float], d.pop("temperature_800hPa", UNSET))

        temperature_750_h_pa = cast(list[float], d.pop("temperature_750hPa", UNSET))

        temperature_700_h_pa = cast(list[float], d.pop("temperature_700hPa", UNSET))

        temperature_650_h_pa = cast(list[float], d.pop("temperature_650hPa", UNSET))

        temperature_600_h_pa = cast(list[float], d.pop("temperature_600hPa", UNSET))

        temperature_550_h_pa = cast(list[float], d.pop("temperature_550hPa", UNSET))

        temperature_500_h_pa = cast(list[float], d.pop("temperature_500hPa", UNSET))

        temperature_450_h_pa = cast(list[float], d.pop("temperature_450hPa", UNSET))

        temperature_400_h_pa = cast(list[float], d.pop("temperature_400hPa", UNSET))

        temperature_350_h_pa = cast(list[float], d.pop("temperature_350hPa", UNSET))

        temperature_300_h_pa = cast(list[float], d.pop("temperature_300hPa", UNSET))

        temperature_275_h_pa = cast(list[float], d.pop("temperature_275hPa", UNSET))

        temperature_250_h_pa = cast(list[float], d.pop("temperature_250hPa", UNSET))

        temperature_225_h_pa = cast(list[float], d.pop("temperature_225hPa", UNSET))

        temperature_200_h_pa = cast(list[float], d.pop("temperature_200hPa", UNSET))

        temperature_175_h_pa = cast(list[float], d.pop("temperature_175hPa", UNSET))

        temperature_150_h_pa = cast(list[float], d.pop("temperature_150hPa", UNSET))

        temperature_125_h_pa = cast(list[float], d.pop("temperature_125hPa", UNSET))

        temperature_100_h_pa = cast(list[float], d.pop("temperature_100hPa", UNSET))

        temperature_50_h_pa = cast(list[float], d.pop("temperature_50hPa", UNSET))

        temperature_10_h_pa = cast(list[float], d.pop("temperature_10hPa", UNSET))

        dew_point_1000_h_pa = cast(list[float], d.pop("dew_point_1000hPa", UNSET))

        dew_point_950_h_pa = cast(list[float], d.pop("dew_point_950hPa", UNSET))

        dew_point_925_h_pa = cast(list[float], d.pop("dew_point_925hPa", UNSET))

        dew_point_900_h_pa = cast(list[float], d.pop("dew_point_900hPa", UNSET))

        dew_point_850_h_pa = cast(list[float], d.pop("dew_point_850hPa", UNSET))

        dew_point_800_h_pa = cast(list[float], d.pop("dew_point_800hPa", UNSET))

        dew_point_750_h_pa = cast(list[float], d.pop("dew_point_750hPa", UNSET))

        dew_point_700_h_pa = cast(list[float], d.pop("dew_point_700hPa", UNSET))

        dew_point_650_h_pa = cast(list[float], d.pop("dew_point_650hPa", UNSET))

        dew_point_600_h_pa = cast(list[float], d.pop("dew_point_600hPa", UNSET))

        dew_point_550_h_pa = cast(list[float], d.pop("dew_point_550hPa", UNSET))

        dew_point_500_h_pa = cast(list[float], d.pop("dew_point_500hPa", UNSET))

        dew_point_450_h_pa = cast(list[float], d.pop("dew_point_450hPa", UNSET))

        dew_point_400_h_pa = cast(list[float], d.pop("dew_point_400hPa", UNSET))

        dew_point_350_h_pa = cast(list[float], d.pop("dew_point_350hPa", UNSET))

        dew_point_300_h_pa = cast(list[float], d.pop("dew_point_300hPa", UNSET))

        dew_point_275_h_pa = cast(list[float], d.pop("dew_point_275hPa", UNSET))

        dew_point_250_h_pa = cast(list[float], d.pop("dew_point_250hPa", UNSET))

        dew_point_225_h_pa = cast(list[float], d.pop("dew_point_225hPa", UNSET))

        dew_point_200_h_pa = cast(list[float], d.pop("dew_point_200hPa", UNSET))

        dew_point_175_h_pa = cast(list[float], d.pop("dew_point_175hPa", UNSET))

        dew_point_150_h_pa = cast(list[float], d.pop("dew_point_150hPa", UNSET))

        dew_point_125_h_pa = cast(list[float], d.pop("dew_point_125hPa", UNSET))

        dew_point_100_h_pa = cast(list[float], d.pop("dew_point_100hPa", UNSET))

        dew_point_50_h_pa = cast(list[float], d.pop("dew_point_50hPa", UNSET))

        dew_point_10_h_pa = cast(list[float], d.pop("dew_point_10hPa", UNSET))

        relative_humidity_1000_h_pa = cast(list[float], d.pop("relative_humidity_1000hPa", UNSET))

        relative_humidity_950_h_pa = cast(list[float], d.pop("relative_humidity_950hPa", UNSET))

        relative_humidity_925_h_pa = cast(list[float], d.pop("relative_humidity_925hPa", UNSET))

        relative_humidity_900_h_pa = cast(list[float], d.pop("relative_humidity_900hPa", UNSET))

        relative_humidity_850_h_pa = cast(list[float], d.pop("relative_humidity_850hPa", UNSET))

        relative_humidity_800_h_pa = cast(list[float], d.pop("relative_humidity_800hPa", UNSET))

        relative_humidity_750_h_pa = cast(list[float], d.pop("relative_humidity_750hPa", UNSET))

        relative_humidity_700_h_pa = cast(list[float], d.pop("relative_humidity_700hPa", UNSET))

        relative_humidity_650_h_pa = cast(list[float], d.pop("relative_humidity_650hPa", UNSET))

        relative_humidity_600_h_pa = cast(list[float], d.pop("relative_humidity_600hPa", UNSET))

        relative_humidity_550_h_pa = cast(list[float], d.pop("relative_humidity_550hPa", UNSET))

        relative_humidity_500_h_pa = cast(list[float], d.pop("relative_humidity_500hPa", UNSET))

        relative_humidity_450_h_pa = cast(list[float], d.pop("relative_humidity_450hPa", UNSET))

        relative_humidity_400_h_pa = cast(list[float], d.pop("relative_humidity_400hPa", UNSET))

        relative_humidity_350_h_pa = cast(list[float], d.pop("relative_humidity_350hPa", UNSET))

        relative_humidity_300_h_pa = cast(list[float], d.pop("relative_humidity_300hPa", UNSET))

        relative_humidity_275_h_pa = cast(list[float], d.pop("relative_humidity_275hPa", UNSET))

        relative_humidity_250_h_pa = cast(list[float], d.pop("relative_humidity_250hPa", UNSET))

        relative_humidity_225_h_pa = cast(list[float], d.pop("relative_humidity_225hPa", UNSET))

        relative_humidity_200_h_pa = cast(list[float], d.pop("relative_humidity_200hPa", UNSET))

        relative_humidity_175_h_pa = cast(list[float], d.pop("relative_humidity_175hPa", UNSET))

        relative_humidity_150_h_pa = cast(list[float], d.pop("relative_humidity_150hPa", UNSET))

        relative_humidity_125_h_pa = cast(list[float], d.pop("relative_humidity_125hPa", UNSET))

        relative_humidity_100_h_pa = cast(list[float], d.pop("relative_humidity_100hPa", UNSET))

        relative_humidity_50_h_pa = cast(list[float], d.pop("relative_humidity_50hPa", UNSET))

        relative_humidity_10_h_pa = cast(list[float], d.pop("relative_humidity_10hPa", UNSET))

        cloud_cover_1000_h_pa = cast(list[float], d.pop("cloud_cover_1000hPa", UNSET))

        cloud_cover_950_h_pa = cast(list[float], d.pop("cloud_cover_950hPa", UNSET))

        cloud_cover_925_h_pa = cast(list[float], d.pop("cloud_cover_925hPa", UNSET))

        cloud_cover_900_h_pa = cast(list[float], d.pop("cloud_cover_900hPa", UNSET))

        cloud_cover_850_h_pa = cast(list[float], d.pop("cloud_cover_850hPa", UNSET))

        cloud_cover_800_h_pa = cast(list[float], d.pop("cloud_cover_800hPa", UNSET))

        cloud_cover_750_h_pa = cast(list[float], d.pop("cloud_cover_750hPa", UNSET))

        cloud_cover_700_h_pa = cast(list[float], d.pop("cloud_cover_700hPa", UNSET))

        cloud_cover_650_h_pa = cast(list[float], d.pop("cloud_cover_650hPa", UNSET))

        cloud_cover_600_h_pa = cast(list[float], d.pop("cloud_cover_600hPa", UNSET))

        cloud_cover_550_h_pa = cast(list[float], d.pop("cloud_cover_550hPa", UNSET))

        cloud_cover_500_h_pa = cast(list[float], d.pop("cloud_cover_500hPa", UNSET))

        cloud_cover_450_h_pa = cast(list[float], d.pop("cloud_cover_450hPa", UNSET))

        cloud_cover_400_h_pa = cast(list[float], d.pop("cloud_cover_400hPa", UNSET))

        cloud_cover_350_h_pa = cast(list[float], d.pop("cloud_cover_350hPa", UNSET))

        cloud_cover_300_h_pa = cast(list[float], d.pop("cloud_cover_300hPa", UNSET))

        cloud_cover_275_h_pa = cast(list[float], d.pop("cloud_cover_275hPa", UNSET))

        cloud_cover_250_h_pa = cast(list[float], d.pop("cloud_cover_250hPa", UNSET))

        cloud_cover_225_h_pa = cast(list[float], d.pop("cloud_cover_225hPa", UNSET))

        cloud_cover_200_h_pa = cast(list[float], d.pop("cloud_cover_200hPa", UNSET))

        cloud_cover_175_h_pa = cast(list[float], d.pop("cloud_cover_175hPa", UNSET))

        cloud_cover_150_h_pa = cast(list[float], d.pop("cloud_cover_150hPa", UNSET))

        cloud_cover_125_h_pa = cast(list[float], d.pop("cloud_cover_125hPa", UNSET))

        cloud_cover_100_h_pa = cast(list[float], d.pop("cloud_cover_100hPa", UNSET))

        cloud_cover_50_h_pa = cast(list[float], d.pop("cloud_cover_50hPa", UNSET))

        cloud_cover_10_h_pa = cast(list[float], d.pop("cloud_cover_10hPa", UNSET))

        wind_speed_1000_h_pa = cast(list[float], d.pop("wind_speed_1000hPa", UNSET))

        wind_speed_950_h_pa = cast(list[float], d.pop("wind_speed_950hPa", UNSET))

        wind_speed_925_h_pa = cast(list[float], d.pop("wind_speed_925hPa", UNSET))

        wind_speed_900_h_pa = cast(list[float], d.pop("wind_speed_900hPa", UNSET))

        wind_speed_850_h_pa = cast(list[float], d.pop("wind_speed_850hPa", UNSET))

        wind_speed_800_h_pa = cast(list[float], d.pop("wind_speed_800hPa", UNSET))

        wind_speed_750_h_pa = cast(list[float], d.pop("wind_speed_750hPa", UNSET))

        wind_speed_700_h_pa = cast(list[float], d.pop("wind_speed_700hPa", UNSET))

        wind_speed_650_h_pa = cast(list[float], d.pop("wind_speed_650hPa", UNSET))

        wind_speed_600_h_pa = cast(list[float], d.pop("wind_speed_600hPa", UNSET))

        wind_speed_550_h_pa = cast(list[float], d.pop("wind_speed_550hPa", UNSET))

        wind_speed_500_h_pa = cast(list[float], d.pop("wind_speed_500hPa", UNSET))

        wind_speed_450_h_pa = cast(list[float], d.pop("wind_speed_450hPa", UNSET))

        wind_speed_400_h_pa = cast(list[float], d.pop("wind_speed_400hPa", UNSET))

        wind_speed_350_h_pa = cast(list[float], d.pop("wind_speed_350hPa", UNSET))

        wind_speed_300_h_pa = cast(list[float], d.pop("wind_speed_300hPa", UNSET))

        wind_speed_275_h_pa = cast(list[float], d.pop("wind_speed_275hPa", UNSET))

        wind_speed_250_h_pa = cast(list[float], d.pop("wind_speed_250hPa", UNSET))

        wind_speed_225_h_pa = cast(list[float], d.pop("wind_speed_225hPa", UNSET))

        wind_speed_200_h_pa = cast(list[float], d.pop("wind_speed_200hPa", UNSET))

        wind_speed_175_h_pa = cast(list[float], d.pop("wind_speed_175hPa", UNSET))

        wind_speed_150_h_pa = cast(list[float], d.pop("wind_speed_150hPa", UNSET))

        wind_speed_125_h_pa = cast(list[float], d.pop("wind_speed_125hPa", UNSET))

        wind_speed_100_h_pa = cast(list[float], d.pop("wind_speed_100hPa", UNSET))

        wind_speed_50_h_pa = cast(list[float], d.pop("wind_speed_50hPa", UNSET))

        wind_speed_10_h_pa = cast(list[float], d.pop("wind_speed_10hPa", UNSET))

        wind_direction_1000_h_pa = cast(list[float], d.pop("wind_direction_1000hPa", UNSET))

        wind_direction_950_h_pa = cast(list[float], d.pop("wind_direction_950hPa", UNSET))

        wind_direction_925_h_pa = cast(list[float], d.pop("wind_direction_925hPa", UNSET))

        wind_direction_900_h_pa = cast(list[float], d.pop("wind_direction_900hPa", UNSET))

        wind_direction_850_h_pa = cast(list[float], d.pop("wind_direction_850hPa", UNSET))

        wind_direction_800_h_pa = cast(list[float], d.pop("wind_direction_800hPa", UNSET))

        wind_direction_750_h_pa = cast(list[float], d.pop("wind_direction_750hPa", UNSET))

        wind_direction_700_h_pa = cast(list[float], d.pop("wind_direction_700hPa", UNSET))

        wind_direction_650_h_pa = cast(list[float], d.pop("wind_direction_650hPa", UNSET))

        wind_direction_600_h_pa = cast(list[float], d.pop("wind_direction_600hPa", UNSET))

        wind_direction_550_h_pa = cast(list[float], d.pop("wind_direction_550hPa", UNSET))

        wind_direction_500_h_pa = cast(list[float], d.pop("wind_direction_500hPa", UNSET))

        wind_direction_450_h_pa = cast(list[float], d.pop("wind_direction_450hPa", UNSET))

        wind_direction_400_h_pa = cast(list[float], d.pop("wind_direction_400hPa", UNSET))

        wind_direction_350_h_pa = cast(list[float], d.pop("wind_direction_350hPa", UNSET))

        wind_direction_300_h_pa = cast(list[float], d.pop("wind_direction_300hPa", UNSET))

        wind_direction_275_h_pa = cast(list[float], d.pop("wind_direction_275hPa", UNSET))

        wind_direction_250_h_pa = cast(list[float], d.pop("wind_direction_250hPa", UNSET))

        wind_direction_225_h_pa = cast(list[float], d.pop("wind_direction_225hPa", UNSET))

        wind_direction_200_h_pa = cast(list[float], d.pop("wind_direction_200hPa", UNSET))

        wind_direction_175_h_pa = cast(list[float], d.pop("wind_direction_175hPa", UNSET))

        wind_direction_150_h_pa = cast(list[float], d.pop("wind_direction_150hPa", UNSET))

        wind_direction_125_h_pa = cast(list[float], d.pop("wind_direction_125hPa", UNSET))

        wind_direction_100_h_pa = cast(list[float], d.pop("wind_direction_100hPa", UNSET))

        wind_direction_50_h_pa = cast(list[float], d.pop("wind_direction_50hPa", UNSET))

        wind_direction_10_h_pa = cast(list[float], d.pop("wind_direction_10hPa", UNSET))

        vertical_velocity_1000_h_pa = cast(list[float], d.pop("vertical_velocity_1000hPa", UNSET))

        vertical_velocity_950_h_pa = cast(list[float], d.pop("vertical_velocity_950hPa", UNSET))

        vertical_velocity_925_h_pa = cast(list[float], d.pop("vertical_velocity_925hPa", UNSET))

        vertical_velocity_900_h_pa = cast(list[float], d.pop("vertical_velocity_900hPa", UNSET))

        vertical_velocity_850_h_pa = cast(list[float], d.pop("vertical_velocity_850hPa", UNSET))

        vertical_velocity_800_h_pa = cast(list[float], d.pop("vertical_velocity_800hPa", UNSET))

        vertical_velocity_750_h_pa = cast(list[float], d.pop("vertical_velocity_750hPa", UNSET))

        vertical_velocity_700_h_pa = cast(list[float], d.pop("vertical_velocity_700hPa", UNSET))

        vertical_velocity_650_h_pa = cast(list[float], d.pop("vertical_velocity_650hPa", UNSET))

        vertical_velocity_600_h_pa = cast(list[float], d.pop("vertical_velocity_600hPa", UNSET))

        vertical_velocity_550_h_pa = cast(list[float], d.pop("vertical_velocity_550hPa", UNSET))

        vertical_velocity_500_h_pa = cast(list[float], d.pop("vertical_velocity_500hPa", UNSET))

        vertical_velocity_450_h_pa = cast(list[float], d.pop("vertical_velocity_450hPa", UNSET))

        vertical_velocity_400_h_pa = cast(list[float], d.pop("vertical_velocity_400hPa", UNSET))

        vertical_velocity_350_h_pa = cast(list[float], d.pop("vertical_velocity_350hPa", UNSET))

        vertical_velocity_300_h_pa = cast(list[float], d.pop("vertical_velocity_300hPa", UNSET))

        vertical_velocity_275_h_pa = cast(list[float], d.pop("vertical_velocity_275hPa", UNSET))

        vertical_velocity_250_h_pa = cast(list[float], d.pop("vertical_velocity_250hPa", UNSET))

        vertical_velocity_225_h_pa = cast(list[float], d.pop("vertical_velocity_225hPa", UNSET))

        vertical_velocity_200_h_pa = cast(list[float], d.pop("vertical_velocity_200hPa", UNSET))

        vertical_velocity_175_h_pa = cast(list[float], d.pop("vertical_velocity_175hPa", UNSET))

        vertical_velocity_150_h_pa = cast(list[float], d.pop("vertical_velocity_150hPa", UNSET))

        vertical_velocity_125_h_pa = cast(list[float], d.pop("vertical_velocity_125hPa", UNSET))

        vertical_velocity_100_h_pa = cast(list[float], d.pop("vertical_velocity_100hPa", UNSET))

        vertical_velocity_50_h_pa = cast(list[float], d.pop("vertical_velocity_50hPa", UNSET))

        vertical_velocity_10_h_pa = cast(list[float], d.pop("vertical_velocity_10hPa", UNSET))

        geopotential_height_1000_h_pa = cast(list[float], d.pop("geopotential_height_1000hPa", UNSET))

        geopotential_height_950_h_pa = cast(list[float], d.pop("geopotential_height_950hPa", UNSET))

        geopotential_height_925_h_pa = cast(list[float], d.pop("geopotential_height_925hPa", UNSET))

        geopotential_height_900_h_pa = cast(list[float], d.pop("geopotential_height_900hPa", UNSET))

        geopotential_height_850_h_pa = cast(list[float], d.pop("geopotential_height_850hPa", UNSET))

        geopotential_height_800_h_pa = cast(list[float], d.pop("geopotential_height_800hPa", UNSET))

        geopotential_height_750_h_pa = cast(list[float], d.pop("geopotential_height_750hPa", UNSET))

        geopotential_height_700_h_pa = cast(list[float], d.pop("geopotential_height_700hPa", UNSET))

        geopotential_height_650_h_pa = cast(list[float], d.pop("geopotential_height_650hPa", UNSET))

        geopotential_height_600_h_pa = cast(list[float], d.pop("geopotential_height_600hPa", UNSET))

        geopotential_height_550_h_pa = cast(list[float], d.pop("geopotential_height_550hPa", UNSET))

        geopotential_height_500_h_pa = cast(list[float], d.pop("geopotential_height_500hPa", UNSET))

        geopotential_height_450_h_pa = cast(list[float], d.pop("geopotential_height_450hPa", UNSET))

        geopotential_height_400_h_pa = cast(list[float], d.pop("geopotential_height_400hPa", UNSET))

        geopotential_height_350_h_pa = cast(list[float], d.pop("geopotential_height_350hPa", UNSET))

        geopotential_height_300_h_pa = cast(list[float], d.pop("geopotential_height_300hPa", UNSET))

        geopotential_height_275_h_pa = cast(list[float], d.pop("geopotential_height_275hPa", UNSET))

        geopotential_height_250_h_pa = cast(list[float], d.pop("geopotential_height_250hPa", UNSET))

        geopotential_height_225_h_pa = cast(list[float], d.pop("geopotential_height_225hPa", UNSET))

        geopotential_height_200_h_pa = cast(list[float], d.pop("geopotential_height_200hPa", UNSET))

        geopotential_height_175_h_pa = cast(list[float], d.pop("geopotential_height_175hPa", UNSET))

        geopotential_height_150_h_pa = cast(list[float], d.pop("geopotential_height_150hPa", UNSET))

        geopotential_height_125_h_pa = cast(list[float], d.pop("geopotential_height_125hPa", UNSET))

        geopotential_height_100_h_pa = cast(list[float], d.pop("geopotential_height_100hPa", UNSET))

        geopotential_height_50_h_pa = cast(list[float], d.pop("geopotential_height_50hPa", UNSET))

        geopotential_height_10_h_pa = cast(list[float], d.pop("geopotential_height_10hPa", UNSET))

        get_v1_forecast_response_200_hourly = cls(
            time=time,
            temperature_2m=temperature_2m,
            temperature_2m_min=temperature_2m_min,
            temperature_2m_max=temperature_2m_max,
            relative_humidity_2m=relative_humidity_2m,
            dew_point_2m=dew_point_2m,
            apparent_temperature=apparent_temperature,
            precipitation_probability=precipitation_probability,
            precipitation=precipitation,
            rain=rain,
            showers=showers,
            snowfall=snowfall,
            snow_depth=snow_depth,
            snowfall_water_equivalent=snowfall_water_equivalent,
            snow_depth_water_equivalent=snow_depth_water_equivalent,
            weather_code=weather_code,
            pressure_msl=pressure_msl,
            surface_pressure=surface_pressure,
            cloud_cover=cloud_cover,
            cloud_cover_low=cloud_cover_low,
            cloud_cover_mid=cloud_cover_mid,
            cloud_cover_high=cloud_cover_high,
            visibility=visibility,
            evapotranspiration=evapotranspiration,
            et0_fao_evapotranspiration=et0_fao_evapotranspiration,
            vapour_pressure_deficit=vapour_pressure_deficit,
            runoff=runoff,
            precipitation_type=precipitation_type,
            rain_probability=rain_probability,
            snowfall_probability=snowfall_probability,
            freezing_rain_probability=freezing_rain_probability,
            ice_pellets_probability=ice_pellets_probability,
            thunderstorm_probability=thunderstorm_probability,
            wind_speed_10m=wind_speed_10m,
            wind_speed_20m=wind_speed_20m,
            wind_speed_30m=wind_speed_30m,
            wind_speed_40m=wind_speed_40m,
            wind_speed_50m=wind_speed_50m,
            wind_speed_70m=wind_speed_70m,
            wind_speed_80m=wind_speed_80m,
            wind_speed_100m=wind_speed_100m,
            wind_speed_120m=wind_speed_120m,
            wind_speed_140m=wind_speed_140m,
            wind_speed_150m=wind_speed_150m,
            wind_speed_160m=wind_speed_160m,
            wind_speed_180m=wind_speed_180m,
            wind_speed_200m=wind_speed_200m,
            wind_direction_10m=wind_direction_10m,
            wind_direction_20m=wind_direction_20m,
            wind_direction_30m=wind_direction_30m,
            wind_direction_40m=wind_direction_40m,
            wind_direction_50m=wind_direction_50m,
            wind_direction_70m=wind_direction_70m,
            wind_direction_80m=wind_direction_80m,
            wind_direction_100m=wind_direction_100m,
            wind_direction_120m=wind_direction_120m,
            wind_direction_140m=wind_direction_140m,
            wind_direction_150m=wind_direction_150m,
            wind_direction_160m=wind_direction_160m,
            wind_direction_180m=wind_direction_180m,
            wind_direction_200m=wind_direction_200m,
            wind_gusts_10m=wind_gusts_10m,
            temperature_20m=temperature_20m,
            temperature_40m=temperature_40m,
            temperature_50m=temperature_50m,
            temperature_80m=temperature_80m,
            temperature_100m=temperature_100m,
            temperature_120m=temperature_120m,
            temperature_150m=temperature_150m,
            temperature_180m=temperature_180m,
            temperature_200m=temperature_200m,
            soil_temperature_0cm=soil_temperature_0cm,
            soil_temperature_6cm=soil_temperature_6cm,
            soil_temperature_18cm=soil_temperature_18cm,
            soil_temperature_54cm=soil_temperature_54cm,
            soil_temperature_162cm=soil_temperature_162cm,
            soil_temperature_486cm=soil_temperature_486cm,
            soil_temperature_1458cm=soil_temperature_1458cm,
            soil_temperature_0_to_7cm=soil_temperature_0_to_7cm,
            soil_temperature_7_to_28cm=soil_temperature_7_to_28cm,
            soil_temperature_28_to_100cm=soil_temperature_28_to_100cm,
            soil_temperature_100_to_255cm=soil_temperature_100_to_255cm,
            soil_temperature_0_to_10cm=soil_temperature_0_to_10cm,
            soil_temperature_10_to_40cm=soil_temperature_10_to_40cm,
            soil_temperature_40_to_100cm=soil_temperature_40_to_100cm,
            soil_temperature_100_to_200cm=soil_temperature_100_to_200cm,
            soil_temperature_10_to_35cm=soil_temperature_10_to_35cm,
            soil_temperature_35_to_100cm=soil_temperature_35_to_100cm,
            soil_temperature_100_to_300cm=soil_temperature_100_to_300cm,
            soil_moisture_0_to_1cm=soil_moisture_0_to_1cm,
            soil_moisture_1_to_3cm=soil_moisture_1_to_3cm,
            soil_moisture_3_to_9cm=soil_moisture_3_to_9cm,
            soil_moisture_9_to_27cm=soil_moisture_9_to_27cm,
            soil_moisture_27_to_81cm=soil_moisture_27_to_81cm,
            soil_moisture_81_to_243cm=soil_moisture_81_to_243cm,
            soil_moisture_243_to_729cm=soil_moisture_243_to_729cm,
            soil_moisture_729_to_2187cm=soil_moisture_729_to_2187cm,
            soil_moisture_0_to_7cm=soil_moisture_0_to_7cm,
            soil_moisture_7_to_28cm=soil_moisture_7_to_28cm,
            soil_moisture_28_to_100cm=soil_moisture_28_to_100cm,
            soil_moisture_100_to_255cm=soil_moisture_100_to_255cm,
            soil_moisture_0_to_10cm=soil_moisture_0_to_10cm,
            soil_moisture_10_to_40cm=soil_moisture_10_to_40cm,
            soil_moisture_40_to_100cm=soil_moisture_40_to_100cm,
            soil_moisture_100_to_200cm=soil_moisture_100_to_200cm,
            soil_moisture_10_to_35cm=soil_moisture_10_to_35cm,
            soil_moisture_35_to_100cm=soil_moisture_35_to_100cm,
            soil_moisture_100_to_300cm=soil_moisture_100_to_300cm,
            uv_index=uv_index,
            uv_index_clear_sky=uv_index_clear_sky,
            is_day=is_day,
            sunshine_duration=sunshine_duration,
            wet_bulb_temperature_2m=wet_bulb_temperature_2m,
            total_column_integrated_water_vapour=total_column_integrated_water_vapour,
            cape=cape,
            lifted_index=lifted_index,
            convective_inhibition=convective_inhibition,
            freezing_level_height=freezing_level_height,
            boundary_layer_height=boundary_layer_height,
            surface_temperature=surface_temperature,
            mass_density_8m=mass_density_8m,
            snowfall_height=snowfall_height,
            convective_cloud_base=convective_cloud_base,
            convective_cloud_top=convective_cloud_top,
            updraft=updraft,
            lightning_potential=lightning_potential,
            lightning_density=lightning_density,
            snow_height=snow_height,
            roughness_length=roughness_length,
            albedo=albedo,
            k_index=k_index,
            sea_level_height_msl=sea_level_height_msl,
            sea_ice_thickness=sea_ice_thickness,
            sea_surface_temperature=sea_surface_temperature,
            ocean_current_velocity=ocean_current_velocity,
            ocean_current_direction=ocean_current_direction,
            shortwave_radiation=shortwave_radiation,
            direct_radiation=direct_radiation,
            diffuse_radiation=diffuse_radiation,
            direct_normal_irradiance=direct_normal_irradiance,
            global_tilted_irradiance=global_tilted_irradiance,
            terrestrial_radiation=terrestrial_radiation,
            shortwave_radiation_instant=shortwave_radiation_instant,
            direct_radiation_instant=direct_radiation_instant,
            diffuse_radiation_instant=diffuse_radiation_instant,
            direct_normal_irradiance_instant=direct_normal_irradiance_instant,
            global_tilted_irradiance_instant=global_tilted_irradiance_instant,
            terrestrial_radiation_instant=terrestrial_radiation_instant,
            temperature_1000_h_pa=temperature_1000_h_pa,
            temperature_950_h_pa=temperature_950_h_pa,
            temperature_925_h_pa=temperature_925_h_pa,
            temperature_900_h_pa=temperature_900_h_pa,
            temperature_850_h_pa=temperature_850_h_pa,
            temperature_800_h_pa=temperature_800_h_pa,
            temperature_750_h_pa=temperature_750_h_pa,
            temperature_700_h_pa=temperature_700_h_pa,
            temperature_650_h_pa=temperature_650_h_pa,
            temperature_600_h_pa=temperature_600_h_pa,
            temperature_550_h_pa=temperature_550_h_pa,
            temperature_500_h_pa=temperature_500_h_pa,
            temperature_450_h_pa=temperature_450_h_pa,
            temperature_400_h_pa=temperature_400_h_pa,
            temperature_350_h_pa=temperature_350_h_pa,
            temperature_300_h_pa=temperature_300_h_pa,
            temperature_275_h_pa=temperature_275_h_pa,
            temperature_250_h_pa=temperature_250_h_pa,
            temperature_225_h_pa=temperature_225_h_pa,
            temperature_200_h_pa=temperature_200_h_pa,
            temperature_175_h_pa=temperature_175_h_pa,
            temperature_150_h_pa=temperature_150_h_pa,
            temperature_125_h_pa=temperature_125_h_pa,
            temperature_100_h_pa=temperature_100_h_pa,
            temperature_50_h_pa=temperature_50_h_pa,
            temperature_10_h_pa=temperature_10_h_pa,
            dew_point_1000_h_pa=dew_point_1000_h_pa,
            dew_point_950_h_pa=dew_point_950_h_pa,
            dew_point_925_h_pa=dew_point_925_h_pa,
            dew_point_900_h_pa=dew_point_900_h_pa,
            dew_point_850_h_pa=dew_point_850_h_pa,
            dew_point_800_h_pa=dew_point_800_h_pa,
            dew_point_750_h_pa=dew_point_750_h_pa,
            dew_point_700_h_pa=dew_point_700_h_pa,
            dew_point_650_h_pa=dew_point_650_h_pa,
            dew_point_600_h_pa=dew_point_600_h_pa,
            dew_point_550_h_pa=dew_point_550_h_pa,
            dew_point_500_h_pa=dew_point_500_h_pa,
            dew_point_450_h_pa=dew_point_450_h_pa,
            dew_point_400_h_pa=dew_point_400_h_pa,
            dew_point_350_h_pa=dew_point_350_h_pa,
            dew_point_300_h_pa=dew_point_300_h_pa,
            dew_point_275_h_pa=dew_point_275_h_pa,
            dew_point_250_h_pa=dew_point_250_h_pa,
            dew_point_225_h_pa=dew_point_225_h_pa,
            dew_point_200_h_pa=dew_point_200_h_pa,
            dew_point_175_h_pa=dew_point_175_h_pa,
            dew_point_150_h_pa=dew_point_150_h_pa,
            dew_point_125_h_pa=dew_point_125_h_pa,
            dew_point_100_h_pa=dew_point_100_h_pa,
            dew_point_50_h_pa=dew_point_50_h_pa,
            dew_point_10_h_pa=dew_point_10_h_pa,
            relative_humidity_1000_h_pa=relative_humidity_1000_h_pa,
            relative_humidity_950_h_pa=relative_humidity_950_h_pa,
            relative_humidity_925_h_pa=relative_humidity_925_h_pa,
            relative_humidity_900_h_pa=relative_humidity_900_h_pa,
            relative_humidity_850_h_pa=relative_humidity_850_h_pa,
            relative_humidity_800_h_pa=relative_humidity_800_h_pa,
            relative_humidity_750_h_pa=relative_humidity_750_h_pa,
            relative_humidity_700_h_pa=relative_humidity_700_h_pa,
            relative_humidity_650_h_pa=relative_humidity_650_h_pa,
            relative_humidity_600_h_pa=relative_humidity_600_h_pa,
            relative_humidity_550_h_pa=relative_humidity_550_h_pa,
            relative_humidity_500_h_pa=relative_humidity_500_h_pa,
            relative_humidity_450_h_pa=relative_humidity_450_h_pa,
            relative_humidity_400_h_pa=relative_humidity_400_h_pa,
            relative_humidity_350_h_pa=relative_humidity_350_h_pa,
            relative_humidity_300_h_pa=relative_humidity_300_h_pa,
            relative_humidity_275_h_pa=relative_humidity_275_h_pa,
            relative_humidity_250_h_pa=relative_humidity_250_h_pa,
            relative_humidity_225_h_pa=relative_humidity_225_h_pa,
            relative_humidity_200_h_pa=relative_humidity_200_h_pa,
            relative_humidity_175_h_pa=relative_humidity_175_h_pa,
            relative_humidity_150_h_pa=relative_humidity_150_h_pa,
            relative_humidity_125_h_pa=relative_humidity_125_h_pa,
            relative_humidity_100_h_pa=relative_humidity_100_h_pa,
            relative_humidity_50_h_pa=relative_humidity_50_h_pa,
            relative_humidity_10_h_pa=relative_humidity_10_h_pa,
            cloud_cover_1000_h_pa=cloud_cover_1000_h_pa,
            cloud_cover_950_h_pa=cloud_cover_950_h_pa,
            cloud_cover_925_h_pa=cloud_cover_925_h_pa,
            cloud_cover_900_h_pa=cloud_cover_900_h_pa,
            cloud_cover_850_h_pa=cloud_cover_850_h_pa,
            cloud_cover_800_h_pa=cloud_cover_800_h_pa,
            cloud_cover_750_h_pa=cloud_cover_750_h_pa,
            cloud_cover_700_h_pa=cloud_cover_700_h_pa,
            cloud_cover_650_h_pa=cloud_cover_650_h_pa,
            cloud_cover_600_h_pa=cloud_cover_600_h_pa,
            cloud_cover_550_h_pa=cloud_cover_550_h_pa,
            cloud_cover_500_h_pa=cloud_cover_500_h_pa,
            cloud_cover_450_h_pa=cloud_cover_450_h_pa,
            cloud_cover_400_h_pa=cloud_cover_400_h_pa,
            cloud_cover_350_h_pa=cloud_cover_350_h_pa,
            cloud_cover_300_h_pa=cloud_cover_300_h_pa,
            cloud_cover_275_h_pa=cloud_cover_275_h_pa,
            cloud_cover_250_h_pa=cloud_cover_250_h_pa,
            cloud_cover_225_h_pa=cloud_cover_225_h_pa,
            cloud_cover_200_h_pa=cloud_cover_200_h_pa,
            cloud_cover_175_h_pa=cloud_cover_175_h_pa,
            cloud_cover_150_h_pa=cloud_cover_150_h_pa,
            cloud_cover_125_h_pa=cloud_cover_125_h_pa,
            cloud_cover_100_h_pa=cloud_cover_100_h_pa,
            cloud_cover_50_h_pa=cloud_cover_50_h_pa,
            cloud_cover_10_h_pa=cloud_cover_10_h_pa,
            wind_speed_1000_h_pa=wind_speed_1000_h_pa,
            wind_speed_950_h_pa=wind_speed_950_h_pa,
            wind_speed_925_h_pa=wind_speed_925_h_pa,
            wind_speed_900_h_pa=wind_speed_900_h_pa,
            wind_speed_850_h_pa=wind_speed_850_h_pa,
            wind_speed_800_h_pa=wind_speed_800_h_pa,
            wind_speed_750_h_pa=wind_speed_750_h_pa,
            wind_speed_700_h_pa=wind_speed_700_h_pa,
            wind_speed_650_h_pa=wind_speed_650_h_pa,
            wind_speed_600_h_pa=wind_speed_600_h_pa,
            wind_speed_550_h_pa=wind_speed_550_h_pa,
            wind_speed_500_h_pa=wind_speed_500_h_pa,
            wind_speed_450_h_pa=wind_speed_450_h_pa,
            wind_speed_400_h_pa=wind_speed_400_h_pa,
            wind_speed_350_h_pa=wind_speed_350_h_pa,
            wind_speed_300_h_pa=wind_speed_300_h_pa,
            wind_speed_275_h_pa=wind_speed_275_h_pa,
            wind_speed_250_h_pa=wind_speed_250_h_pa,
            wind_speed_225_h_pa=wind_speed_225_h_pa,
            wind_speed_200_h_pa=wind_speed_200_h_pa,
            wind_speed_175_h_pa=wind_speed_175_h_pa,
            wind_speed_150_h_pa=wind_speed_150_h_pa,
            wind_speed_125_h_pa=wind_speed_125_h_pa,
            wind_speed_100_h_pa=wind_speed_100_h_pa,
            wind_speed_50_h_pa=wind_speed_50_h_pa,
            wind_speed_10_h_pa=wind_speed_10_h_pa,
            wind_direction_1000_h_pa=wind_direction_1000_h_pa,
            wind_direction_950_h_pa=wind_direction_950_h_pa,
            wind_direction_925_h_pa=wind_direction_925_h_pa,
            wind_direction_900_h_pa=wind_direction_900_h_pa,
            wind_direction_850_h_pa=wind_direction_850_h_pa,
            wind_direction_800_h_pa=wind_direction_800_h_pa,
            wind_direction_750_h_pa=wind_direction_750_h_pa,
            wind_direction_700_h_pa=wind_direction_700_h_pa,
            wind_direction_650_h_pa=wind_direction_650_h_pa,
            wind_direction_600_h_pa=wind_direction_600_h_pa,
            wind_direction_550_h_pa=wind_direction_550_h_pa,
            wind_direction_500_h_pa=wind_direction_500_h_pa,
            wind_direction_450_h_pa=wind_direction_450_h_pa,
            wind_direction_400_h_pa=wind_direction_400_h_pa,
            wind_direction_350_h_pa=wind_direction_350_h_pa,
            wind_direction_300_h_pa=wind_direction_300_h_pa,
            wind_direction_275_h_pa=wind_direction_275_h_pa,
            wind_direction_250_h_pa=wind_direction_250_h_pa,
            wind_direction_225_h_pa=wind_direction_225_h_pa,
            wind_direction_200_h_pa=wind_direction_200_h_pa,
            wind_direction_175_h_pa=wind_direction_175_h_pa,
            wind_direction_150_h_pa=wind_direction_150_h_pa,
            wind_direction_125_h_pa=wind_direction_125_h_pa,
            wind_direction_100_h_pa=wind_direction_100_h_pa,
            wind_direction_50_h_pa=wind_direction_50_h_pa,
            wind_direction_10_h_pa=wind_direction_10_h_pa,
            vertical_velocity_1000_h_pa=vertical_velocity_1000_h_pa,
            vertical_velocity_950_h_pa=vertical_velocity_950_h_pa,
            vertical_velocity_925_h_pa=vertical_velocity_925_h_pa,
            vertical_velocity_900_h_pa=vertical_velocity_900_h_pa,
            vertical_velocity_850_h_pa=vertical_velocity_850_h_pa,
            vertical_velocity_800_h_pa=vertical_velocity_800_h_pa,
            vertical_velocity_750_h_pa=vertical_velocity_750_h_pa,
            vertical_velocity_700_h_pa=vertical_velocity_700_h_pa,
            vertical_velocity_650_h_pa=vertical_velocity_650_h_pa,
            vertical_velocity_600_h_pa=vertical_velocity_600_h_pa,
            vertical_velocity_550_h_pa=vertical_velocity_550_h_pa,
            vertical_velocity_500_h_pa=vertical_velocity_500_h_pa,
            vertical_velocity_450_h_pa=vertical_velocity_450_h_pa,
            vertical_velocity_400_h_pa=vertical_velocity_400_h_pa,
            vertical_velocity_350_h_pa=vertical_velocity_350_h_pa,
            vertical_velocity_300_h_pa=vertical_velocity_300_h_pa,
            vertical_velocity_275_h_pa=vertical_velocity_275_h_pa,
            vertical_velocity_250_h_pa=vertical_velocity_250_h_pa,
            vertical_velocity_225_h_pa=vertical_velocity_225_h_pa,
            vertical_velocity_200_h_pa=vertical_velocity_200_h_pa,
            vertical_velocity_175_h_pa=vertical_velocity_175_h_pa,
            vertical_velocity_150_h_pa=vertical_velocity_150_h_pa,
            vertical_velocity_125_h_pa=vertical_velocity_125_h_pa,
            vertical_velocity_100_h_pa=vertical_velocity_100_h_pa,
            vertical_velocity_50_h_pa=vertical_velocity_50_h_pa,
            vertical_velocity_10_h_pa=vertical_velocity_10_h_pa,
            geopotential_height_1000_h_pa=geopotential_height_1000_h_pa,
            geopotential_height_950_h_pa=geopotential_height_950_h_pa,
            geopotential_height_925_h_pa=geopotential_height_925_h_pa,
            geopotential_height_900_h_pa=geopotential_height_900_h_pa,
            geopotential_height_850_h_pa=geopotential_height_850_h_pa,
            geopotential_height_800_h_pa=geopotential_height_800_h_pa,
            geopotential_height_750_h_pa=geopotential_height_750_h_pa,
            geopotential_height_700_h_pa=geopotential_height_700_h_pa,
            geopotential_height_650_h_pa=geopotential_height_650_h_pa,
            geopotential_height_600_h_pa=geopotential_height_600_h_pa,
            geopotential_height_550_h_pa=geopotential_height_550_h_pa,
            geopotential_height_500_h_pa=geopotential_height_500_h_pa,
            geopotential_height_450_h_pa=geopotential_height_450_h_pa,
            geopotential_height_400_h_pa=geopotential_height_400_h_pa,
            geopotential_height_350_h_pa=geopotential_height_350_h_pa,
            geopotential_height_300_h_pa=geopotential_height_300_h_pa,
            geopotential_height_275_h_pa=geopotential_height_275_h_pa,
            geopotential_height_250_h_pa=geopotential_height_250_h_pa,
            geopotential_height_225_h_pa=geopotential_height_225_h_pa,
            geopotential_height_200_h_pa=geopotential_height_200_h_pa,
            geopotential_height_175_h_pa=geopotential_height_175_h_pa,
            geopotential_height_150_h_pa=geopotential_height_150_h_pa,
            geopotential_height_125_h_pa=geopotential_height_125_h_pa,
            geopotential_height_100_h_pa=geopotential_height_100_h_pa,
            geopotential_height_50_h_pa=geopotential_height_50_h_pa,
            geopotential_height_10_h_pa=geopotential_height_10_h_pa,
        )

        get_v1_forecast_response_200_hourly.additional_properties = d
        return get_v1_forecast_response_200_hourly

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
