"""Tests for PVWatts and Solar Resource tools.

These tests mock the NREL API responses to avoid requiring an API key in CI.
"""

import pytest

from models.schemas import PVWattsResult, SolarResourceResult
from tools.pvwatts import lookup_pvwatts
from tools.solar_resource import lookup_solar_resource


# --- PVWatts tests ---

MOCK_PVWATTS_RESPONSE = {
    "outputs": {
        "ac_annual": 7520.5,
        "ac_monthly": [420.1, 480.2, 610.3, 680.4, 750.5, 780.6, 800.7, 770.8, 650.9, 560.0, 450.1, 370.9],
        "solrad_annual": 4.52,
        "capacity_factor": 17.1,
    },
    "station_info": {
        "city": "Cincinnati",
        "state": "OH",
        "solar_resource_file": "W84N39.csv",
        "distance": 12.3,
    },
}


@pytest.mark.asyncio
async def test_lookup_pvwatts(monkeypatch):
    async def mock_get_pvwatts(**kwargs):
        return MOCK_PVWATTS_RESPONSE

    monkeypatch.setattr("tools.pvwatts.get_pvwatts", mock_get_pvwatts)

    result = await lookup_pvwatts(
        address="4860 Drake Rd, Indian Hill, OH 45243",
        system_capacity_kw=5.0,
    )
    assert isinstance(result, PVWattsResult)
    assert result.ac_annual_kwh == 7520.5
    assert len(result.ac_monthly_kwh) == 12
    assert result.station_info.city == "Cincinnati"


@pytest.mark.asyncio
async def test_lookup_pvwatts_with_latlon(monkeypatch):
    async def mock_get_pvwatts(**kwargs):
        assert kwargs["lat"] == 39.18
        assert kwargs["lon"] == -84.35
        return MOCK_PVWATTS_RESPONSE

    monkeypatch.setattr("tools.pvwatts.get_pvwatts", mock_get_pvwatts)

    result = await lookup_pvwatts(lat=39.18, lon=-84.35, system_capacity_kw=8.0)
    assert isinstance(result, PVWattsResult)


# --- Solar Resource tests ---

MOCK_SOLAR_RESOURCE_RESPONSE = {
    "outputs": {
        "avg_dni": {"annual": 4.05, "monthly": {}, "station_id": "724210"},
        "avg_ghi": {"annual": 4.15, "monthly": {}},
        "avg_lat_tilt": {"annual": 4.72, "monthly": {}},
    },
}


@pytest.mark.asyncio
async def test_lookup_solar_resource(monkeypatch):
    async def mock_fetch(**kwargs):
        return MOCK_SOLAR_RESOURCE_RESPONSE

    monkeypatch.setattr("tools.solar_resource.fetch_solar_resource", mock_fetch)

    result = await lookup_solar_resource(
        address="4860 Drake Rd, Indian Hill, OH 45243"
    )
    assert isinstance(result, SolarResourceResult)
    assert result.avg_dni == 4.05
    assert result.avg_ghi == 4.15
    assert result.avg_lat_tilt == 4.72


@pytest.mark.asyncio
async def test_lookup_solar_resource_with_latlon(monkeypatch):
    async def mock_fetch(**kwargs):
        assert kwargs["lat"] == 39.01
        assert kwargs["lon"] == -84.49
        return MOCK_SOLAR_RESOURCE_RESPONSE

    monkeypatch.setattr("tools.solar_resource.fetch_solar_resource", mock_fetch)

    result = await lookup_solar_resource(lat=39.01, lon=-84.49)
    assert isinstance(result, SolarResourceResult)
