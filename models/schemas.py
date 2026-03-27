"""Pydantic schemas for solar-mcp tool inputs and outputs."""

from pydantic import BaseModel, Field


# --- AHJ Schemas ---


class AHJResult(BaseModel):
    ahj_name: str
    ahj_id: str
    building_code: str
    electrical_code: str
    fire_code: str
    permit_authority: str
    inspection_body: str
    contact_name: str
    contact_email: str
    contact_phone: str
    website: str


class AHJRequirementsResult(BaseModel):
    ahj_id: str
    nec_version: str
    ibc_version: str
    irc_version: str
    special_requirements: list[str]
    permit_process_notes: str
    online_submission: bool
    typical_turnaround_days: int


# --- PVWatts Schemas ---


class StationInfo(BaseModel):
    city: str
    state: str
    solar_resource_file: str
    distance_km: float


class PVWattsResult(BaseModel):
    ac_annual_kwh: float
    ac_monthly_kwh: list[float] = Field(description="12 monthly values in kWh")
    solrad_annual: float
    capacity_factor: float
    station_info: StationInfo


# --- Solar Resource Schemas ---


class SolarResourceResult(BaseModel):
    avg_dni: float = Field(description="Average Direct Normal Irradiance (kWh/m²/day)")
    avg_ghi: float = Field(description="Average Global Horizontal Irradiance (kWh/m²/day)")
    avg_lat_tilt: float = Field(description="Average irradiance at latitude tilt (kWh/m²/day)")
    nearest_station_name: str
    station_distance_miles: float
