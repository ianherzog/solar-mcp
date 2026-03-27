"""PVWatts estimation tool."""

from clients.nrel import get_pvwatts
from models.schemas import PVWattsResult, StationInfo


async def lookup_pvwatts(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
    system_capacity_kw: float,
    tilt: float = 20,
    azimuth: float = 180,
    array_type: int = 1,
    module_type: int = 0,
    losses: float = 14,
) -> PVWattsResult:
    """Get a PVWatts v8 solar production estimate for a given location and system configuration."""
    data = await get_pvwatts(
        address=address,
        lat=lat,
        lon=lon,
        system_capacity=system_capacity_kw,
        tilt=tilt,
        azimuth=azimuth,
        array_type=array_type,
        module_type=module_type,
        losses=losses,
    )

    outputs = data["outputs"]
    station = data["station_info"]

    return PVWattsResult(
        ac_annual_kwh=outputs["ac_annual"],
        ac_monthly_kwh=outputs["ac_monthly"],
        solrad_annual=outputs["solrad_annual"],
        capacity_factor=outputs["capacity_factor"],
        station_info=StationInfo(
            city=station["city"],
            state=station["state"],
            solar_resource_file=station["solar_resource_file"],
            distance_km=station["distance"],
        ),
    )
