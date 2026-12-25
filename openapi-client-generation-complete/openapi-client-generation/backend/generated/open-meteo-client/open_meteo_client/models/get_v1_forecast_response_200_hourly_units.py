from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ForecastResponse200HourlyUnits")


@_attrs_define
class GetV1ForecastResponse200HourlyUnits:
    """
    Attributes:
        time (str | Unset):
        temperature_2m (str | Unset):
        temperature_2m_min (str | Unset):
        temperature_2m_max (str | Unset):
        relative_humidity_2m (str | Unset):
        dew_point_2m (str | Unset):
        apparent_temperature (str | Unset):
        precipitation_probability (str | Unset):
        precipitation (str | Unset):
        rain (str | Unset):
        showers (str | Unset):
        snowfall (str | Unset):
        snow_depth (str | Unset):
        snowfall_water_equivalent (str | Unset):
        snow_depth_water_equivalent (str | Unset):
        weather_code (str | Unset):
        pressure_msl (str | Unset):
        surface_pressure (str | Unset):
        cloud_cover (str | Unset):
        cloud_cover_low (str | Unset):
        cloud_cover_mid (str | Unset):
        cloud_cover_high (str | Unset):
        visibility (str | Unset):
        evapotranspiration (str | Unset):
        et0_fao_evapotranspiration (str | Unset):
        vapour_pressure_deficit (str | Unset):
        runoff (str | Unset):
        precipitation_type (str | Unset):
        rain_probability (str | Unset):
        snowfall_probability (str | Unset):
        freezing_rain_probability (str | Unset):
        ice_pellets_probability (str | Unset):
        thunderstorm_probability (str | Unset):
        wind_speed_10m (str | Unset):
        wind_speed_20m (str | Unset):
        wind_speed_30m (str | Unset):
        wind_speed_40m (str | Unset):
        wind_speed_50m (str | Unset):
        wind_speed_70m (str | Unset):
        wind_speed_80m (str | Unset):
        wind_speed_100m (str | Unset):
        wind_speed_120m (str | Unset):
        wind_speed_140m (str | Unset):
        wind_speed_150m (str | Unset):
        wind_speed_160m (str | Unset):
        wind_speed_180m (str | Unset):
        wind_speed_200m (str | Unset):
        wind_direction_10m (str | Unset):
        wind_direction_20m (str | Unset):
        wind_direction_30m (str | Unset):
        wind_direction_40m (str | Unset):
        wind_direction_50m (str | Unset):
        wind_direction_70m (str | Unset):
        wind_direction_80m (str | Unset):
        wind_direction_100m (str | Unset):
        wind_direction_120m (str | Unset):
        wind_direction_140m (str | Unset):
        wind_direction_150m (str | Unset):
        wind_direction_160m (str | Unset):
        wind_direction_180m (str | Unset):
        wind_direction_200m (str | Unset):
        wind_gusts_10m (str | Unset):
        temperature_20m (str | Unset):
        temperature_40m (str | Unset):
        temperature_50m (str | Unset):
        temperature_80m (str | Unset):
        temperature_100m (str | Unset):
        temperature_120m (str | Unset):
        temperature_150m (str | Unset):
        temperature_180m (str | Unset):
        temperature_200m (str | Unset):
        soil_temperature_0cm (str | Unset):
        soil_temperature_6cm (str | Unset):
        soil_temperature_18cm (str | Unset):
        soil_temperature_54cm (str | Unset):
        soil_temperature_162cm (str | Unset):
        soil_temperature_486cm (str | Unset):
        soil_temperature_1458cm (str | Unset):
        soil_temperature_0_to_7cm (str | Unset):
        soil_temperature_7_to_28cm (str | Unset):
        soil_temperature_28_to_100cm (str | Unset):
        soil_temperature_100_to_255cm (str | Unset):
        soil_temperature_0_to_10cm (str | Unset):
        soil_temperature_10_to_40cm (str | Unset):
        soil_temperature_40_to_100cm (str | Unset):
        soil_temperature_100_to_200cm (str | Unset):
        soil_temperature_10_to_35cm (str | Unset):
        soil_temperature_35_to_100cm (str | Unset):
        soil_temperature_100_to_300cm (str | Unset):
        soil_moisture_0_to_1cm (str | Unset):
        soil_moisture_1_to_3cm (str | Unset):
        soil_moisture_3_to_9cm (str | Unset):
        soil_moisture_9_to_27cm (str | Unset):
        soil_moisture_27_to_81cm (str | Unset):
        soil_moisture_81_to_243cm (str | Unset):
        soil_moisture_243_to_729cm (str | Unset):
        soil_moisture_729_to_2187cm (str | Unset):
        soil_moisture_0_to_7cm (str | Unset):
        soil_moisture_7_to_28cm (str | Unset):
        soil_moisture_28_to_100cm (str | Unset):
        soil_moisture_100_to_255cm (str | Unset):
        soil_moisture_0_to_10cm (str | Unset):
        soil_moisture_10_to_40cm (str | Unset):
        soil_moisture_40_to_100cm (str | Unset):
        soil_moisture_100_to_200cm (str | Unset):
        soil_moisture_10_to_35cm (str | Unset):
        soil_moisture_35_to_100cm (str | Unset):
        soil_moisture_100_to_300cm (str | Unset):
        uv_index (str | Unset):
        uv_index_clear_sky (str | Unset):
        is_day (str | Unset):
        sunshine_duration (str | Unset):
        wet_bulb_temperature_2m (str | Unset):
        total_column_integrated_water_vapour (str | Unset):
        cape (str | Unset):
        lifted_index (str | Unset):
        convective_inhibition (str | Unset):
        freezing_level_height (str | Unset):
        boundary_layer_height (str | Unset):
        surface_temperature (str | Unset):
        mass_density_8m (str | Unset):
        snowfall_height (str | Unset):
        convective_cloud_base (str | Unset):
        convective_cloud_top (str | Unset):
        updraft (str | Unset):
        lightning_potential (str | Unset):
        lightning_density (str | Unset):
        snow_height (str | Unset):
        roughness_length (str | Unset):
        albedo (str | Unset):
        k_index (str | Unset):
        sea_level_height_msl (str | Unset):
        sea_ice_thickness (str | Unset):
        sea_surface_temperature (str | Unset):
        ocean_current_velocity (str | Unset):
        ocean_current_direction (str | Unset):
        shortwave_radiation (str | Unset):
        direct_radiation (str | Unset):
        diffuse_radiation (str | Unset):
        direct_normal_irradiance (str | Unset):
        global_tilted_irradiance (str | Unset):
        terrestrial_radiation (str | Unset):
        shortwave_radiation_instant (str | Unset):
        direct_radiation_instant (str | Unset):
        diffuse_radiation_instant (str | Unset):
        direct_normal_irradiance_instant (str | Unset):
        global_tilted_irradiance_instant (str | Unset):
        terrestrial_radiation_instant (str | Unset):
        temperature_1000_h_pa (str | Unset):
        temperature_950_h_pa (str | Unset):
        temperature_925_h_pa (str | Unset):
        temperature_900_h_pa (str | Unset):
        temperature_850_h_pa (str | Unset):
        temperature_800_h_pa (str | Unset):
        temperature_750_h_pa (str | Unset):
        temperature_700_h_pa (str | Unset):
        temperature_650_h_pa (str | Unset):
        temperature_600_h_pa (str | Unset):
        temperature_550_h_pa (str | Unset):
        temperature_500_h_pa (str | Unset):
        temperature_450_h_pa (str | Unset):
        temperature_400_h_pa (str | Unset):
        temperature_350_h_pa (str | Unset):
        temperature_300_h_pa (str | Unset):
        temperature_275_h_pa (str | Unset):
        temperature_250_h_pa (str | Unset):
        temperature_225_h_pa (str | Unset):
        temperature_200_h_pa (str | Unset):
        temperature_175_h_pa (str | Unset):
        temperature_150_h_pa (str | Unset):
        temperature_125_h_pa (str | Unset):
        temperature_100_h_pa (str | Unset):
        temperature_50_h_pa (str | Unset):
        temperature_10_h_pa (str | Unset):
        dew_point_1000_h_pa (str | Unset):
        dew_point_950_h_pa (str | Unset):
        dew_point_925_h_pa (str | Unset):
        dew_point_900_h_pa (str | Unset):
        dew_point_850_h_pa (str | Unset):
        dew_point_800_h_pa (str | Unset):
        dew_point_750_h_pa (str | Unset):
        dew_point_700_h_pa (str | Unset):
        dew_point_650_h_pa (str | Unset):
        dew_point_600_h_pa (str | Unset):
        dew_point_550_h_pa (str | Unset):
        dew_point_500_h_pa (str | Unset):
        dew_point_450_h_pa (str | Unset):
        dew_point_400_h_pa (str | Unset):
        dew_point_350_h_pa (str | Unset):
        dew_point_300_h_pa (str | Unset):
        dew_point_275_h_pa (str | Unset):
        dew_point_250_h_pa (str | Unset):
        dew_point_225_h_pa (str | Unset):
        dew_point_200_h_pa (str | Unset):
        dew_point_175_h_pa (str | Unset):
        dew_point_150_h_pa (str | Unset):
        dew_point_125_h_pa (str | Unset):
        dew_point_100_h_pa (str | Unset):
        dew_point_50_h_pa (str | Unset):
        dew_point_10_h_pa (str | Unset):
        relative_humidity_1000_h_pa (str | Unset):
        relative_humidity_950_h_pa (str | Unset):
        relative_humidity_925_h_pa (str | Unset):
        relative_humidity_900_h_pa (str | Unset):
        relative_humidity_850_h_pa (str | Unset):
        relative_humidity_800_h_pa (str | Unset):
        relative_humidity_750_h_pa (str | Unset):
        relative_humidity_700_h_pa (str | Unset):
        relative_humidity_650_h_pa (str | Unset):
        relative_humidity_600_h_pa (str | Unset):
        relative_humidity_550_h_pa (str | Unset):
        relative_humidity_500_h_pa (str | Unset):
        relative_humidity_450_h_pa (str | Unset):
        relative_humidity_400_h_pa (str | Unset):
        relative_humidity_350_h_pa (str | Unset):
        relative_humidity_300_h_pa (str | Unset):
        relative_humidity_275_h_pa (str | Unset):
        relative_humidity_250_h_pa (str | Unset):
        relative_humidity_225_h_pa (str | Unset):
        relative_humidity_200_h_pa (str | Unset):
        relative_humidity_175_h_pa (str | Unset):
        relative_humidity_150_h_pa (str | Unset):
        relative_humidity_125_h_pa (str | Unset):
        relative_humidity_100_h_pa (str | Unset):
        relative_humidity_50_h_pa (str | Unset):
        relative_humidity_10_h_pa (str | Unset):
        cloud_cover_1000_h_pa (str | Unset):
        cloud_cover_950_h_pa (str | Unset):
        cloud_cover_925_h_pa (str | Unset):
        cloud_cover_900_h_pa (str | Unset):
        cloud_cover_850_h_pa (str | Unset):
        cloud_cover_800_h_pa (str | Unset):
        cloud_cover_750_h_pa (str | Unset):
        cloud_cover_700_h_pa (str | Unset):
        cloud_cover_650_h_pa (str | Unset):
        cloud_cover_600_h_pa (str | Unset):
        cloud_cover_550_h_pa (str | Unset):
        cloud_cover_500_h_pa (str | Unset):
        cloud_cover_450_h_pa (str | Unset):
        cloud_cover_400_h_pa (str | Unset):
        cloud_cover_350_h_pa (str | Unset):
        cloud_cover_300_h_pa (str | Unset):
        cloud_cover_275_h_pa (str | Unset):
        cloud_cover_250_h_pa (str | Unset):
        cloud_cover_225_h_pa (str | Unset):
        cloud_cover_200_h_pa (str | Unset):
        cloud_cover_175_h_pa (str | Unset):
        cloud_cover_150_h_pa (str | Unset):
        cloud_cover_125_h_pa (str | Unset):
        cloud_cover_100_h_pa (str | Unset):
        cloud_cover_50_h_pa (str | Unset):
        cloud_cover_10_h_pa (str | Unset):
        wind_speed_1000_h_pa (str | Unset):
        wind_speed_950_h_pa (str | Unset):
        wind_speed_925_h_pa (str | Unset):
        wind_speed_900_h_pa (str | Unset):
        wind_speed_850_h_pa (str | Unset):
        wind_speed_800_h_pa (str | Unset):
        wind_speed_750_h_pa (str | Unset):
        wind_speed_700_h_pa (str | Unset):
        wind_speed_650_h_pa (str | Unset):
        wind_speed_600_h_pa (str | Unset):
        wind_speed_550_h_pa (str | Unset):
        wind_speed_500_h_pa (str | Unset):
        wind_speed_450_h_pa (str | Unset):
        wind_speed_400_h_pa (str | Unset):
        wind_speed_350_h_pa (str | Unset):
        wind_speed_300_h_pa (str | Unset):
        wind_speed_275_h_pa (str | Unset):
        wind_speed_250_h_pa (str | Unset):
        wind_speed_225_h_pa (str | Unset):
        wind_speed_200_h_pa (str | Unset):
        wind_speed_175_h_pa (str | Unset):
        wind_speed_150_h_pa (str | Unset):
        wind_speed_125_h_pa (str | Unset):
        wind_speed_100_h_pa (str | Unset):
        wind_speed_50_h_pa (str | Unset):
        wind_speed_10_h_pa (str | Unset):
        wind_direction_1000_h_pa (str | Unset):
        wind_direction_950_h_pa (str | Unset):
        wind_direction_925_h_pa (str | Unset):
        wind_direction_900_h_pa (str | Unset):
        wind_direction_850_h_pa (str | Unset):
        wind_direction_800_h_pa (str | Unset):
        wind_direction_750_h_pa (str | Unset):
        wind_direction_700_h_pa (str | Unset):
        wind_direction_650_h_pa (str | Unset):
        wind_direction_600_h_pa (str | Unset):
        wind_direction_550_h_pa (str | Unset):
        wind_direction_500_h_pa (str | Unset):
        wind_direction_450_h_pa (str | Unset):
        wind_direction_400_h_pa (str | Unset):
        wind_direction_350_h_pa (str | Unset):
        wind_direction_300_h_pa (str | Unset):
        wind_direction_275_h_pa (str | Unset):
        wind_direction_250_h_pa (str | Unset):
        wind_direction_225_h_pa (str | Unset):
        wind_direction_200_h_pa (str | Unset):
        wind_direction_175_h_pa (str | Unset):
        wind_direction_150_h_pa (str | Unset):
        wind_direction_125_h_pa (str | Unset):
        wind_direction_100_h_pa (str | Unset):
        wind_direction_50_h_pa (str | Unset):
        wind_direction_10_h_pa (str | Unset):
        vertical_velocity_1000_h_pa (str | Unset):
        vertical_velocity_950_h_pa (str | Unset):
        vertical_velocity_925_h_pa (str | Unset):
        vertical_velocity_900_h_pa (str | Unset):
        vertical_velocity_850_h_pa (str | Unset):
        vertical_velocity_800_h_pa (str | Unset):
        vertical_velocity_750_h_pa (str | Unset):
        vertical_velocity_700_h_pa (str | Unset):
        vertical_velocity_650_h_pa (str | Unset):
        vertical_velocity_600_h_pa (str | Unset):
        vertical_velocity_550_h_pa (str | Unset):
        vertical_velocity_500_h_pa (str | Unset):
        vertical_velocity_450_h_pa (str | Unset):
        vertical_velocity_400_h_pa (str | Unset):
        vertical_velocity_350_h_pa (str | Unset):
        vertical_velocity_300_h_pa (str | Unset):
        vertical_velocity_275_h_pa (str | Unset):
        vertical_velocity_250_h_pa (str | Unset):
        vertical_velocity_225_h_pa (str | Unset):
        vertical_velocity_200_h_pa (str | Unset):
        vertical_velocity_175_h_pa (str | Unset):
        vertical_velocity_150_h_pa (str | Unset):
        vertical_velocity_125_h_pa (str | Unset):
        vertical_velocity_100_h_pa (str | Unset):
        vertical_velocity_50_h_pa (str | Unset):
        vertical_velocity_10_h_pa (str | Unset):
        geopotential_height_1000_h_pa (str | Unset):
        geopotential_height_950_h_pa (str | Unset):
        geopotential_height_925_h_pa (str | Unset):
        geopotential_height_900_h_pa (str | Unset):
        geopotential_height_850_h_pa (str | Unset):
        geopotential_height_800_h_pa (str | Unset):
        geopotential_height_750_h_pa (str | Unset):
        geopotential_height_700_h_pa (str | Unset):
        geopotential_height_650_h_pa (str | Unset):
        geopotential_height_600_h_pa (str | Unset):
        geopotential_height_550_h_pa (str | Unset):
        geopotential_height_500_h_pa (str | Unset):
        geopotential_height_450_h_pa (str | Unset):
        geopotential_height_400_h_pa (str | Unset):
        geopotential_height_350_h_pa (str | Unset):
        geopotential_height_300_h_pa (str | Unset):
        geopotential_height_275_h_pa (str | Unset):
        geopotential_height_250_h_pa (str | Unset):
        geopotential_height_225_h_pa (str | Unset):
        geopotential_height_200_h_pa (str | Unset):
        geopotential_height_175_h_pa (str | Unset):
        geopotential_height_150_h_pa (str | Unset):
        geopotential_height_125_h_pa (str | Unset):
        geopotential_height_100_h_pa (str | Unset):
        geopotential_height_50_h_pa (str | Unset):
        geopotential_height_10_h_pa (str | Unset):
    """

    time: str | Unset = UNSET
    temperature_2m: str | Unset = UNSET
    temperature_2m_min: str | Unset = UNSET
    temperature_2m_max: str | Unset = UNSET
    relative_humidity_2m: str | Unset = UNSET
    dew_point_2m: str | Unset = UNSET
    apparent_temperature: str | Unset = UNSET
    precipitation_probability: str | Unset = UNSET
    precipitation: str | Unset = UNSET
    rain: str | Unset = UNSET
    showers: str | Unset = UNSET
    snowfall: str | Unset = UNSET
    snow_depth: str | Unset = UNSET
    snowfall_water_equivalent: str | Unset = UNSET
    snow_depth_water_equivalent: str | Unset = UNSET
    weather_code: str | Unset = UNSET
    pressure_msl: str | Unset = UNSET
    surface_pressure: str | Unset = UNSET
    cloud_cover: str | Unset = UNSET
    cloud_cover_low: str | Unset = UNSET
    cloud_cover_mid: str | Unset = UNSET
    cloud_cover_high: str | Unset = UNSET
    visibility: str | Unset = UNSET
    evapotranspiration: str | Unset = UNSET
    et0_fao_evapotranspiration: str | Unset = UNSET
    vapour_pressure_deficit: str | Unset = UNSET
    runoff: str | Unset = UNSET
    precipitation_type: str | Unset = UNSET
    rain_probability: str | Unset = UNSET
    snowfall_probability: str | Unset = UNSET
    freezing_rain_probability: str | Unset = UNSET
    ice_pellets_probability: str | Unset = UNSET
    thunderstorm_probability: str | Unset = UNSET
    wind_speed_10m: str | Unset = UNSET
    wind_speed_20m: str | Unset = UNSET
    wind_speed_30m: str | Unset = UNSET
    wind_speed_40m: str | Unset = UNSET
    wind_speed_50m: str | Unset = UNSET
    wind_speed_70m: str | Unset = UNSET
    wind_speed_80m: str | Unset = UNSET
    wind_speed_100m: str | Unset = UNSET
    wind_speed_120m: str | Unset = UNSET
    wind_speed_140m: str | Unset = UNSET
    wind_speed_150m: str | Unset = UNSET
    wind_speed_160m: str | Unset = UNSET
    wind_speed_180m: str | Unset = UNSET
    wind_speed_200m: str | Unset = UNSET
    wind_direction_10m: str | Unset = UNSET
    wind_direction_20m: str | Unset = UNSET
    wind_direction_30m: str | Unset = UNSET
    wind_direction_40m: str | Unset = UNSET
    wind_direction_50m: str | Unset = UNSET
    wind_direction_70m: str | Unset = UNSET
    wind_direction_80m: str | Unset = UNSET
    wind_direction_100m: str | Unset = UNSET
    wind_direction_120m: str | Unset = UNSET
    wind_direction_140m: str | Unset = UNSET
    wind_direction_150m: str | Unset = UNSET
    wind_direction_160m: str | Unset = UNSET
    wind_direction_180m: str | Unset = UNSET
    wind_direction_200m: str | Unset = UNSET
    wind_gusts_10m: str | Unset = UNSET
    temperature_20m: str | Unset = UNSET
    temperature_40m: str | Unset = UNSET
    temperature_50m: str | Unset = UNSET
    temperature_80m: str | Unset = UNSET
    temperature_100m: str | Unset = UNSET
    temperature_120m: str | Unset = UNSET
    temperature_150m: str | Unset = UNSET
    temperature_180m: str | Unset = UNSET
    temperature_200m: str | Unset = UNSET
    soil_temperature_0cm: str | Unset = UNSET
    soil_temperature_6cm: str | Unset = UNSET
    soil_temperature_18cm: str | Unset = UNSET
    soil_temperature_54cm: str | Unset = UNSET
    soil_temperature_162cm: str | Unset = UNSET
    soil_temperature_486cm: str | Unset = UNSET
    soil_temperature_1458cm: str | Unset = UNSET
    soil_temperature_0_to_7cm: str | Unset = UNSET
    soil_temperature_7_to_28cm: str | Unset = UNSET
    soil_temperature_28_to_100cm: str | Unset = UNSET
    soil_temperature_100_to_255cm: str | Unset = UNSET
    soil_temperature_0_to_10cm: str | Unset = UNSET
    soil_temperature_10_to_40cm: str | Unset = UNSET
    soil_temperature_40_to_100cm: str | Unset = UNSET
    soil_temperature_100_to_200cm: str | Unset = UNSET
    soil_temperature_10_to_35cm: str | Unset = UNSET
    soil_temperature_35_to_100cm: str | Unset = UNSET
    soil_temperature_100_to_300cm: str | Unset = UNSET
    soil_moisture_0_to_1cm: str | Unset = UNSET
    soil_moisture_1_to_3cm: str | Unset = UNSET
    soil_moisture_3_to_9cm: str | Unset = UNSET
    soil_moisture_9_to_27cm: str | Unset = UNSET
    soil_moisture_27_to_81cm: str | Unset = UNSET
    soil_moisture_81_to_243cm: str | Unset = UNSET
    soil_moisture_243_to_729cm: str | Unset = UNSET
    soil_moisture_729_to_2187cm: str | Unset = UNSET
    soil_moisture_0_to_7cm: str | Unset = UNSET
    soil_moisture_7_to_28cm: str | Unset = UNSET
    soil_moisture_28_to_100cm: str | Unset = UNSET
    soil_moisture_100_to_255cm: str | Unset = UNSET
    soil_moisture_0_to_10cm: str | Unset = UNSET
    soil_moisture_10_to_40cm: str | Unset = UNSET
    soil_moisture_40_to_100cm: str | Unset = UNSET
    soil_moisture_100_to_200cm: str | Unset = UNSET
    soil_moisture_10_to_35cm: str | Unset = UNSET
    soil_moisture_35_to_100cm: str | Unset = UNSET
    soil_moisture_100_to_300cm: str | Unset = UNSET
    uv_index: str | Unset = UNSET
    uv_index_clear_sky: str | Unset = UNSET
    is_day: str | Unset = UNSET
    sunshine_duration: str | Unset = UNSET
    wet_bulb_temperature_2m: str | Unset = UNSET
    total_column_integrated_water_vapour: str | Unset = UNSET
    cape: str | Unset = UNSET
    lifted_index: str | Unset = UNSET
    convective_inhibition: str | Unset = UNSET
    freezing_level_height: str | Unset = UNSET
    boundary_layer_height: str | Unset = UNSET
    surface_temperature: str | Unset = UNSET
    mass_density_8m: str | Unset = UNSET
    snowfall_height: str | Unset = UNSET
    convective_cloud_base: str | Unset = UNSET
    convective_cloud_top: str | Unset = UNSET
    updraft: str | Unset = UNSET
    lightning_potential: str | Unset = UNSET
    lightning_density: str | Unset = UNSET
    snow_height: str | Unset = UNSET
    roughness_length: str | Unset = UNSET
    albedo: str | Unset = UNSET
    k_index: str | Unset = UNSET
    sea_level_height_msl: str | Unset = UNSET
    sea_ice_thickness: str | Unset = UNSET
    sea_surface_temperature: str | Unset = UNSET
    ocean_current_velocity: str | Unset = UNSET
    ocean_current_direction: str | Unset = UNSET
    shortwave_radiation: str | Unset = UNSET
    direct_radiation: str | Unset = UNSET
    diffuse_radiation: str | Unset = UNSET
    direct_normal_irradiance: str | Unset = UNSET
    global_tilted_irradiance: str | Unset = UNSET
    terrestrial_radiation: str | Unset = UNSET
    shortwave_radiation_instant: str | Unset = UNSET
    direct_radiation_instant: str | Unset = UNSET
    diffuse_radiation_instant: str | Unset = UNSET
    direct_normal_irradiance_instant: str | Unset = UNSET
    global_tilted_irradiance_instant: str | Unset = UNSET
    terrestrial_radiation_instant: str | Unset = UNSET
    temperature_1000_h_pa: str | Unset = UNSET
    temperature_950_h_pa: str | Unset = UNSET
    temperature_925_h_pa: str | Unset = UNSET
    temperature_900_h_pa: str | Unset = UNSET
    temperature_850_h_pa: str | Unset = UNSET
    temperature_800_h_pa: str | Unset = UNSET
    temperature_750_h_pa: str | Unset = UNSET
    temperature_700_h_pa: str | Unset = UNSET
    temperature_650_h_pa: str | Unset = UNSET
    temperature_600_h_pa: str | Unset = UNSET
    temperature_550_h_pa: str | Unset = UNSET
    temperature_500_h_pa: str | Unset = UNSET
    temperature_450_h_pa: str | Unset = UNSET
    temperature_400_h_pa: str | Unset = UNSET
    temperature_350_h_pa: str | Unset = UNSET
    temperature_300_h_pa: str | Unset = UNSET
    temperature_275_h_pa: str | Unset = UNSET
    temperature_250_h_pa: str | Unset = UNSET
    temperature_225_h_pa: str | Unset = UNSET
    temperature_200_h_pa: str | Unset = UNSET
    temperature_175_h_pa: str | Unset = UNSET
    temperature_150_h_pa: str | Unset = UNSET
    temperature_125_h_pa: str | Unset = UNSET
    temperature_100_h_pa: str | Unset = UNSET
    temperature_50_h_pa: str | Unset = UNSET
    temperature_10_h_pa: str | Unset = UNSET
    dew_point_1000_h_pa: str | Unset = UNSET
    dew_point_950_h_pa: str | Unset = UNSET
    dew_point_925_h_pa: str | Unset = UNSET
    dew_point_900_h_pa: str | Unset = UNSET
    dew_point_850_h_pa: str | Unset = UNSET
    dew_point_800_h_pa: str | Unset = UNSET
    dew_point_750_h_pa: str | Unset = UNSET
    dew_point_700_h_pa: str | Unset = UNSET
    dew_point_650_h_pa: str | Unset = UNSET
    dew_point_600_h_pa: str | Unset = UNSET
    dew_point_550_h_pa: str | Unset = UNSET
    dew_point_500_h_pa: str | Unset = UNSET
    dew_point_450_h_pa: str | Unset = UNSET
    dew_point_400_h_pa: str | Unset = UNSET
    dew_point_350_h_pa: str | Unset = UNSET
    dew_point_300_h_pa: str | Unset = UNSET
    dew_point_275_h_pa: str | Unset = UNSET
    dew_point_250_h_pa: str | Unset = UNSET
    dew_point_225_h_pa: str | Unset = UNSET
    dew_point_200_h_pa: str | Unset = UNSET
    dew_point_175_h_pa: str | Unset = UNSET
    dew_point_150_h_pa: str | Unset = UNSET
    dew_point_125_h_pa: str | Unset = UNSET
    dew_point_100_h_pa: str | Unset = UNSET
    dew_point_50_h_pa: str | Unset = UNSET
    dew_point_10_h_pa: str | Unset = UNSET
    relative_humidity_1000_h_pa: str | Unset = UNSET
    relative_humidity_950_h_pa: str | Unset = UNSET
    relative_humidity_925_h_pa: str | Unset = UNSET
    relative_humidity_900_h_pa: str | Unset = UNSET
    relative_humidity_850_h_pa: str | Unset = UNSET
    relative_humidity_800_h_pa: str | Unset = UNSET
    relative_humidity_750_h_pa: str | Unset = UNSET
    relative_humidity_700_h_pa: str | Unset = UNSET
    relative_humidity_650_h_pa: str | Unset = UNSET
    relative_humidity_600_h_pa: str | Unset = UNSET
    relative_humidity_550_h_pa: str | Unset = UNSET
    relative_humidity_500_h_pa: str | Unset = UNSET
    relative_humidity_450_h_pa: str | Unset = UNSET
    relative_humidity_400_h_pa: str | Unset = UNSET
    relative_humidity_350_h_pa: str | Unset = UNSET
    relative_humidity_300_h_pa: str | Unset = UNSET
    relative_humidity_275_h_pa: str | Unset = UNSET
    relative_humidity_250_h_pa: str | Unset = UNSET
    relative_humidity_225_h_pa: str | Unset = UNSET
    relative_humidity_200_h_pa: str | Unset = UNSET
    relative_humidity_175_h_pa: str | Unset = UNSET
    relative_humidity_150_h_pa: str | Unset = UNSET
    relative_humidity_125_h_pa: str | Unset = UNSET
    relative_humidity_100_h_pa: str | Unset = UNSET
    relative_humidity_50_h_pa: str | Unset = UNSET
    relative_humidity_10_h_pa: str | Unset = UNSET
    cloud_cover_1000_h_pa: str | Unset = UNSET
    cloud_cover_950_h_pa: str | Unset = UNSET
    cloud_cover_925_h_pa: str | Unset = UNSET
    cloud_cover_900_h_pa: str | Unset = UNSET
    cloud_cover_850_h_pa: str | Unset = UNSET
    cloud_cover_800_h_pa: str | Unset = UNSET
    cloud_cover_750_h_pa: str | Unset = UNSET
    cloud_cover_700_h_pa: str | Unset = UNSET
    cloud_cover_650_h_pa: str | Unset = UNSET
    cloud_cover_600_h_pa: str | Unset = UNSET
    cloud_cover_550_h_pa: str | Unset = UNSET
    cloud_cover_500_h_pa: str | Unset = UNSET
    cloud_cover_450_h_pa: str | Unset = UNSET
    cloud_cover_400_h_pa: str | Unset = UNSET
    cloud_cover_350_h_pa: str | Unset = UNSET
    cloud_cover_300_h_pa: str | Unset = UNSET
    cloud_cover_275_h_pa: str | Unset = UNSET
    cloud_cover_250_h_pa: str | Unset = UNSET
    cloud_cover_225_h_pa: str | Unset = UNSET
    cloud_cover_200_h_pa: str | Unset = UNSET
    cloud_cover_175_h_pa: str | Unset = UNSET
    cloud_cover_150_h_pa: str | Unset = UNSET
    cloud_cover_125_h_pa: str | Unset = UNSET
    cloud_cover_100_h_pa: str | Unset = UNSET
    cloud_cover_50_h_pa: str | Unset = UNSET
    cloud_cover_10_h_pa: str | Unset = UNSET
    wind_speed_1000_h_pa: str | Unset = UNSET
    wind_speed_950_h_pa: str | Unset = UNSET
    wind_speed_925_h_pa: str | Unset = UNSET
    wind_speed_900_h_pa: str | Unset = UNSET
    wind_speed_850_h_pa: str | Unset = UNSET
    wind_speed_800_h_pa: str | Unset = UNSET
    wind_speed_750_h_pa: str | Unset = UNSET
    wind_speed_700_h_pa: str | Unset = UNSET
    wind_speed_650_h_pa: str | Unset = UNSET
    wind_speed_600_h_pa: str | Unset = UNSET
    wind_speed_550_h_pa: str | Unset = UNSET
    wind_speed_500_h_pa: str | Unset = UNSET
    wind_speed_450_h_pa: str | Unset = UNSET
    wind_speed_400_h_pa: str | Unset = UNSET
    wind_speed_350_h_pa: str | Unset = UNSET
    wind_speed_300_h_pa: str | Unset = UNSET
    wind_speed_275_h_pa: str | Unset = UNSET
    wind_speed_250_h_pa: str | Unset = UNSET
    wind_speed_225_h_pa: str | Unset = UNSET
    wind_speed_200_h_pa: str | Unset = UNSET
    wind_speed_175_h_pa: str | Unset = UNSET
    wind_speed_150_h_pa: str | Unset = UNSET
    wind_speed_125_h_pa: str | Unset = UNSET
    wind_speed_100_h_pa: str | Unset = UNSET
    wind_speed_50_h_pa: str | Unset = UNSET
    wind_speed_10_h_pa: str | Unset = UNSET
    wind_direction_1000_h_pa: str | Unset = UNSET
    wind_direction_950_h_pa: str | Unset = UNSET
    wind_direction_925_h_pa: str | Unset = UNSET
    wind_direction_900_h_pa: str | Unset = UNSET
    wind_direction_850_h_pa: str | Unset = UNSET
    wind_direction_800_h_pa: str | Unset = UNSET
    wind_direction_750_h_pa: str | Unset = UNSET
    wind_direction_700_h_pa: str | Unset = UNSET
    wind_direction_650_h_pa: str | Unset = UNSET
    wind_direction_600_h_pa: str | Unset = UNSET
    wind_direction_550_h_pa: str | Unset = UNSET
    wind_direction_500_h_pa: str | Unset = UNSET
    wind_direction_450_h_pa: str | Unset = UNSET
    wind_direction_400_h_pa: str | Unset = UNSET
    wind_direction_350_h_pa: str | Unset = UNSET
    wind_direction_300_h_pa: str | Unset = UNSET
    wind_direction_275_h_pa: str | Unset = UNSET
    wind_direction_250_h_pa: str | Unset = UNSET
    wind_direction_225_h_pa: str | Unset = UNSET
    wind_direction_200_h_pa: str | Unset = UNSET
    wind_direction_175_h_pa: str | Unset = UNSET
    wind_direction_150_h_pa: str | Unset = UNSET
    wind_direction_125_h_pa: str | Unset = UNSET
    wind_direction_100_h_pa: str | Unset = UNSET
    wind_direction_50_h_pa: str | Unset = UNSET
    wind_direction_10_h_pa: str | Unset = UNSET
    vertical_velocity_1000_h_pa: str | Unset = UNSET
    vertical_velocity_950_h_pa: str | Unset = UNSET
    vertical_velocity_925_h_pa: str | Unset = UNSET
    vertical_velocity_900_h_pa: str | Unset = UNSET
    vertical_velocity_850_h_pa: str | Unset = UNSET
    vertical_velocity_800_h_pa: str | Unset = UNSET
    vertical_velocity_750_h_pa: str | Unset = UNSET
    vertical_velocity_700_h_pa: str | Unset = UNSET
    vertical_velocity_650_h_pa: str | Unset = UNSET
    vertical_velocity_600_h_pa: str | Unset = UNSET
    vertical_velocity_550_h_pa: str | Unset = UNSET
    vertical_velocity_500_h_pa: str | Unset = UNSET
    vertical_velocity_450_h_pa: str | Unset = UNSET
    vertical_velocity_400_h_pa: str | Unset = UNSET
    vertical_velocity_350_h_pa: str | Unset = UNSET
    vertical_velocity_300_h_pa: str | Unset = UNSET
    vertical_velocity_275_h_pa: str | Unset = UNSET
    vertical_velocity_250_h_pa: str | Unset = UNSET
    vertical_velocity_225_h_pa: str | Unset = UNSET
    vertical_velocity_200_h_pa: str | Unset = UNSET
    vertical_velocity_175_h_pa: str | Unset = UNSET
    vertical_velocity_150_h_pa: str | Unset = UNSET
    vertical_velocity_125_h_pa: str | Unset = UNSET
    vertical_velocity_100_h_pa: str | Unset = UNSET
    vertical_velocity_50_h_pa: str | Unset = UNSET
    vertical_velocity_10_h_pa: str | Unset = UNSET
    geopotential_height_1000_h_pa: str | Unset = UNSET
    geopotential_height_950_h_pa: str | Unset = UNSET
    geopotential_height_925_h_pa: str | Unset = UNSET
    geopotential_height_900_h_pa: str | Unset = UNSET
    geopotential_height_850_h_pa: str | Unset = UNSET
    geopotential_height_800_h_pa: str | Unset = UNSET
    geopotential_height_750_h_pa: str | Unset = UNSET
    geopotential_height_700_h_pa: str | Unset = UNSET
    geopotential_height_650_h_pa: str | Unset = UNSET
    geopotential_height_600_h_pa: str | Unset = UNSET
    geopotential_height_550_h_pa: str | Unset = UNSET
    geopotential_height_500_h_pa: str | Unset = UNSET
    geopotential_height_450_h_pa: str | Unset = UNSET
    geopotential_height_400_h_pa: str | Unset = UNSET
    geopotential_height_350_h_pa: str | Unset = UNSET
    geopotential_height_300_h_pa: str | Unset = UNSET
    geopotential_height_275_h_pa: str | Unset = UNSET
    geopotential_height_250_h_pa: str | Unset = UNSET
    geopotential_height_225_h_pa: str | Unset = UNSET
    geopotential_height_200_h_pa: str | Unset = UNSET
    geopotential_height_175_h_pa: str | Unset = UNSET
    geopotential_height_150_h_pa: str | Unset = UNSET
    geopotential_height_125_h_pa: str | Unset = UNSET
    geopotential_height_100_h_pa: str | Unset = UNSET
    geopotential_height_50_h_pa: str | Unset = UNSET
    geopotential_height_10_h_pa: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        temperature_2m = self.temperature_2m

        temperature_2m_min = self.temperature_2m_min

        temperature_2m_max = self.temperature_2m_max

        relative_humidity_2m = self.relative_humidity_2m

        dew_point_2m = self.dew_point_2m

        apparent_temperature = self.apparent_temperature

        precipitation_probability = self.precipitation_probability

        precipitation = self.precipitation

        rain = self.rain

        showers = self.showers

        snowfall = self.snowfall

        snow_depth = self.snow_depth

        snowfall_water_equivalent = self.snowfall_water_equivalent

        snow_depth_water_equivalent = self.snow_depth_water_equivalent

        weather_code = self.weather_code

        pressure_msl = self.pressure_msl

        surface_pressure = self.surface_pressure

        cloud_cover = self.cloud_cover

        cloud_cover_low = self.cloud_cover_low

        cloud_cover_mid = self.cloud_cover_mid

        cloud_cover_high = self.cloud_cover_high

        visibility = self.visibility

        evapotranspiration = self.evapotranspiration

        et0_fao_evapotranspiration = self.et0_fao_evapotranspiration

        vapour_pressure_deficit = self.vapour_pressure_deficit

        runoff = self.runoff

        precipitation_type = self.precipitation_type

        rain_probability = self.rain_probability

        snowfall_probability = self.snowfall_probability

        freezing_rain_probability = self.freezing_rain_probability

        ice_pellets_probability = self.ice_pellets_probability

        thunderstorm_probability = self.thunderstorm_probability

        wind_speed_10m = self.wind_speed_10m

        wind_speed_20m = self.wind_speed_20m

        wind_speed_30m = self.wind_speed_30m

        wind_speed_40m = self.wind_speed_40m

        wind_speed_50m = self.wind_speed_50m

        wind_speed_70m = self.wind_speed_70m

        wind_speed_80m = self.wind_speed_80m

        wind_speed_100m = self.wind_speed_100m

        wind_speed_120m = self.wind_speed_120m

        wind_speed_140m = self.wind_speed_140m

        wind_speed_150m = self.wind_speed_150m

        wind_speed_160m = self.wind_speed_160m

        wind_speed_180m = self.wind_speed_180m

        wind_speed_200m = self.wind_speed_200m

        wind_direction_10m = self.wind_direction_10m

        wind_direction_20m = self.wind_direction_20m

        wind_direction_30m = self.wind_direction_30m

        wind_direction_40m = self.wind_direction_40m

        wind_direction_50m = self.wind_direction_50m

        wind_direction_70m = self.wind_direction_70m

        wind_direction_80m = self.wind_direction_80m

        wind_direction_100m = self.wind_direction_100m

        wind_direction_120m = self.wind_direction_120m

        wind_direction_140m = self.wind_direction_140m

        wind_direction_150m = self.wind_direction_150m

        wind_direction_160m = self.wind_direction_160m

        wind_direction_180m = self.wind_direction_180m

        wind_direction_200m = self.wind_direction_200m

        wind_gusts_10m = self.wind_gusts_10m

        temperature_20m = self.temperature_20m

        temperature_40m = self.temperature_40m

        temperature_50m = self.temperature_50m

        temperature_80m = self.temperature_80m

        temperature_100m = self.temperature_100m

        temperature_120m = self.temperature_120m

        temperature_150m = self.temperature_150m

        temperature_180m = self.temperature_180m

        temperature_200m = self.temperature_200m

        soil_temperature_0cm = self.soil_temperature_0cm

        soil_temperature_6cm = self.soil_temperature_6cm

        soil_temperature_18cm = self.soil_temperature_18cm

        soil_temperature_54cm = self.soil_temperature_54cm

        soil_temperature_162cm = self.soil_temperature_162cm

        soil_temperature_486cm = self.soil_temperature_486cm

        soil_temperature_1458cm = self.soil_temperature_1458cm

        soil_temperature_0_to_7cm = self.soil_temperature_0_to_7cm

        soil_temperature_7_to_28cm = self.soil_temperature_7_to_28cm

        soil_temperature_28_to_100cm = self.soil_temperature_28_to_100cm

        soil_temperature_100_to_255cm = self.soil_temperature_100_to_255cm

        soil_temperature_0_to_10cm = self.soil_temperature_0_to_10cm

        soil_temperature_10_to_40cm = self.soil_temperature_10_to_40cm

        soil_temperature_40_to_100cm = self.soil_temperature_40_to_100cm

        soil_temperature_100_to_200cm = self.soil_temperature_100_to_200cm

        soil_temperature_10_to_35cm = self.soil_temperature_10_to_35cm

        soil_temperature_35_to_100cm = self.soil_temperature_35_to_100cm

        soil_temperature_100_to_300cm = self.soil_temperature_100_to_300cm

        soil_moisture_0_to_1cm = self.soil_moisture_0_to_1cm

        soil_moisture_1_to_3cm = self.soil_moisture_1_to_3cm

        soil_moisture_3_to_9cm = self.soil_moisture_3_to_9cm

        soil_moisture_9_to_27cm = self.soil_moisture_9_to_27cm

        soil_moisture_27_to_81cm = self.soil_moisture_27_to_81cm

        soil_moisture_81_to_243cm = self.soil_moisture_81_to_243cm

        soil_moisture_243_to_729cm = self.soil_moisture_243_to_729cm

        soil_moisture_729_to_2187cm = self.soil_moisture_729_to_2187cm

        soil_moisture_0_to_7cm = self.soil_moisture_0_to_7cm

        soil_moisture_7_to_28cm = self.soil_moisture_7_to_28cm

        soil_moisture_28_to_100cm = self.soil_moisture_28_to_100cm

        soil_moisture_100_to_255cm = self.soil_moisture_100_to_255cm

        soil_moisture_0_to_10cm = self.soil_moisture_0_to_10cm

        soil_moisture_10_to_40cm = self.soil_moisture_10_to_40cm

        soil_moisture_40_to_100cm = self.soil_moisture_40_to_100cm

        soil_moisture_100_to_200cm = self.soil_moisture_100_to_200cm

        soil_moisture_10_to_35cm = self.soil_moisture_10_to_35cm

        soil_moisture_35_to_100cm = self.soil_moisture_35_to_100cm

        soil_moisture_100_to_300cm = self.soil_moisture_100_to_300cm

        uv_index = self.uv_index

        uv_index_clear_sky = self.uv_index_clear_sky

        is_day = self.is_day

        sunshine_duration = self.sunshine_duration

        wet_bulb_temperature_2m = self.wet_bulb_temperature_2m

        total_column_integrated_water_vapour = self.total_column_integrated_water_vapour

        cape = self.cape

        lifted_index = self.lifted_index

        convective_inhibition = self.convective_inhibition

        freezing_level_height = self.freezing_level_height

        boundary_layer_height = self.boundary_layer_height

        surface_temperature = self.surface_temperature

        mass_density_8m = self.mass_density_8m

        snowfall_height = self.snowfall_height

        convective_cloud_base = self.convective_cloud_base

        convective_cloud_top = self.convective_cloud_top

        updraft = self.updraft

        lightning_potential = self.lightning_potential

        lightning_density = self.lightning_density

        snow_height = self.snow_height

        roughness_length = self.roughness_length

        albedo = self.albedo

        k_index = self.k_index

        sea_level_height_msl = self.sea_level_height_msl

        sea_ice_thickness = self.sea_ice_thickness

        sea_surface_temperature = self.sea_surface_temperature

        ocean_current_velocity = self.ocean_current_velocity

        ocean_current_direction = self.ocean_current_direction

        shortwave_radiation = self.shortwave_radiation

        direct_radiation = self.direct_radiation

        diffuse_radiation = self.diffuse_radiation

        direct_normal_irradiance = self.direct_normal_irradiance

        global_tilted_irradiance = self.global_tilted_irradiance

        terrestrial_radiation = self.terrestrial_radiation

        shortwave_radiation_instant = self.shortwave_radiation_instant

        direct_radiation_instant = self.direct_radiation_instant

        diffuse_radiation_instant = self.diffuse_radiation_instant

        direct_normal_irradiance_instant = self.direct_normal_irradiance_instant

        global_tilted_irradiance_instant = self.global_tilted_irradiance_instant

        terrestrial_radiation_instant = self.terrestrial_radiation_instant

        temperature_1000_h_pa = self.temperature_1000_h_pa

        temperature_950_h_pa = self.temperature_950_h_pa

        temperature_925_h_pa = self.temperature_925_h_pa

        temperature_900_h_pa = self.temperature_900_h_pa

        temperature_850_h_pa = self.temperature_850_h_pa

        temperature_800_h_pa = self.temperature_800_h_pa

        temperature_750_h_pa = self.temperature_750_h_pa

        temperature_700_h_pa = self.temperature_700_h_pa

        temperature_650_h_pa = self.temperature_650_h_pa

        temperature_600_h_pa = self.temperature_600_h_pa

        temperature_550_h_pa = self.temperature_550_h_pa

        temperature_500_h_pa = self.temperature_500_h_pa

        temperature_450_h_pa = self.temperature_450_h_pa

        temperature_400_h_pa = self.temperature_400_h_pa

        temperature_350_h_pa = self.temperature_350_h_pa

        temperature_300_h_pa = self.temperature_300_h_pa

        temperature_275_h_pa = self.temperature_275_h_pa

        temperature_250_h_pa = self.temperature_250_h_pa

        temperature_225_h_pa = self.temperature_225_h_pa

        temperature_200_h_pa = self.temperature_200_h_pa

        temperature_175_h_pa = self.temperature_175_h_pa

        temperature_150_h_pa = self.temperature_150_h_pa

        temperature_125_h_pa = self.temperature_125_h_pa

        temperature_100_h_pa = self.temperature_100_h_pa

        temperature_50_h_pa = self.temperature_50_h_pa

        temperature_10_h_pa = self.temperature_10_h_pa

        dew_point_1000_h_pa = self.dew_point_1000_h_pa

        dew_point_950_h_pa = self.dew_point_950_h_pa

        dew_point_925_h_pa = self.dew_point_925_h_pa

        dew_point_900_h_pa = self.dew_point_900_h_pa

        dew_point_850_h_pa = self.dew_point_850_h_pa

        dew_point_800_h_pa = self.dew_point_800_h_pa

        dew_point_750_h_pa = self.dew_point_750_h_pa

        dew_point_700_h_pa = self.dew_point_700_h_pa

        dew_point_650_h_pa = self.dew_point_650_h_pa

        dew_point_600_h_pa = self.dew_point_600_h_pa

        dew_point_550_h_pa = self.dew_point_550_h_pa

        dew_point_500_h_pa = self.dew_point_500_h_pa

        dew_point_450_h_pa = self.dew_point_450_h_pa

        dew_point_400_h_pa = self.dew_point_400_h_pa

        dew_point_350_h_pa = self.dew_point_350_h_pa

        dew_point_300_h_pa = self.dew_point_300_h_pa

        dew_point_275_h_pa = self.dew_point_275_h_pa

        dew_point_250_h_pa = self.dew_point_250_h_pa

        dew_point_225_h_pa = self.dew_point_225_h_pa

        dew_point_200_h_pa = self.dew_point_200_h_pa

        dew_point_175_h_pa = self.dew_point_175_h_pa

        dew_point_150_h_pa = self.dew_point_150_h_pa

        dew_point_125_h_pa = self.dew_point_125_h_pa

        dew_point_100_h_pa = self.dew_point_100_h_pa

        dew_point_50_h_pa = self.dew_point_50_h_pa

        dew_point_10_h_pa = self.dew_point_10_h_pa

        relative_humidity_1000_h_pa = self.relative_humidity_1000_h_pa

        relative_humidity_950_h_pa = self.relative_humidity_950_h_pa

        relative_humidity_925_h_pa = self.relative_humidity_925_h_pa

        relative_humidity_900_h_pa = self.relative_humidity_900_h_pa

        relative_humidity_850_h_pa = self.relative_humidity_850_h_pa

        relative_humidity_800_h_pa = self.relative_humidity_800_h_pa

        relative_humidity_750_h_pa = self.relative_humidity_750_h_pa

        relative_humidity_700_h_pa = self.relative_humidity_700_h_pa

        relative_humidity_650_h_pa = self.relative_humidity_650_h_pa

        relative_humidity_600_h_pa = self.relative_humidity_600_h_pa

        relative_humidity_550_h_pa = self.relative_humidity_550_h_pa

        relative_humidity_500_h_pa = self.relative_humidity_500_h_pa

        relative_humidity_450_h_pa = self.relative_humidity_450_h_pa

        relative_humidity_400_h_pa = self.relative_humidity_400_h_pa

        relative_humidity_350_h_pa = self.relative_humidity_350_h_pa

        relative_humidity_300_h_pa = self.relative_humidity_300_h_pa

        relative_humidity_275_h_pa = self.relative_humidity_275_h_pa

        relative_humidity_250_h_pa = self.relative_humidity_250_h_pa

        relative_humidity_225_h_pa = self.relative_humidity_225_h_pa

        relative_humidity_200_h_pa = self.relative_humidity_200_h_pa

        relative_humidity_175_h_pa = self.relative_humidity_175_h_pa

        relative_humidity_150_h_pa = self.relative_humidity_150_h_pa

        relative_humidity_125_h_pa = self.relative_humidity_125_h_pa

        relative_humidity_100_h_pa = self.relative_humidity_100_h_pa

        relative_humidity_50_h_pa = self.relative_humidity_50_h_pa

        relative_humidity_10_h_pa = self.relative_humidity_10_h_pa

        cloud_cover_1000_h_pa = self.cloud_cover_1000_h_pa

        cloud_cover_950_h_pa = self.cloud_cover_950_h_pa

        cloud_cover_925_h_pa = self.cloud_cover_925_h_pa

        cloud_cover_900_h_pa = self.cloud_cover_900_h_pa

        cloud_cover_850_h_pa = self.cloud_cover_850_h_pa

        cloud_cover_800_h_pa = self.cloud_cover_800_h_pa

        cloud_cover_750_h_pa = self.cloud_cover_750_h_pa

        cloud_cover_700_h_pa = self.cloud_cover_700_h_pa

        cloud_cover_650_h_pa = self.cloud_cover_650_h_pa

        cloud_cover_600_h_pa = self.cloud_cover_600_h_pa

        cloud_cover_550_h_pa = self.cloud_cover_550_h_pa

        cloud_cover_500_h_pa = self.cloud_cover_500_h_pa

        cloud_cover_450_h_pa = self.cloud_cover_450_h_pa

        cloud_cover_400_h_pa = self.cloud_cover_400_h_pa

        cloud_cover_350_h_pa = self.cloud_cover_350_h_pa

        cloud_cover_300_h_pa = self.cloud_cover_300_h_pa

        cloud_cover_275_h_pa = self.cloud_cover_275_h_pa

        cloud_cover_250_h_pa = self.cloud_cover_250_h_pa

        cloud_cover_225_h_pa = self.cloud_cover_225_h_pa

        cloud_cover_200_h_pa = self.cloud_cover_200_h_pa

        cloud_cover_175_h_pa = self.cloud_cover_175_h_pa

        cloud_cover_150_h_pa = self.cloud_cover_150_h_pa

        cloud_cover_125_h_pa = self.cloud_cover_125_h_pa

        cloud_cover_100_h_pa = self.cloud_cover_100_h_pa

        cloud_cover_50_h_pa = self.cloud_cover_50_h_pa

        cloud_cover_10_h_pa = self.cloud_cover_10_h_pa

        wind_speed_1000_h_pa = self.wind_speed_1000_h_pa

        wind_speed_950_h_pa = self.wind_speed_950_h_pa

        wind_speed_925_h_pa = self.wind_speed_925_h_pa

        wind_speed_900_h_pa = self.wind_speed_900_h_pa

        wind_speed_850_h_pa = self.wind_speed_850_h_pa

        wind_speed_800_h_pa = self.wind_speed_800_h_pa

        wind_speed_750_h_pa = self.wind_speed_750_h_pa

        wind_speed_700_h_pa = self.wind_speed_700_h_pa

        wind_speed_650_h_pa = self.wind_speed_650_h_pa

        wind_speed_600_h_pa = self.wind_speed_600_h_pa

        wind_speed_550_h_pa = self.wind_speed_550_h_pa

        wind_speed_500_h_pa = self.wind_speed_500_h_pa

        wind_speed_450_h_pa = self.wind_speed_450_h_pa

        wind_speed_400_h_pa = self.wind_speed_400_h_pa

        wind_speed_350_h_pa = self.wind_speed_350_h_pa

        wind_speed_300_h_pa = self.wind_speed_300_h_pa

        wind_speed_275_h_pa = self.wind_speed_275_h_pa

        wind_speed_250_h_pa = self.wind_speed_250_h_pa

        wind_speed_225_h_pa = self.wind_speed_225_h_pa

        wind_speed_200_h_pa = self.wind_speed_200_h_pa

        wind_speed_175_h_pa = self.wind_speed_175_h_pa

        wind_speed_150_h_pa = self.wind_speed_150_h_pa

        wind_speed_125_h_pa = self.wind_speed_125_h_pa

        wind_speed_100_h_pa = self.wind_speed_100_h_pa

        wind_speed_50_h_pa = self.wind_speed_50_h_pa

        wind_speed_10_h_pa = self.wind_speed_10_h_pa

        wind_direction_1000_h_pa = self.wind_direction_1000_h_pa

        wind_direction_950_h_pa = self.wind_direction_950_h_pa

        wind_direction_925_h_pa = self.wind_direction_925_h_pa

        wind_direction_900_h_pa = self.wind_direction_900_h_pa

        wind_direction_850_h_pa = self.wind_direction_850_h_pa

        wind_direction_800_h_pa = self.wind_direction_800_h_pa

        wind_direction_750_h_pa = self.wind_direction_750_h_pa

        wind_direction_700_h_pa = self.wind_direction_700_h_pa

        wind_direction_650_h_pa = self.wind_direction_650_h_pa

        wind_direction_600_h_pa = self.wind_direction_600_h_pa

        wind_direction_550_h_pa = self.wind_direction_550_h_pa

        wind_direction_500_h_pa = self.wind_direction_500_h_pa

        wind_direction_450_h_pa = self.wind_direction_450_h_pa

        wind_direction_400_h_pa = self.wind_direction_400_h_pa

        wind_direction_350_h_pa = self.wind_direction_350_h_pa

        wind_direction_300_h_pa = self.wind_direction_300_h_pa

        wind_direction_275_h_pa = self.wind_direction_275_h_pa

        wind_direction_250_h_pa = self.wind_direction_250_h_pa

        wind_direction_225_h_pa = self.wind_direction_225_h_pa

        wind_direction_200_h_pa = self.wind_direction_200_h_pa

        wind_direction_175_h_pa = self.wind_direction_175_h_pa

        wind_direction_150_h_pa = self.wind_direction_150_h_pa

        wind_direction_125_h_pa = self.wind_direction_125_h_pa

        wind_direction_100_h_pa = self.wind_direction_100_h_pa

        wind_direction_50_h_pa = self.wind_direction_50_h_pa

        wind_direction_10_h_pa = self.wind_direction_10_h_pa

        vertical_velocity_1000_h_pa = self.vertical_velocity_1000_h_pa

        vertical_velocity_950_h_pa = self.vertical_velocity_950_h_pa

        vertical_velocity_925_h_pa = self.vertical_velocity_925_h_pa

        vertical_velocity_900_h_pa = self.vertical_velocity_900_h_pa

        vertical_velocity_850_h_pa = self.vertical_velocity_850_h_pa

        vertical_velocity_800_h_pa = self.vertical_velocity_800_h_pa

        vertical_velocity_750_h_pa = self.vertical_velocity_750_h_pa

        vertical_velocity_700_h_pa = self.vertical_velocity_700_h_pa

        vertical_velocity_650_h_pa = self.vertical_velocity_650_h_pa

        vertical_velocity_600_h_pa = self.vertical_velocity_600_h_pa

        vertical_velocity_550_h_pa = self.vertical_velocity_550_h_pa

        vertical_velocity_500_h_pa = self.vertical_velocity_500_h_pa

        vertical_velocity_450_h_pa = self.vertical_velocity_450_h_pa

        vertical_velocity_400_h_pa = self.vertical_velocity_400_h_pa

        vertical_velocity_350_h_pa = self.vertical_velocity_350_h_pa

        vertical_velocity_300_h_pa = self.vertical_velocity_300_h_pa

        vertical_velocity_275_h_pa = self.vertical_velocity_275_h_pa

        vertical_velocity_250_h_pa = self.vertical_velocity_250_h_pa

        vertical_velocity_225_h_pa = self.vertical_velocity_225_h_pa

        vertical_velocity_200_h_pa = self.vertical_velocity_200_h_pa

        vertical_velocity_175_h_pa = self.vertical_velocity_175_h_pa

        vertical_velocity_150_h_pa = self.vertical_velocity_150_h_pa

        vertical_velocity_125_h_pa = self.vertical_velocity_125_h_pa

        vertical_velocity_100_h_pa = self.vertical_velocity_100_h_pa

        vertical_velocity_50_h_pa = self.vertical_velocity_50_h_pa

        vertical_velocity_10_h_pa = self.vertical_velocity_10_h_pa

        geopotential_height_1000_h_pa = self.geopotential_height_1000_h_pa

        geopotential_height_950_h_pa = self.geopotential_height_950_h_pa

        geopotential_height_925_h_pa = self.geopotential_height_925_h_pa

        geopotential_height_900_h_pa = self.geopotential_height_900_h_pa

        geopotential_height_850_h_pa = self.geopotential_height_850_h_pa

        geopotential_height_800_h_pa = self.geopotential_height_800_h_pa

        geopotential_height_750_h_pa = self.geopotential_height_750_h_pa

        geopotential_height_700_h_pa = self.geopotential_height_700_h_pa

        geopotential_height_650_h_pa = self.geopotential_height_650_h_pa

        geopotential_height_600_h_pa = self.geopotential_height_600_h_pa

        geopotential_height_550_h_pa = self.geopotential_height_550_h_pa

        geopotential_height_500_h_pa = self.geopotential_height_500_h_pa

        geopotential_height_450_h_pa = self.geopotential_height_450_h_pa

        geopotential_height_400_h_pa = self.geopotential_height_400_h_pa

        geopotential_height_350_h_pa = self.geopotential_height_350_h_pa

        geopotential_height_300_h_pa = self.geopotential_height_300_h_pa

        geopotential_height_275_h_pa = self.geopotential_height_275_h_pa

        geopotential_height_250_h_pa = self.geopotential_height_250_h_pa

        geopotential_height_225_h_pa = self.geopotential_height_225_h_pa

        geopotential_height_200_h_pa = self.geopotential_height_200_h_pa

        geopotential_height_175_h_pa = self.geopotential_height_175_h_pa

        geopotential_height_150_h_pa = self.geopotential_height_150_h_pa

        geopotential_height_125_h_pa = self.geopotential_height_125_h_pa

        geopotential_height_100_h_pa = self.geopotential_height_100_h_pa

        geopotential_height_50_h_pa = self.geopotential_height_50_h_pa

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
        time = d.pop("time", UNSET)

        temperature_2m = d.pop("temperature_2m", UNSET)

        temperature_2m_min = d.pop("temperature_2m_min", UNSET)

        temperature_2m_max = d.pop("temperature_2m_max", UNSET)

        relative_humidity_2m = d.pop("relative_humidity_2m", UNSET)

        dew_point_2m = d.pop("dew_point_2m", UNSET)

        apparent_temperature = d.pop("apparent_temperature", UNSET)

        precipitation_probability = d.pop("precipitation_probability", UNSET)

        precipitation = d.pop("precipitation", UNSET)

        rain = d.pop("rain", UNSET)

        showers = d.pop("showers", UNSET)

        snowfall = d.pop("snowfall", UNSET)

        snow_depth = d.pop("snow_depth", UNSET)

        snowfall_water_equivalent = d.pop("snowfall_water_equivalent", UNSET)

        snow_depth_water_equivalent = d.pop("snow_depth_water_equivalent", UNSET)

        weather_code = d.pop("weather_code", UNSET)

        pressure_msl = d.pop("pressure_msl", UNSET)

        surface_pressure = d.pop("surface_pressure", UNSET)

        cloud_cover = d.pop("cloud_cover", UNSET)

        cloud_cover_low = d.pop("cloud_cover_low", UNSET)

        cloud_cover_mid = d.pop("cloud_cover_mid", UNSET)

        cloud_cover_high = d.pop("cloud_cover_high", UNSET)

        visibility = d.pop("visibility", UNSET)

        evapotranspiration = d.pop("evapotranspiration", UNSET)

        et0_fao_evapotranspiration = d.pop("et0_fao_evapotranspiration", UNSET)

        vapour_pressure_deficit = d.pop("vapour_pressure_deficit", UNSET)

        runoff = d.pop("runoff", UNSET)

        precipitation_type = d.pop("precipitation_type", UNSET)

        rain_probability = d.pop("rain_probability", UNSET)

        snowfall_probability = d.pop("snowfall_probability", UNSET)

        freezing_rain_probability = d.pop("freezing_rain_probability", UNSET)

        ice_pellets_probability = d.pop("ice_pellets_probability", UNSET)

        thunderstorm_probability = d.pop("thunderstorm_probability", UNSET)

        wind_speed_10m = d.pop("wind_speed_10m", UNSET)

        wind_speed_20m = d.pop("wind_speed_20m", UNSET)

        wind_speed_30m = d.pop("wind_speed_30m", UNSET)

        wind_speed_40m = d.pop("wind_speed_40m", UNSET)

        wind_speed_50m = d.pop("wind_speed_50m", UNSET)

        wind_speed_70m = d.pop("wind_speed_70m", UNSET)

        wind_speed_80m = d.pop("wind_speed_80m", UNSET)

        wind_speed_100m = d.pop("wind_speed_100m", UNSET)

        wind_speed_120m = d.pop("wind_speed_120m", UNSET)

        wind_speed_140m = d.pop("wind_speed_140m", UNSET)

        wind_speed_150m = d.pop("wind_speed_150m", UNSET)

        wind_speed_160m = d.pop("wind_speed_160m", UNSET)

        wind_speed_180m = d.pop("wind_speed_180m", UNSET)

        wind_speed_200m = d.pop("wind_speed_200m", UNSET)

        wind_direction_10m = d.pop("wind_direction_10m", UNSET)

        wind_direction_20m = d.pop("wind_direction_20m", UNSET)

        wind_direction_30m = d.pop("wind_direction_30m", UNSET)

        wind_direction_40m = d.pop("wind_direction_40m", UNSET)

        wind_direction_50m = d.pop("wind_direction_50m", UNSET)

        wind_direction_70m = d.pop("wind_direction_70m", UNSET)

        wind_direction_80m = d.pop("wind_direction_80m", UNSET)

        wind_direction_100m = d.pop("wind_direction_100m", UNSET)

        wind_direction_120m = d.pop("wind_direction_120m", UNSET)

        wind_direction_140m = d.pop("wind_direction_140m", UNSET)

        wind_direction_150m = d.pop("wind_direction_150m", UNSET)

        wind_direction_160m = d.pop("wind_direction_160m", UNSET)

        wind_direction_180m = d.pop("wind_direction_180m", UNSET)

        wind_direction_200m = d.pop("wind_direction_200m", UNSET)

        wind_gusts_10m = d.pop("wind_gusts_10m", UNSET)

        temperature_20m = d.pop("temperature_20m", UNSET)

        temperature_40m = d.pop("temperature_40m", UNSET)

        temperature_50m = d.pop("temperature_50m", UNSET)

        temperature_80m = d.pop("temperature_80m", UNSET)

        temperature_100m = d.pop("temperature_100m", UNSET)

        temperature_120m = d.pop("temperature_120m", UNSET)

        temperature_150m = d.pop("temperature_150m", UNSET)

        temperature_180m = d.pop("temperature_180m", UNSET)

        temperature_200m = d.pop("temperature_200m", UNSET)

        soil_temperature_0cm = d.pop("soil_temperature_0cm", UNSET)

        soil_temperature_6cm = d.pop("soil_temperature_6cm", UNSET)

        soil_temperature_18cm = d.pop("soil_temperature_18cm", UNSET)

        soil_temperature_54cm = d.pop("soil_temperature_54cm", UNSET)

        soil_temperature_162cm = d.pop("soil_temperature_162cm", UNSET)

        soil_temperature_486cm = d.pop("soil_temperature_486cm", UNSET)

        soil_temperature_1458cm = d.pop("soil_temperature_1458cm", UNSET)

        soil_temperature_0_to_7cm = d.pop("soil_temperature_0_to_7cm", UNSET)

        soil_temperature_7_to_28cm = d.pop("soil_temperature_7_to_28cm", UNSET)

        soil_temperature_28_to_100cm = d.pop("soil_temperature_28_to_100cm", UNSET)

        soil_temperature_100_to_255cm = d.pop("soil_temperature_100_to_255cm", UNSET)

        soil_temperature_0_to_10cm = d.pop("soil_temperature_0_to_10cm", UNSET)

        soil_temperature_10_to_40cm = d.pop("soil_temperature_10_to_40cm", UNSET)

        soil_temperature_40_to_100cm = d.pop("soil_temperature_40_to_100cm", UNSET)

        soil_temperature_100_to_200cm = d.pop("soil_temperature_100_to_200cm", UNSET)

        soil_temperature_10_to_35cm = d.pop("soil_temperature_10_to_35cm", UNSET)

        soil_temperature_35_to_100cm = d.pop("soil_temperature_35_to_100cm", UNSET)

        soil_temperature_100_to_300cm = d.pop("soil_temperature_100_to_300cm", UNSET)

        soil_moisture_0_to_1cm = d.pop("soil_moisture_0_to_1cm", UNSET)

        soil_moisture_1_to_3cm = d.pop("soil_moisture_1_to_3cm", UNSET)

        soil_moisture_3_to_9cm = d.pop("soil_moisture_3_to_9cm", UNSET)

        soil_moisture_9_to_27cm = d.pop("soil_moisture_9_to_27cm", UNSET)

        soil_moisture_27_to_81cm = d.pop("soil_moisture_27_to_81cm", UNSET)

        soil_moisture_81_to_243cm = d.pop("soil_moisture_81_to_243cm", UNSET)

        soil_moisture_243_to_729cm = d.pop("soil_moisture_243_to_729cm", UNSET)

        soil_moisture_729_to_2187cm = d.pop("soil_moisture_729_to_2187cm", UNSET)

        soil_moisture_0_to_7cm = d.pop("soil_moisture_0_to_7cm", UNSET)

        soil_moisture_7_to_28cm = d.pop("soil_moisture_7_to_28cm", UNSET)

        soil_moisture_28_to_100cm = d.pop("soil_moisture_28_to_100cm", UNSET)

        soil_moisture_100_to_255cm = d.pop("soil_moisture_100_to_255cm", UNSET)

        soil_moisture_0_to_10cm = d.pop("soil_moisture_0_to_10cm", UNSET)

        soil_moisture_10_to_40cm = d.pop("soil_moisture_10_to_40cm", UNSET)

        soil_moisture_40_to_100cm = d.pop("soil_moisture_40_to_100cm", UNSET)

        soil_moisture_100_to_200cm = d.pop("soil_moisture_100_to_200cm", UNSET)

        soil_moisture_10_to_35cm = d.pop("soil_moisture_10_to_35cm", UNSET)

        soil_moisture_35_to_100cm = d.pop("soil_moisture_35_to_100cm", UNSET)

        soil_moisture_100_to_300cm = d.pop("soil_moisture_100_to_300cm", UNSET)

        uv_index = d.pop("uv_index", UNSET)

        uv_index_clear_sky = d.pop("uv_index_clear_sky", UNSET)

        is_day = d.pop("is_day", UNSET)

        sunshine_duration = d.pop("sunshine_duration", UNSET)

        wet_bulb_temperature_2m = d.pop("wet_bulb_temperature_2m", UNSET)

        total_column_integrated_water_vapour = d.pop("total_column_integrated_water_vapour", UNSET)

        cape = d.pop("cape", UNSET)

        lifted_index = d.pop("lifted_index", UNSET)

        convective_inhibition = d.pop("convective_inhibition", UNSET)

        freezing_level_height = d.pop("freezing_level_height", UNSET)

        boundary_layer_height = d.pop("boundary_layer_height", UNSET)

        surface_temperature = d.pop("surface_temperature", UNSET)

        mass_density_8m = d.pop("mass_density_8m", UNSET)

        snowfall_height = d.pop("snowfall_height", UNSET)

        convective_cloud_base = d.pop("convective_cloud_base", UNSET)

        convective_cloud_top = d.pop("convective_cloud_top", UNSET)

        updraft = d.pop("updraft", UNSET)

        lightning_potential = d.pop("lightning_potential", UNSET)

        lightning_density = d.pop("lightning_density", UNSET)

        snow_height = d.pop("snow_height", UNSET)

        roughness_length = d.pop("roughness_length", UNSET)

        albedo = d.pop("albedo", UNSET)

        k_index = d.pop("k_index", UNSET)

        sea_level_height_msl = d.pop("sea_level_height_msl", UNSET)

        sea_ice_thickness = d.pop("sea_ice_thickness", UNSET)

        sea_surface_temperature = d.pop("sea_surface_temperature", UNSET)

        ocean_current_velocity = d.pop("ocean_current_velocity", UNSET)

        ocean_current_direction = d.pop("ocean_current_direction", UNSET)

        shortwave_radiation = d.pop("shortwave_radiation", UNSET)

        direct_radiation = d.pop("direct_radiation", UNSET)

        diffuse_radiation = d.pop("diffuse_radiation", UNSET)

        direct_normal_irradiance = d.pop("direct_normal_irradiance", UNSET)

        global_tilted_irradiance = d.pop("global_tilted_irradiance", UNSET)

        terrestrial_radiation = d.pop("terrestrial_radiation", UNSET)

        shortwave_radiation_instant = d.pop("shortwave_radiation_instant", UNSET)

        direct_radiation_instant = d.pop("direct_radiation_instant", UNSET)

        diffuse_radiation_instant = d.pop("diffuse_radiation_instant", UNSET)

        direct_normal_irradiance_instant = d.pop("direct_normal_irradiance_instant", UNSET)

        global_tilted_irradiance_instant = d.pop("global_tilted_irradiance_instant", UNSET)

        terrestrial_radiation_instant = d.pop("terrestrial_radiation_instant", UNSET)

        temperature_1000_h_pa = d.pop("temperature_1000hPa", UNSET)

        temperature_950_h_pa = d.pop("temperature_950hPa", UNSET)

        temperature_925_h_pa = d.pop("temperature_925hPa", UNSET)

        temperature_900_h_pa = d.pop("temperature_900hPa", UNSET)

        temperature_850_h_pa = d.pop("temperature_850hPa", UNSET)

        temperature_800_h_pa = d.pop("temperature_800hPa", UNSET)

        temperature_750_h_pa = d.pop("temperature_750hPa", UNSET)

        temperature_700_h_pa = d.pop("temperature_700hPa", UNSET)

        temperature_650_h_pa = d.pop("temperature_650hPa", UNSET)

        temperature_600_h_pa = d.pop("temperature_600hPa", UNSET)

        temperature_550_h_pa = d.pop("temperature_550hPa", UNSET)

        temperature_500_h_pa = d.pop("temperature_500hPa", UNSET)

        temperature_450_h_pa = d.pop("temperature_450hPa", UNSET)

        temperature_400_h_pa = d.pop("temperature_400hPa", UNSET)

        temperature_350_h_pa = d.pop("temperature_350hPa", UNSET)

        temperature_300_h_pa = d.pop("temperature_300hPa", UNSET)

        temperature_275_h_pa = d.pop("temperature_275hPa", UNSET)

        temperature_250_h_pa = d.pop("temperature_250hPa", UNSET)

        temperature_225_h_pa = d.pop("temperature_225hPa", UNSET)

        temperature_200_h_pa = d.pop("temperature_200hPa", UNSET)

        temperature_175_h_pa = d.pop("temperature_175hPa", UNSET)

        temperature_150_h_pa = d.pop("temperature_150hPa", UNSET)

        temperature_125_h_pa = d.pop("temperature_125hPa", UNSET)

        temperature_100_h_pa = d.pop("temperature_100hPa", UNSET)

        temperature_50_h_pa = d.pop("temperature_50hPa", UNSET)

        temperature_10_h_pa = d.pop("temperature_10hPa", UNSET)

        dew_point_1000_h_pa = d.pop("dew_point_1000hPa", UNSET)

        dew_point_950_h_pa = d.pop("dew_point_950hPa", UNSET)

        dew_point_925_h_pa = d.pop("dew_point_925hPa", UNSET)

        dew_point_900_h_pa = d.pop("dew_point_900hPa", UNSET)

        dew_point_850_h_pa = d.pop("dew_point_850hPa", UNSET)

        dew_point_800_h_pa = d.pop("dew_point_800hPa", UNSET)

        dew_point_750_h_pa = d.pop("dew_point_750hPa", UNSET)

        dew_point_700_h_pa = d.pop("dew_point_700hPa", UNSET)

        dew_point_650_h_pa = d.pop("dew_point_650hPa", UNSET)

        dew_point_600_h_pa = d.pop("dew_point_600hPa", UNSET)

        dew_point_550_h_pa = d.pop("dew_point_550hPa", UNSET)

        dew_point_500_h_pa = d.pop("dew_point_500hPa", UNSET)

        dew_point_450_h_pa = d.pop("dew_point_450hPa", UNSET)

        dew_point_400_h_pa = d.pop("dew_point_400hPa", UNSET)

        dew_point_350_h_pa = d.pop("dew_point_350hPa", UNSET)

        dew_point_300_h_pa = d.pop("dew_point_300hPa", UNSET)

        dew_point_275_h_pa = d.pop("dew_point_275hPa", UNSET)

        dew_point_250_h_pa = d.pop("dew_point_250hPa", UNSET)

        dew_point_225_h_pa = d.pop("dew_point_225hPa", UNSET)

        dew_point_200_h_pa = d.pop("dew_point_200hPa", UNSET)

        dew_point_175_h_pa = d.pop("dew_point_175hPa", UNSET)

        dew_point_150_h_pa = d.pop("dew_point_150hPa", UNSET)

        dew_point_125_h_pa = d.pop("dew_point_125hPa", UNSET)

        dew_point_100_h_pa = d.pop("dew_point_100hPa", UNSET)

        dew_point_50_h_pa = d.pop("dew_point_50hPa", UNSET)

        dew_point_10_h_pa = d.pop("dew_point_10hPa", UNSET)

        relative_humidity_1000_h_pa = d.pop("relative_humidity_1000hPa", UNSET)

        relative_humidity_950_h_pa = d.pop("relative_humidity_950hPa", UNSET)

        relative_humidity_925_h_pa = d.pop("relative_humidity_925hPa", UNSET)

        relative_humidity_900_h_pa = d.pop("relative_humidity_900hPa", UNSET)

        relative_humidity_850_h_pa = d.pop("relative_humidity_850hPa", UNSET)

        relative_humidity_800_h_pa = d.pop("relative_humidity_800hPa", UNSET)

        relative_humidity_750_h_pa = d.pop("relative_humidity_750hPa", UNSET)

        relative_humidity_700_h_pa = d.pop("relative_humidity_700hPa", UNSET)

        relative_humidity_650_h_pa = d.pop("relative_humidity_650hPa", UNSET)

        relative_humidity_600_h_pa = d.pop("relative_humidity_600hPa", UNSET)

        relative_humidity_550_h_pa = d.pop("relative_humidity_550hPa", UNSET)

        relative_humidity_500_h_pa = d.pop("relative_humidity_500hPa", UNSET)

        relative_humidity_450_h_pa = d.pop("relative_humidity_450hPa", UNSET)

        relative_humidity_400_h_pa = d.pop("relative_humidity_400hPa", UNSET)

        relative_humidity_350_h_pa = d.pop("relative_humidity_350hPa", UNSET)

        relative_humidity_300_h_pa = d.pop("relative_humidity_300hPa", UNSET)

        relative_humidity_275_h_pa = d.pop("relative_humidity_275hPa", UNSET)

        relative_humidity_250_h_pa = d.pop("relative_humidity_250hPa", UNSET)

        relative_humidity_225_h_pa = d.pop("relative_humidity_225hPa", UNSET)

        relative_humidity_200_h_pa = d.pop("relative_humidity_200hPa", UNSET)

        relative_humidity_175_h_pa = d.pop("relative_humidity_175hPa", UNSET)

        relative_humidity_150_h_pa = d.pop("relative_humidity_150hPa", UNSET)

        relative_humidity_125_h_pa = d.pop("relative_humidity_125hPa", UNSET)

        relative_humidity_100_h_pa = d.pop("relative_humidity_100hPa", UNSET)

        relative_humidity_50_h_pa = d.pop("relative_humidity_50hPa", UNSET)

        relative_humidity_10_h_pa = d.pop("relative_humidity_10hPa", UNSET)

        cloud_cover_1000_h_pa = d.pop("cloud_cover_1000hPa", UNSET)

        cloud_cover_950_h_pa = d.pop("cloud_cover_950hPa", UNSET)

        cloud_cover_925_h_pa = d.pop("cloud_cover_925hPa", UNSET)

        cloud_cover_900_h_pa = d.pop("cloud_cover_900hPa", UNSET)

        cloud_cover_850_h_pa = d.pop("cloud_cover_850hPa", UNSET)

        cloud_cover_800_h_pa = d.pop("cloud_cover_800hPa", UNSET)

        cloud_cover_750_h_pa = d.pop("cloud_cover_750hPa", UNSET)

        cloud_cover_700_h_pa = d.pop("cloud_cover_700hPa", UNSET)

        cloud_cover_650_h_pa = d.pop("cloud_cover_650hPa", UNSET)

        cloud_cover_600_h_pa = d.pop("cloud_cover_600hPa", UNSET)

        cloud_cover_550_h_pa = d.pop("cloud_cover_550hPa", UNSET)

        cloud_cover_500_h_pa = d.pop("cloud_cover_500hPa", UNSET)

        cloud_cover_450_h_pa = d.pop("cloud_cover_450hPa", UNSET)

        cloud_cover_400_h_pa = d.pop("cloud_cover_400hPa", UNSET)

        cloud_cover_350_h_pa = d.pop("cloud_cover_350hPa", UNSET)

        cloud_cover_300_h_pa = d.pop("cloud_cover_300hPa", UNSET)

        cloud_cover_275_h_pa = d.pop("cloud_cover_275hPa", UNSET)

        cloud_cover_250_h_pa = d.pop("cloud_cover_250hPa", UNSET)

        cloud_cover_225_h_pa = d.pop("cloud_cover_225hPa", UNSET)

        cloud_cover_200_h_pa = d.pop("cloud_cover_200hPa", UNSET)

        cloud_cover_175_h_pa = d.pop("cloud_cover_175hPa", UNSET)

        cloud_cover_150_h_pa = d.pop("cloud_cover_150hPa", UNSET)

        cloud_cover_125_h_pa = d.pop("cloud_cover_125hPa", UNSET)

        cloud_cover_100_h_pa = d.pop("cloud_cover_100hPa", UNSET)

        cloud_cover_50_h_pa = d.pop("cloud_cover_50hPa", UNSET)

        cloud_cover_10_h_pa = d.pop("cloud_cover_10hPa", UNSET)

        wind_speed_1000_h_pa = d.pop("wind_speed_1000hPa", UNSET)

        wind_speed_950_h_pa = d.pop("wind_speed_950hPa", UNSET)

        wind_speed_925_h_pa = d.pop("wind_speed_925hPa", UNSET)

        wind_speed_900_h_pa = d.pop("wind_speed_900hPa", UNSET)

        wind_speed_850_h_pa = d.pop("wind_speed_850hPa", UNSET)

        wind_speed_800_h_pa = d.pop("wind_speed_800hPa", UNSET)

        wind_speed_750_h_pa = d.pop("wind_speed_750hPa", UNSET)

        wind_speed_700_h_pa = d.pop("wind_speed_700hPa", UNSET)

        wind_speed_650_h_pa = d.pop("wind_speed_650hPa", UNSET)

        wind_speed_600_h_pa = d.pop("wind_speed_600hPa", UNSET)

        wind_speed_550_h_pa = d.pop("wind_speed_550hPa", UNSET)

        wind_speed_500_h_pa = d.pop("wind_speed_500hPa", UNSET)

        wind_speed_450_h_pa = d.pop("wind_speed_450hPa", UNSET)

        wind_speed_400_h_pa = d.pop("wind_speed_400hPa", UNSET)

        wind_speed_350_h_pa = d.pop("wind_speed_350hPa", UNSET)

        wind_speed_300_h_pa = d.pop("wind_speed_300hPa", UNSET)

        wind_speed_275_h_pa = d.pop("wind_speed_275hPa", UNSET)

        wind_speed_250_h_pa = d.pop("wind_speed_250hPa", UNSET)

        wind_speed_225_h_pa = d.pop("wind_speed_225hPa", UNSET)

        wind_speed_200_h_pa = d.pop("wind_speed_200hPa", UNSET)

        wind_speed_175_h_pa = d.pop("wind_speed_175hPa", UNSET)

        wind_speed_150_h_pa = d.pop("wind_speed_150hPa", UNSET)

        wind_speed_125_h_pa = d.pop("wind_speed_125hPa", UNSET)

        wind_speed_100_h_pa = d.pop("wind_speed_100hPa", UNSET)

        wind_speed_50_h_pa = d.pop("wind_speed_50hPa", UNSET)

        wind_speed_10_h_pa = d.pop("wind_speed_10hPa", UNSET)

        wind_direction_1000_h_pa = d.pop("wind_direction_1000hPa", UNSET)

        wind_direction_950_h_pa = d.pop("wind_direction_950hPa", UNSET)

        wind_direction_925_h_pa = d.pop("wind_direction_925hPa", UNSET)

        wind_direction_900_h_pa = d.pop("wind_direction_900hPa", UNSET)

        wind_direction_850_h_pa = d.pop("wind_direction_850hPa", UNSET)

        wind_direction_800_h_pa = d.pop("wind_direction_800hPa", UNSET)

        wind_direction_750_h_pa = d.pop("wind_direction_750hPa", UNSET)

        wind_direction_700_h_pa = d.pop("wind_direction_700hPa", UNSET)

        wind_direction_650_h_pa = d.pop("wind_direction_650hPa", UNSET)

        wind_direction_600_h_pa = d.pop("wind_direction_600hPa", UNSET)

        wind_direction_550_h_pa = d.pop("wind_direction_550hPa", UNSET)

        wind_direction_500_h_pa = d.pop("wind_direction_500hPa", UNSET)

        wind_direction_450_h_pa = d.pop("wind_direction_450hPa", UNSET)

        wind_direction_400_h_pa = d.pop("wind_direction_400hPa", UNSET)

        wind_direction_350_h_pa = d.pop("wind_direction_350hPa", UNSET)

        wind_direction_300_h_pa = d.pop("wind_direction_300hPa", UNSET)

        wind_direction_275_h_pa = d.pop("wind_direction_275hPa", UNSET)

        wind_direction_250_h_pa = d.pop("wind_direction_250hPa", UNSET)

        wind_direction_225_h_pa = d.pop("wind_direction_225hPa", UNSET)

        wind_direction_200_h_pa = d.pop("wind_direction_200hPa", UNSET)

        wind_direction_175_h_pa = d.pop("wind_direction_175hPa", UNSET)

        wind_direction_150_h_pa = d.pop("wind_direction_150hPa", UNSET)

        wind_direction_125_h_pa = d.pop("wind_direction_125hPa", UNSET)

        wind_direction_100_h_pa = d.pop("wind_direction_100hPa", UNSET)

        wind_direction_50_h_pa = d.pop("wind_direction_50hPa", UNSET)

        wind_direction_10_h_pa = d.pop("wind_direction_10hPa", UNSET)

        vertical_velocity_1000_h_pa = d.pop("vertical_velocity_1000hPa", UNSET)

        vertical_velocity_950_h_pa = d.pop("vertical_velocity_950hPa", UNSET)

        vertical_velocity_925_h_pa = d.pop("vertical_velocity_925hPa", UNSET)

        vertical_velocity_900_h_pa = d.pop("vertical_velocity_900hPa", UNSET)

        vertical_velocity_850_h_pa = d.pop("vertical_velocity_850hPa", UNSET)

        vertical_velocity_800_h_pa = d.pop("vertical_velocity_800hPa", UNSET)

        vertical_velocity_750_h_pa = d.pop("vertical_velocity_750hPa", UNSET)

        vertical_velocity_700_h_pa = d.pop("vertical_velocity_700hPa", UNSET)

        vertical_velocity_650_h_pa = d.pop("vertical_velocity_650hPa", UNSET)

        vertical_velocity_600_h_pa = d.pop("vertical_velocity_600hPa", UNSET)

        vertical_velocity_550_h_pa = d.pop("vertical_velocity_550hPa", UNSET)

        vertical_velocity_500_h_pa = d.pop("vertical_velocity_500hPa", UNSET)

        vertical_velocity_450_h_pa = d.pop("vertical_velocity_450hPa", UNSET)

        vertical_velocity_400_h_pa = d.pop("vertical_velocity_400hPa", UNSET)

        vertical_velocity_350_h_pa = d.pop("vertical_velocity_350hPa", UNSET)

        vertical_velocity_300_h_pa = d.pop("vertical_velocity_300hPa", UNSET)

        vertical_velocity_275_h_pa = d.pop("vertical_velocity_275hPa", UNSET)

        vertical_velocity_250_h_pa = d.pop("vertical_velocity_250hPa", UNSET)

        vertical_velocity_225_h_pa = d.pop("vertical_velocity_225hPa", UNSET)

        vertical_velocity_200_h_pa = d.pop("vertical_velocity_200hPa", UNSET)

        vertical_velocity_175_h_pa = d.pop("vertical_velocity_175hPa", UNSET)

        vertical_velocity_150_h_pa = d.pop("vertical_velocity_150hPa", UNSET)

        vertical_velocity_125_h_pa = d.pop("vertical_velocity_125hPa", UNSET)

        vertical_velocity_100_h_pa = d.pop("vertical_velocity_100hPa", UNSET)

        vertical_velocity_50_h_pa = d.pop("vertical_velocity_50hPa", UNSET)

        vertical_velocity_10_h_pa = d.pop("vertical_velocity_10hPa", UNSET)

        geopotential_height_1000_h_pa = d.pop("geopotential_height_1000hPa", UNSET)

        geopotential_height_950_h_pa = d.pop("geopotential_height_950hPa", UNSET)

        geopotential_height_925_h_pa = d.pop("geopotential_height_925hPa", UNSET)

        geopotential_height_900_h_pa = d.pop("geopotential_height_900hPa", UNSET)

        geopotential_height_850_h_pa = d.pop("geopotential_height_850hPa", UNSET)

        geopotential_height_800_h_pa = d.pop("geopotential_height_800hPa", UNSET)

        geopotential_height_750_h_pa = d.pop("geopotential_height_750hPa", UNSET)

        geopotential_height_700_h_pa = d.pop("geopotential_height_700hPa", UNSET)

        geopotential_height_650_h_pa = d.pop("geopotential_height_650hPa", UNSET)

        geopotential_height_600_h_pa = d.pop("geopotential_height_600hPa", UNSET)

        geopotential_height_550_h_pa = d.pop("geopotential_height_550hPa", UNSET)

        geopotential_height_500_h_pa = d.pop("geopotential_height_500hPa", UNSET)

        geopotential_height_450_h_pa = d.pop("geopotential_height_450hPa", UNSET)

        geopotential_height_400_h_pa = d.pop("geopotential_height_400hPa", UNSET)

        geopotential_height_350_h_pa = d.pop("geopotential_height_350hPa", UNSET)

        geopotential_height_300_h_pa = d.pop("geopotential_height_300hPa", UNSET)

        geopotential_height_275_h_pa = d.pop("geopotential_height_275hPa", UNSET)

        geopotential_height_250_h_pa = d.pop("geopotential_height_250hPa", UNSET)

        geopotential_height_225_h_pa = d.pop("geopotential_height_225hPa", UNSET)

        geopotential_height_200_h_pa = d.pop("geopotential_height_200hPa", UNSET)

        geopotential_height_175_h_pa = d.pop("geopotential_height_175hPa", UNSET)

        geopotential_height_150_h_pa = d.pop("geopotential_height_150hPa", UNSET)

        geopotential_height_125_h_pa = d.pop("geopotential_height_125hPa", UNSET)

        geopotential_height_100_h_pa = d.pop("geopotential_height_100hPa", UNSET)

        geopotential_height_50_h_pa = d.pop("geopotential_height_50hPa", UNSET)

        geopotential_height_10_h_pa = d.pop("geopotential_height_10hPa", UNSET)

        get_v1_forecast_response_200_hourly_units = cls(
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

        get_v1_forecast_response_200_hourly_units.additional_properties = d
        return get_v1_forecast_response_200_hourly_units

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
