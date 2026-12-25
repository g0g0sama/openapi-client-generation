# OpenAPI client generation: three use cases

FastAPI + Orval + vanilla TypeScript + openapi-python-client + HTTPX. This final stage demonstrates all three use cases using the same project and the same public Open-Meteo specification. No database or React is required.

Sections 1–5 describe the first greeting example. Sections 6–7 add the external weather API. Sections 8–10 add backend-to-backend communication. In this final stage the running FastAPI contract contains both `/greeting` and `/weather`.

## 1. Create and run the API

Requirements: Python 3.12+, uv, and Node.js 24+ (tested with Node.js 24.24.0).

In terminal 1:

```bash
cd backend
uv sync --locked
uv run --locked uvicorn main:app --reload
```

The API is defined in `backend/main.py`. Its essential part is:

```python
class Greeting(BaseModel):
    message: str


@app.get("/greeting", response_model=Greeting, operation_id="getGreeting")
def get_greeting(
    name: Annotated[str, Query(min_length=1, max_length=50)],
) -> Greeting:
    return Greeting(message=f"Hello, {name}!")
```

Test the endpoint:

```bash
curl 'http://127.0.0.1:8000/greeting?name=Ada'
```

Response:

```json
{"message":"Hello, Ada!"}
```

A missing or empty name returns HTTP 422. The explicit operation ID gives the generated TypeScript function a predictable name. The backend also allows the local frontend origin through CORS.

## 2. Examine the OpenAPI contract

Open [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json), or view Swagger UI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

```bash
curl -s http://127.0.0.1:8000/openapi.json | python -m json.tool
```

Notice the endpoint, HTTP method, required query parameter, input validation rules, response schema, and HTTP 200 and 422 responses. FastAPI derives these from the Python declarations.

## 3. Configure Orval

In terminal 2, from the project root:

```bash
cd frontend
npm ci
```

The included `orval.config.ts` defines the input contract and the output client:

```typescript
import { defineConfig } from "orval";

export default defineConfig({
  greeting: {
    input: {
      target: "http://127.0.0.1:8000/openapi.json",
    },
    output: {
      target: "./src/generated/greeting.ts",
      schemas: "./src/generated/models",
      client: "fetch",
      baseUrl: "http://127.0.0.1:8000",
    },
  },
});
```

The `fetch` client uses the browser's native Fetch API; Axios or a frontend framework is unnecessary here.

## 4. Generate the client

With FastAPI still running:

```bash
npm run generate
```

Orval generates request functions and models under `frontend/src/generated/`; in this extended version, the same command generates the weather client as well. The repository includes the actual generated output so it can also be inspected without regeneration.

Examples of generated types:

```typescript
export interface Greeting {
  message: string;
}

export type GetGreetingParams = {
  /** @minLength 1 */
  /** @maxLength 50 */
  name: string;
};
```

The generator also produces typed response variants for HTTP 200 and 422 and handles query parameter serialization. Do not edit generated files manually.

## 5. Consume the endpoint

In the handwritten frontend code (`src/main.ts`), import the generated function:

```typescript
import { getGreeting } from "./generated/greeting";

const response = await getGreeting({ name: "Ada" });

if (response.status === 200) {
  console.log(response.data.message);
}
```

Start the development server:

```bash
npm run dev
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173), enter a name, and submit the form. The page uses the generated client rather than calling `fetch()` directly.

Build and type-check the frontend:

```bash
npm run build
```

## What is automated?

The endpoint function, query string serialization, TypeScript models, and typed responses are generated from the OpenAPI contract. We still own our API design, application-specific error handling, and network failure handling. In this minimal configuration TypeScript types do not validate response bodies at runtime, and the min/max-length annotations do not enforce constraints in TypeScript; FastAPI performs that validation.

If the API changes, regenerate and run the type checker:

```bash
npm run generate
npm run typecheck
```

This can catch incompatible changes affecting the handwritten consumer, though not every breaking API change.

## Verification

- Orval 8.55.0 generated the included files against the running, locked FastAPI application.
- The generated client successfully received a 200 greeting, encoded special characters in a query parameter, and received the expected 422 response with an empty name.
- TypeScript checking and the Vite production build passed.
- HTTP checks confirmed the Vite HTML and TypeScript delivery, and FastAPI's CORS header for the frontend origin.
- Browser click-through was not verified because the local Chromium executable could not launch.

References: [FastAPI](https://fastapi.tiangolo.com/) · [Orval Fetch guide](https://orval.dev/docs/guides/fetch/) · [OpenAPI 3.1 specification](https://spec.openapis.org/oas/v3.1.0.html).


## 6. Add a second API: Open-Meteo

The public [Open-Meteo Weather Forecast API](https://open-meteo.com/en/docs) doesn't require an API key for non-commercial use. It accepts latitude and longitude and can return current weather conditions.

We include an **unmodified snapshot of its published OpenAPI specification**, downloaded on 2026-12-25 from:

<https://raw.githubusercontent.com/open-meteo/open-meteo/main/openapi/forecast.yml>

It is saved as `frontend/specs/open-meteo-forecast.yml`. Keeping a local copy makes generation reproducible and lets us reuse the same contract with another language later. The API and its data are attributed to Open-Meteo; the source specification declares the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). See the provider's [terms](https://open-meteo.com/en/terms) before using the service commercially.

Add the following second entry to the existing `orval.config.ts`, alongside `greeting`:

```typescript
weather: {
  input: {
    target: "./specs/open-meteo-forecast.yml",
  },
  output: {
    target: "./src/generated/weather/forecast.ts",
    schemas: "./src/generated/weather/models",
    client: "fetch",
    baseUrl: "https://api.open-meteo.com",
  },
},
```

You can use the remote spec URL directly as the input target if you prefer to track the current upstream specification. In this exercise, the checked-in snapshot is intentional.

Run the same command as before:

```bash
npm run generate
```

Orval now generates **two independent clients**, each with its own base URL, request functions and models. At this stage (before adding the backend-to-backend example), the existing FastAPI backend had not changed.

## 7. Consume both APIs

The frontend already consumes the greeting API. Now import the new generated function and request the current temperature for a fixed sample location, Ankara:

```typescript
import { getV1Forecast } from "./generated/weather/forecast";

const response = await getV1Forecast({
  latitude: "39.93",
  longitude: "32.86",
  current: ["temperature_2m"],
});

if (response.status === 200) {
  console.log(response.data.current?.temperature_2m);
}
```

Coordinates are strings because the published contract accepts strings (it can also represent multiple coordinates), and the selected weather variables are an array of allowed names.

The demo has a second button to request and display Ankara's current model-derived temperature, with a visible attribution to Open-Meteo. Change the coordinates in `src/main.ts` to try a different location. The browser connects directly to the public API in this frontend example. Section 8 introduces a separate backend route without changing the handwritten frontend.

### Additional verification

- Both clients were generated in a single Orval invocation.
- The weather client made a live request that returned HTTP 200 and a numeric current temperature.
- The remote API returned `Access-Control-Allow-Origin: *` for the frontend origin.
- TypeScript checking and Vite's production build passed with both clients.
- As with the first example, the browser click-through remains unverified because Chromium could not launch in the execution environment.


## 8. Generate a Python client from the same specification

The first two examples used Orval to produce TypeScript. The backend-to-backend example uses [openapi-python-client](https://github.com/openapi-generators/openapi-python-client) to generate Python from the same OpenAPI document.

From the `backend/` directory:

```bash
uvx --with ruff openapi-python-client@0.29.0 generate \
  --path ../frontend/specs/open-meteo-forecast.yml \
  --config openapi-python-client.yml \
  --meta uv \
  --output-path generated/open-meteo-client \
  --overwrite
```

The included config only gives the generated package a short, predictable name:

```yaml
project_name_override: open-meteo-client
package_name_override: open_meteo_client
```

The SDK is generated as an installable local Python package. Its own `pyproject.toml` declares HTTPX and attrs. The backend's `pyproject.toml` registers the generated library as an editable local dependency:

```toml
[tool.uv.sources]
open-meteo-client = { path = "generated/open-meteo-client", editable = true }
```

The actual generated library is included in the archive. After generation, run:

```bash
uv sync --locked
```

Version 0.29.0 is pinned deliberately because it generates clients using the standard `httpx` package. The same upstream weather specification is used by both the TypeScript and Python generators.

## 9. Consume the generated Python client

The generated package gives us synchronous and asynchronous endpoint functions and typed request/response models. A minimal asynchronous call is:

```python
from open_meteo_client import Client
from open_meteo_client.api.weather_forecast_ap_is import get_v1_forecast
from open_meteo_client.models.get_v1_forecast_current_item import (
    GetV1ForecastCurrentItem,
)

async with Client(base_url="https://api.open-meteo.com") as client:
    response = await get_v1_forecast.asyncio_detailed(
        client=client,
        latitude="39.93",
        longitude="32.86",
        current=[GetV1ForecastCurrentItem.TEMPERATURE_2M],
    )
```

This is a snippet for an async function. The SDK manages HTTPX internally. Its detailed function returns the HTTP status, headers, raw content and parsed response; the regular `asyncio()` variant returns only the parsed model (or None). The generated models use attrs.

## 10. Expose the weather through our FastAPI backend

`backend/main.py` adds `GET /weather` with validated latitude and longitude parameters (defaulting to a sample location, Ankara). It calls the generated Python SDK and returns a small application-specific Pydantic response model:

```python
class Weather(BaseModel):
    temperature_c: float
```

Run the backend as before:

```bash
uv run --locked uvicorn main:app --reload
```

In another terminal:

```bash
curl 'http://127.0.0.1:8000/weather?latitude=39.93&longitude=32.86'
```

An example response (the actual value varies):

```json
{"temperature_c": 15.6}
```

The route includes a ten-second HTTPX timeout, translates weather-service errors and missing temperature into HTTP 502, and returns HTTP 504 for an upstream timeout. Invalid coordinates are rejected locally with 422.

For simplicity, the route opens and closes the generated async client per request. A higher-throughput production service would typically create a shared client during FastAPI's lifespan and reuse its HTTPX connection pool. Code generation doesn't replace these architectural decisions.

The original frontend still calls Open-Meteo directly in its weather example. We also regenerated the client for our own FastAPI contract, so the new `getWeather()` function is available to frontend consumers who prefer to call our backend instead.

### Verify

Run the offline backend tests (no external service required):

```bash
cd backend
uv run --locked python -m unittest -v test_weather
```

Six tests cover success, invalid coordinates, upstream errors, missing weather data, timeout and the original greeting.

Also verified against the live service:
- The generated Python SDK fetched the current temperature from Open-Meteo using HTTPX.
- The running FastAPI `/weather` endpoint returned a successful response.
- The original TypeScript greeting and newly generated TypeScript `getWeather` functions called the FastAPI endpoints successfully.
- Both Orval projects regenerated and the TypeScript/Vite build passed.

Browser click-through remains unverified because the execution environment's local Chromium installation could not launch.
