"""Solar resource data tool."""

from clients.nrel import get_solar_resource as fetch_solar_resource
from models.schemas import SolarResourceResult


async def lookup_solar_resource(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
) -> SolarResourceResult:
    """Get solar resource data (DNI, GHI, tilt irradiance) for a given location."""
    data = await fetch_solar_resource(address=address, lat=lat, lon=lon)

    outputs = data["outputs"]
    avg_dni = outputs["avg_dni"]["annual"]
    avg_ghi = outputs["avg_ghi"]["annual"]
    avg_lat_tilt = outputs["avg_lat_tilt"]["annual"]

    return SolarResourceResult(
        avg_dni=avg_dni,
        avg_ghi=avg_ghi,
        avg_lat_tilt=avg_lat_tilt,
        nearest_station_name=outputs.get("avg_dni", {}).get("station_id", "Unknown"),
        station_distance_miles=0.0,  # API doesn't directly expose this; placeholder
    )
