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
