# Why API Client Generation?

When working within a team, communication is essential. APIs serve a similar purpose by enabling communication between software systems. Consider a typical application where we develop both a backend and a frontend. During the development cycle, we need to discuss API requirements, understand available endpoints, and determine how to consume them. However, we rarely need to understand the internal implementation of an API endpoint. That is why we have API contracts describing request and response schemas, validation rules, error codes, and operational limits.

A well-designed API should be easy for developers to understand and consume. When consuming APIs, it is common practice to create dedicated API clients. However, manually implementing and maintaining an entire API client can be time-consuming and error-prone, especially as the API evolves. The [OpenAPI Specification](https://spec.openapis.org/oas/v3.1.0.html) provides a language- and framework-agnostic way to describe API contracts. Many modern backend frameworks automatically generate OpenAPI specifications, and many API providers use them to document their APIs.

Of course, we still need to implement application-specific logic, error handling, and other operational concerns. However, we do not necessarily need to manually implement every client-side representation of an API contract. API client generators can automate much of this repetitive work and accelerate application development.

We can identify three common use cases:

- **Frontend-to-backend communication:**  Consuming our own backend APIs from web or mobile applications.
- **External API integration:**  Creating dedicated clients for multiple third-party APIs used by our application.
- **Backend-to-backend communication:**  Enabling independent backend services to communicate through well-defined API contracts.

In all three scenarios, automated client generation can reduce repetitive work, improve maintainability, and help keep API consumers consistent with the API contract.

## Use Case 1: Consuming Our Own API

Imagine we have two local projects, a backend and a frontend, that need to communicate with each other. For demonstration purposes, we will use a simple FastAPI server and a vanilla TypeScript frontend. The accompanying example project contains the complete setup and generation instructions.

The [accompanying repository](https://github.com/g0g0sama/openapi-client-generation) contains all three example projects and instructions for running them.

### Project Structure

```text
first-api-client/
├── backend/
│   ├── main.py
│   ├── pyproject.toml
│   └── uv.lock
├── frontend/
│   ├── orval.config.ts
│   ├── package.json
│   ├── index.html
│   └── src/
│       ├── main.ts
│       └── generated/
│           ├── greeting.ts
│           └── models/
└── README.md
```

### FastAPI Endpoint

```python
class Greeting(BaseModel):
    message: str


@app.get("/greeting", response_model=Greeting,
         operation_id="getGreeting")
def get_greeting(
    name: Annotated[str, Query(min_length=1, max_length=50)],
) -> Greeting:
    return Greeting(message=f"Hello, {name}!")
```

The endpoint demonstrates request parameters, validation rules, response schemas, and error responses within a single API contract. FastAPI automatically exposes the OpenAPI specification at `/openapi.json`, including the documented HTTP 422 validation response. We can use this specification as the input for our client generator.

### Orval Configuration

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

### Consuming the Generated Client

```typescript
import { getGreeting } from "./generated/greeting";

const response = await getGreeting({ name: "Göksucan" });

if (response.status === 200) {
  console.log(response.data.message);
}
```

No handwritten HTTP request function or TypeScript interface is necessary. Once [Orval](https://orval.dev/) generates the client, we can call the generated function directly.

## Use Case 2: Consuming Multiple APIs

We can extend the existing configuration with a second entry. I chose the [Open-Meteo Weather API](https://open-meteo.com/en/docs) because it provides a realistic example of an external API with a published OpenAPI specification. Its public API does not require an API key for non-commercial use.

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

### Generating Both Clients

Orval now generates two independent clients from the two specifications. The example uses a version-controlled snapshot of the [Open-Meteo specification](https://github.com/open-meteo/open-meteo/blob/main/openapi/forecast.yml) so client generation does not change whenever the upstream specification is updated.

```text
src/generated/
├── greeting.ts
├── models/
└── weather/
    ├── forecast.ts
    └── models/
```

### Consuming the Weather API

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

Even a single endpoint from a real-world API can have a considerably complex contract. For instance, the following TypeScript type is generated for the query parameters of Open-Meteo's forecast endpoint.

If we wanted to manually implement a fully typed client for this API, we would need to examine the documentation, define these types, distinguish required and optional parameters, and maintain the allowed values for each parameter. We would also need to keep our implementation consistent with changes to the API.

With client generators, these type definitions and their associated documentation are generated directly from the OpenAPI specification.

```typescript
export type GetV1ForecastParams = {
  /** Geographical WGS84 coordinates. Multiple coordinates can be comma separated. */
  latitude: string;
  longitude: string;
  /** A list of weather variables which should be returned. */
  hourly?: GetV1ForecastHourlyItem[];
  /** A list of daily weather variable aggregations. */
  daily?: GetV1ForecastDailyItem[];
  /** A list of variables to return for the current conditions. */
  current?: GetV1ForecastCurrentItem[];
  /** A list of weather variables at 15-minute intervals. */
  minutely_15?: GetV1ForecastMinutely15Item[];
  elevation?: number;
  temperature_unit?: GetV1ForecastTemperatureUnit;
  wind_speed_unit?: GetV1ForecastWindSpeedUnit;
  precipitation_unit?: GetV1ForecastPrecipitationUnit;
  /** If format unixtime is selected, all time values are returned in UNIX epoch time. */
  timeformat?: GetV1ForecastTimeformat;
  /** Any IANA time zone name is supported. Use auto to resolve the local time zone. */
  timezone?: string;
  /**
   * Return past days of data.
   * @minimum 0
   * @maximum 92
   */
  past_days?: number;
  /**
   * Number of forecast days.
   * @minimum 0
   * @maximum 16
   */
  forecast_days?: number;
  past_hours?: number;
  forecast_hours?: number;
  /** Start date of the time interval in ISO 8601 format. */
  start_date?: string;
  /** End date of the time interval in ISO 8601 format. */
  end_date?: string;
  /** Slope tilt in degrees for global_tilted_irradiance calculation. */
  tilt?: number;
  /** Azimuth for global_tilted_irradiance. North=0, East=90, South=180, West=270. */
  azimuth?: number;
  /** Grid cell selection preference: land, sea, or nearest. */
  cell_selection?: GetV1ForecastCellSelection;
  /** Only required for commercial subscriptions. */
  apikey?: string;
  /** Manually select one or more weather models. */
  models?: GetV1ForecastModelsItem[];
};
```

Notice the contrast between the complexity of the generated parameter type and the simplicity of the function call. The generated types also make the available parameters and allowed values discoverable through IDE autocompletion. However, annotations such as `@minimum` and `@maximum` only preserve documentation in this example; TypeScript types do not enforce these constraints or validate HTTP responses at runtime.

## Use Case 3: Backend-to-Backend Communication

API client generation is not limited to frontend applications or the TypeScript ecosystem. A backend may also need to consume another backend or an external API. To demonstrate this, we can reuse the same Open-Meteo specification and generate a Python client using [openapi-python-client](https://github.com/openapi-generators/openapi-python-client).

For reproducibility, the example project includes a local copy of the same OpenAPI specification. The generator creates an installable Python package, which we can add as a dependency of our FastAPI backend.

### Consuming the Generated Python Client

```python
from open_meteo_client import Client
from open_meteo_client.api.weather_forecast_ap_is import get_v1_forecast
from open_meteo_client.models.get_v1_forecast_current_item import (
    GetV1ForecastCurrentItem,
)

async def fetch_current_weather():
    async with Client(base_url="https://api.open-meteo.com") as client:
        response = await get_v1_forecast.asyncio_detailed(
            client=client,
            latitude="39.93",
            longitude="32.86",
            current=[GetV1ForecastCurrentItem.TEMPERATURE_2M],
        )

    if response.status_code == 200:
        return response.parsed

    raise RuntimeError("Weather API request failed")
```

HTTPX handles the HTTP communication internally. The generator produces the endpoint functions, models, enums, serialization, and response parsing. We can call this function from an asynchronous FastAPI endpoint or background task. The complete example exposes a separate `/weather` endpoint that uses the generated Python client.

For simplicity, this example creates a client for each call. In a production application with frequent requests, we could reuse the client and its underlying connection pool.

The important point is that we have generated clients for two different programming languages from the same language-independent API contract.

## Selective Client Generation

Sometimes, we only need a small portion of an API. Rather than generating functions and models for every endpoint, Orval allows us to [include or exclude operations](https://orval.dev/docs/reference/configuration/input/#filters) according to our application's requirements.

### Include Only Specific Endpoints

Using their OpenAPI `operationId`:

```typescript
input: {
  target: "http://localhost:8000/openapi.json",
  filters: {
    mode: "include",
    operationIds: ["getGreeting", "getWeather"],
  },
},
```

### Exclude Specific Endpoints

```typescript
input: {
  target: "http://localhost:8000/openapi.json",
  filters: {
    mode: "exclude",
    operationIds: ["deleteUser", "resetDatabase"],
  },
},
```

### Filter by Tags

This is particularly useful for larger APIs that organize their operations using tags. The tags below are illustrative.

```typescript
input: {
  target: "http://localhost:8000/openapi.json",
  filters: {
    mode: "include",
    tags: ["weather", "products"],
  },
},
```

Filtering a generated client does not prevent a consumer from accessing other endpoints directly. Authorization and access control must still be enforced on the backend.

## Conclusion

When we are developing fairly complex and evolving APIs, especially within a team of multiple developers, I think using an OpenAPI client generator can be particularly beneficial.

However, if we only consume a couple of endpoints or interact with a small portion of an API, writing a simple client ourselves might be more suitable. Otherwise, we may introduce unnecessary complexity into our application.

For example, if I use the Open-Meteo API only to display the current weather at a user's location, without needing any forecasting functionality, a lightweight, manually written client might be sufficient.

Another option is to selectively include or exclude endpoints during client generation. If our application only consumes a specific part of a large API, we can generate a client tailored to our application's requirements.

In summary, if you frequently find yourself manually copying API schemas, maintaining request and response types, or encountering errors caused by inconsistencies between your API and its consumers, adopting an API client generator might be a worthwhile decision.

As with many engineering decisions, the goal is not to automate everything, but to reduce unnecessary work without introducing unnecessary complexity.
