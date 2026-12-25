"""A client library for accessing Open-Meteo Weather Forecast API"""

from .client import AuthenticatedClient, Client

__all__ = (
    "AuthenticatedClient",
    "Client",
)
