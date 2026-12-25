from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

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
