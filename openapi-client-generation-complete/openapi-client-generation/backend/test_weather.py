"""Offline tests: the actual generated client uses an HTTPX mock transport."""
import unittest
from unittest.mock import patch

import httpx

from main import app
from open_meteo_client import Client


class WeatherTests(unittest.IsolatedAsyncioTestCase):
    async def request(self, handler, path="/weather"):
        def client_factory(**kwargs):
            return Client(**kwargs).set_async_httpx_client(
                httpx.AsyncClient(
                    base_url=kwargs["base_url"],
                    transport=httpx.MockTransport(handler),
                )
            )

        with patch("main.Client", side_effect=client_factory):
            async with httpx.AsyncClient(
                transport=httpx.ASGITransport(app=app),
                base_url="http://test",
            ) as client:
                return await client.get(path)

    async def test_success(self):
        def handler(request):
            self.assertEqual(request.url.path, "/v1/forecast")
            self.assertEqual(request.url.params["latitude"], "39.93")
            self.assertEqual(request.url.params["longitude"], "32.86")
            self.assertEqual(request.url.params["current"], "temperature_2m")
            return httpx.Response(200, json={"current": {"temperature_2m": 18.5}})

        response = await self.request(handler)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"temperature_c": 18.5})

    async def test_provider_error(self):
        response = await self.request(
            lambda _: httpx.Response(400, json={"error": True, "reason": "Invalid"})
        )
        self.assertEqual(response.status_code, 502)

    async def test_missing_temperature(self):
        response = await self.request(lambda _: httpx.Response(200, json={}))
        self.assertEqual(response.status_code, 502)

    async def test_provider_timeout(self):
        def handler(request):
            raise httpx.ReadTimeout("Timed out", request=request)

        response = await self.request(handler)
        self.assertEqual(response.status_code, 504)

    async def test_invalid_coordinates(self):
        def handler(_):
            self.fail("Invalid coordinates should not reach the provider")

        response = await self.request(handler, "/weather?latitude=91")
        self.assertEqual(response.status_code, 422)

    async def test_original_greeting(self):
        def handler(_):
            self.fail("Greeting should not call the weather provider")

        response = await self.request(handler, "/greeting?name=Ada")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Hello, Ada!"})


if __name__ == "__main__":
    unittest.main()
