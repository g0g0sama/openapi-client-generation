from typing import Annotated

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from open_meteo_client import Client
from open_meteo_client.api.weather_forecast_ap_is import get_v1_forecast
from open_meteo_client.models.get_v1_forecast_current_item import (
    GetV1ForecastCurrentItem,
)
from open_meteo_client.models.get_v1_forecast_response_200 import (
    GetV1ForecastResponse200,
)
from open_meteo_client.models.get_v1_forecast_response_200_current import (
    GetV1ForecastResponse200Current,
)

app = FastAPI(title="Greeting API", version="1.0.0")

# Allow the local Vite development server to call the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


class Greeting(BaseModel):
    message: str


@app.get("/greeting", response_model=Greeting, operation_id="getGreeting")
def get_greeting(name: Annotated[str, Query(min_length=1, max_length=50)]) -> Greeting:
    return Greeting(message=f"Hello, {name}!")


class Weather(BaseModel):
    temperature_c: float


@app.get(
    "/weather",
    response_model=Weather,
    operation_id="getWeather",
    responses={
        502: {"description": "Weather provider unavailable or invalid response"},
        504: {"description": "Weather provider timed out"},
    },
)
async def get_weather(
    latitude: Annotated[float, Query(ge=-90, le=90)] = 39.93,
    longitude: Annotated[float, Query(ge=-180, le=180)] = 32.86,
) -> Weather:
    try:
        async with Client(
            base_url="https://api.open-meteo.com",
            timeout=httpx.Timeout(10.0),
        ) as client:
            response = await get_v1_forecast.asyncio_detailed(
                client=client,
                latitude=str(latitude),
                longitude=str(longitude),
                current=[GetV1ForecastCurrentItem.TEMPERATURE_2M],
            )
    except httpx.TimeoutException as exc:
        raise HTTPException(504, "Weather provider timed out") from exc
    except (httpx.RequestError, ValueError, TypeError, KeyError) as exc:
        raise HTTPException(502, "Weather provider request failed") from exc

    forecast = response.parsed
    if (
        response.status_code != 200
        or not isinstance(forecast, GetV1ForecastResponse200)
        or not isinstance(forecast.current, GetV1ForecastResponse200Current)
        or not isinstance(forecast.current.temperature_2m, (int, float))
    ):
        raise HTTPException(502, "Weather provider returned no temperature")

    return Weather(temperature_c=forecast.current.temperature_2m)
