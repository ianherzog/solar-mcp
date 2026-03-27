"""Tests for AHJ lookup tools."""

import pytest

from tools.ahj import lookup_ahj, lookup_ahj_requirements


@pytest.mark.asyncio
async def test_lookup_ahj_by_address_indian_hill():
    result = await lookup_ahj(address="4860 Drake Rd, Indian Hill, OH 45243")
    assert result.ahj_name == "Village of Indian Hill"
    assert result.ahj_id == "AHJ-OH-INDIANHILL"
    assert "NEC" in result.electrical_code


@pytest.mark.asyncio
async def test_lookup_ahj_by_address_taylor_mill():
    result = await lookup_ahj(address="848 Robertson Rd, Taylor Mill, KY 41015")
    assert result.ahj_name == "City of Taylor Mill"
    assert result.ahj_id == "AHJ-KY-TAYLORMILL"


@pytest.mark.asyncio
async def test_lookup_ahj_by_address_batavia():
    result = await lookup_ahj(address="4293 Armstrong Blvd, Batavia Township, OH 45103")
    assert result.ahj_name == "Batavia Township"
    assert result.ahj_id == "AHJ-OH-BATAVIA"


@pytest.mark.asyncio
async def test_lookup_ahj_by_address_burlington():
    result = await lookup_ahj(address="2615 Myrtle Ln, Burlington, KY 41005")
    assert result.ahj_name == "Boone County"
    assert result.ahj_id == "AHJ-KY-BOONE"


@pytest.mark.asyncio
async def test_lookup_ahj_unknown_address():
    with pytest.raises(ValueError, match="No AHJ found"):
        await lookup_ahj(address="123 Fake St, Nowhere, XX 00000")


@pytest.mark.asyncio
async def test_lookup_ahj_no_input():
    with pytest.raises(ValueError, match="Provide either"):
        await lookup_ahj()


@pytest.mark.asyncio
async def test_lookup_ahj_requirements():
    result = await lookup_ahj_requirements(ahj_id="AHJ-OH-INDIANHILL")
    assert result.ahj_id == "AHJ-OH-INDIANHILL"
    assert result.nec_version == "NEC 2023"
    assert result.typical_turnaround_days == 21
    assert len(result.special_requirements) > 0


@pytest.mark.asyncio
async def test_lookup_ahj_requirements_unknown():
    with pytest.raises(ValueError, match="No requirements found"):
        await lookup_ahj_requirements(ahj_id="AHJ-NONEXISTENT")


@pytest.mark.asyncio
async def test_all_mock_ahjs_have_requirements():
    """Every AHJ in the mock database should have corresponding requirements."""
    from clients.sunspec import _MOCK_AHJS, _MOCK_REQUIREMENTS

    for ahj_id in _MOCK_AHJS:
        assert ahj_id in _MOCK_REQUIREMENTS, f"Missing requirements for {ahj_id}"
