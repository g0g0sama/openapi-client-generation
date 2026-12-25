# OpenAPI client generation examples

This repository accompanies the article [Why API Client Generation?](api-client-generation.md). It shows how to generate API clients from OpenAPI contracts using FastAPI, Orval, TypeScript, and openapi-python-client.

The examples build on one another:

1. [First API client](fastapi-orval-first-client/first-api-client/): generate a TypeScript client for a FastAPI greeting endpoint.
2. [Multiple API clients](fastapi-orval-multiple-clients/multiple-api-clients/): add a TypeScript client for Open-Meteo's weather API.
3. [Complete example](openapi-client-generation-complete/openapi-client-generation/): also generate a Python client and use it from a FastAPI weather endpoint.

Each example has its own README with installation, generation, and verification instructions. Start with the first example, or go straight to the complete example. Generated code is included for inspection; regenerate it when the API contract changes.

## Requirements

- Python 3.12 or newer and [uv](https://docs.astral.sh/uv/)
- Node.js 24 or newer and npm
- Network access to install dependencies; the weather examples also use the public Open-Meteo API.

For a quick start, follow the [first example's instructions](fastapi-orval-first-client/first-api-client/README.md). The frontend and backend run in separate terminals.

## Attribution

The weather examples use the [Open-Meteo API](https://open-meteo.com/) and include a snapshot of its OpenAPI specification. The specification declares the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). See [Open-Meteo's terms](https://open-meteo.com/en/terms) for service usage.
