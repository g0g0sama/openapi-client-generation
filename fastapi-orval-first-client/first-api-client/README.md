# Generating our first API client

FastAPI + Orval + vanilla TypeScript. One application endpoint, one generated client, and a minimal browser form. No database, React, or manually written HTTP client.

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

Orval generates the request function and models under `frontend/src/generated/`. The repository includes the actual generated output so it can also be inspected without regeneration.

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
