"""NREL API client for PVWatts v8 and Solar Resource Data.

NREL dropped the 'address' parameter from all APIs in Feb 2025.
We geocode addresses via the US Census Geocoder (free, no key required)
before passing lat/lon to NREL.
"""

import os

import httpx

BASE_URL = "https://developer.nrel.gov"
CENSUS_GEOCODER_URL = "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress"


def _api_key() -> str:
    key = os.environ.get("NREL_API_KEY")
    if not key:
        raise RuntimeError("NREL_API_KEY environment variable is not set")
    return key


async def _geocode_address(address: str) -> tuple[float, float]:
    """Geocode an address to (lat, lon) using the US Census Geocoder."""
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(
            CENSUS_GEOCODER_URL,
            params={
                "address": address,
                "benchmark": "Public_AR_Current",
                "format": "json",
            },
        )
        resp.raise_for_status()
        data = resp.json()

    matches = data["result"]["addressMatches"]
    if not matches:
        raise ValueError(f"Could not geocode address: {address}")

    coords = matches[0]["coordinates"]
    return coords["y"], coords["x"]


async def _resolve_location(
    address: str | None, lat: float | None, lon: float | None
) -> tuple[float, float]:
    """Resolve address or lat/lon to a (lat, lon) tuple."""
    if lat is not None and lon is not None:
        return lat, lon
    if address:
        return await _geocode_address(address)
    raise ValueError("Provide either address or lat/lon")


async def get_pvwatts(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
    system_capacity: float,
    tilt: float = 20,
    azimuth: float = 180,
    array_type: int = 1,
    module_type: int = 0,
    losses: float = 14,
) -> dict:
    """Call PVWatts v8 API and return the raw JSON response."""
    resolved_lat, resolved_lon = await _resolve_location(address, lat, lon)

    params: dict = {
        "api_key": _api_key(),
        "lat": resolved_lat,
        "lon": resolved_lon,
        "system_capacity": system_capacity,
        "tilt": tilt,
        "azimuth": azimuth,
        "array_type": array_type,
        "module_type": module_type,
        "losses": losses,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(f"{BASE_URL}/api/pvwatts/v8.json", params=params)
        resp.raise_for_status()
        return resp.json()


async def get_solar_resource(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
) -> dict:
    """Call NREL Solar Resource Data API and return the raw JSON response."""
    resolved_lat, resolved_lon = await _resolve_location(address, lat, lon)

    params: dict = {
        "api_key": _api_key(),
        "lat": resolved_lat,
        "lon": resolved_lon,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(f"{BASE_URL}/api/solar/solar_resource/v1.json", params=params)
        resp.raise_for_status()
        return resp.json()
