"""AHJ lookup tools."""

from clients.sunspec import get_ahj, get_ahj_requirements
from models.schemas import AHJRequirementsResult, AHJResult


async def lookup_ahj(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
) -> AHJResult:
    """Look up the Authority Having Jurisdiction (AHJ) for a solar installation address.

    Provide either an address OR lat/lon coordinates. Returns building codes,
    electrical codes, permit authority, and contact information for the local AHJ.
    """
    if not address and (lat is None or lon is None):
        raise ValueError("Provide either an address or both lat and lon")

    result = await get_ahj(address=address, lat=lat, lon=lon)
    if not result:
        raise ValueError(
            f"No AHJ found for the given location. "
            f"Currently only Cincinnati-area AHJs are available in mock data."
        )
    return result


async def lookup_ahj_requirements(*, ahj_id: str) -> AHJRequirementsResult:
    """Look up detailed permitting requirements for a specific AHJ.

    Use the ahj_id returned from lookup_ahj. Returns code versions,
    special requirements, permit process details, and typical turnaround times.
    """
    result = await get_ahj_requirements(ahj_id=ahj_id)
    if not result:
        raise ValueError(f"No requirements found for AHJ ID: {ahj_id}")
    return result
