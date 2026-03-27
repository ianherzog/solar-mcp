"""SunSpec AHJ Registry client.

Currently uses mock data for Cincinnati-area AHJs.
Structured so swapping mocks for real HTTP calls is a single clean change —
the tool layer imports get_ahj() and get_ahj_requirements() and never changes.
"""

from models.schemas import AHJRequirementsResult, AHJResult

# ---------------------------------------------------------------------------
# Mock AHJ database — realistic Cincinnati-area authorities
# ---------------------------------------------------------------------------

_MOCK_AHJS: dict[str, dict] = {
    "AHJ-OH-CINCINNATI": {
        "ahj_name": "City of Cincinnati",
        "ahj_id": "AHJ-OH-CINCINNATI",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "City of Cincinnati Dept. of Buildings & Inspections",
        "inspection_body": "City of Cincinnati Dept. of Buildings & Inspections",
        "contact_name": "James Carter",
        "contact_email": "permits@cincinnati-oh.gov",
        "contact_phone": "(513) 352-3276",
        "website": "https://www.cincinnati-oh.gov/buildings",
    },
    "AHJ-KY-COVINGTON": {
        "ahj_name": "City of Covington",
        "ahj_id": "AHJ-KY-COVINGTON",
        "building_code": "Kentucky Building Code 2019",
        "electrical_code": "NEC 2020",
        "fire_code": "Kentucky Fire Prevention Code",
        "permit_authority": "City of Covington Neighborhood Services",
        "inspection_body": "City of Covington Building Inspections",
        "contact_name": "Patricia Hammond",
        "contact_email": "permits@covingtonky.gov",
        "contact_phone": "(859) 292-2181",
        "website": "https://www.covingtonky.gov/government/departments/neighborhood-services",
    },
    "AHJ-KY-BOONE": {
        "ahj_name": "Boone County",
        "ahj_id": "AHJ-KY-BOONE",
        "building_code": "Kentucky Building Code 2019",
        "electrical_code": "NEC 2020",
        "fire_code": "Kentucky Fire Prevention Code",
        "permit_authority": "Boone County Planning Commission",
        "inspection_body": "Boone County Building Inspections",
        "contact_name": "Michael Schwartz",
        "contact_email": "building@boonecountyky.org",
        "contact_phone": "(859) 334-2196",
        "website": "https://www.boonecountyky.org/departments/planning",
    },
    "AHJ-KY-TAYLORMILL": {
        "ahj_name": "City of Taylor Mill",
        "ahj_id": "AHJ-KY-TAYLORMILL",
        "building_code": "Kentucky Building Code 2019",
        "electrical_code": "NEC 2020",
        "fire_code": "Kentucky Fire Prevention Code",
        "permit_authority": "City of Taylor Mill Building Department",
        "inspection_body": "City of Taylor Mill Building Inspections",
        "contact_name": "Robert Neal",
        "contact_email": "building@taylormill.org",
        "contact_phone": "(859) 581-3234",
        "website": "https://www.taylormill.org",
    },
    "AHJ-OH-BEAVERCREEK": {
        "ahj_name": "City of Beavercreek",
        "ahj_id": "AHJ-OH-BEAVERCREEK",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "City of Beavercreek Building Division",
        "inspection_body": "City of Beavercreek Building Division",
        "contact_name": "Susan Walsh",
        "contact_email": "building@beavercreekohio.gov",
        "contact_phone": "(937) 427-5514",
        "website": "https://www.beavercreekohio.gov/building",
    },
    "AHJ-OH-BATHTOWNSHIP": {
        "ahj_name": "Bath Township",
        "ahj_id": "AHJ-OH-BATHTOWNSHIP",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "Greene County Building Regulations",
        "inspection_body": "Greene County Building Regulations",
        "contact_name": "David Liu",
        "contact_email": "building@co.greene.oh.us",
        "contact_phone": "(937) 562-5008",
        "website": "https://www.co.greene.oh.us/building",
    },
    "AHJ-OH-MADEIRA": {
        "ahj_name": "City of Madeira",
        "ahj_id": "AHJ-OH-MADEIRA",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "City of Madeira Building Department",
        "inspection_body": "City of Madeira Building Department",
        "contact_name": "Thomas Martin",
        "contact_email": "building@madeiracity.com",
        "contact_phone": "(513) 272-2208",
        "website": "https://www.madeiracity.com",
    },
    "AHJ-KY-COLDSPRING": {
        "ahj_name": "City of Cold Spring",
        "ahj_id": "AHJ-KY-COLDSPRING",
        "building_code": "Kentucky Building Code 2019",
        "electrical_code": "NEC 2020",
        "fire_code": "Kentucky Fire Prevention Code",
        "permit_authority": "City of Cold Spring Building Department",
        "inspection_body": "City of Cold Spring Building Inspections",
        "contact_name": "Karen Yates",
        "contact_email": "permits@coldspringky.gov",
        "contact_phone": "(859) 441-9604",
        "website": "https://www.coldspringky.gov",
    },
    "AHJ-OH-MIDDLETOWN": {
        "ahj_name": "City of Middletown",
        "ahj_id": "AHJ-OH-MIDDLETOWN",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "City of Middletown Building Division",
        "inspection_body": "City of Middletown Building Division",
        "contact_name": "Angela Brooks",
        "contact_email": "building@cityofmiddletown.org",
        "contact_phone": "(513) 425-7831",
        "website": "https://www.cityofmiddletown.org/building",
    },
    "AHJ-OH-INDIANHILL": {
        "ahj_name": "Village of Indian Hill",
        "ahj_id": "AHJ-OH-INDIANHILL",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "Village of Indian Hill Building Department",
        "inspection_body": "Village of Indian Hill Building Department",
        "contact_name": "Richard Ellison",
        "contact_email": "building@indianhill.gov",
        "contact_phone": "(513) 561-6500",
        "website": "https://www.indianhill.gov",
    },
    "AHJ-OH-BATAVIA": {
        "ahj_name": "Batavia Township",
        "ahj_id": "AHJ-OH-BATAVIA",
        "building_code": "Ohio Building Code (OBC) 2024",
        "electrical_code": "NEC 2023",
        "fire_code": "Ohio Fire Code 2024",
        "permit_authority": "Clermont County Building Department",
        "inspection_body": "Clermont County Building Inspections",
        "contact_name": "Mark Jensen",
        "contact_email": "building@clermontcountyohio.gov",
        "contact_phone": "(513) 732-7213",
        "website": "https://www.clermontcountyohio.gov/building",
    },
}

# Address fragments → AHJ ID mapping for mock address resolution
_ADDRESS_AHJ_MAP: list[tuple[str, str]] = [
    ("indian hill", "AHJ-OH-INDIANHILL"),
    ("taylor mill", "AHJ-KY-TAYLORMILL"),
    ("batavia", "AHJ-OH-BATAVIA"),
    ("burlington", "AHJ-KY-BOONE"),  # Burlington is in Boone County
    ("cincinnati", "AHJ-OH-CINCINNATI"),
    ("covington", "AHJ-KY-COVINGTON"),
    ("boone", "AHJ-KY-BOONE"),
    ("beavercreek", "AHJ-OH-BEAVERCREEK"),
    ("bath township", "AHJ-OH-BATHTOWNSHIP"),
    ("madeira", "AHJ-OH-MADEIRA"),
    ("cold spring", "AHJ-KY-COLDSPRING"),
    ("middletown", "AHJ-OH-MIDDLETOWN"),
]

# Mock lat/lon → AHJ ID (approximate bounding boxes)
_LATLON_AHJ_MAP: list[tuple[tuple[float, float, float, float], str]] = [
    # (lat_min, lat_max, lon_min, lon_max), ahj_id
    ((39.17, 39.20, -84.38, -84.33), "AHJ-OH-INDIANHILL"),
    ((38.99, 39.02, -84.50, -84.47), "AHJ-KY-TAYLORMILL"),
    ((39.05, 39.10, -84.18, -84.13), "AHJ-OH-BATAVIA"),
    ((39.02, 39.05, -84.73, -84.70), "AHJ-KY-BOONE"),
    ((39.08, 39.18, -84.55, -84.48), "AHJ-OH-CINCINNATI"),
]

_MOCK_REQUIREMENTS: dict[str, dict] = {
    "AHJ-OH-CINCINNATI": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Structural engineering stamp required for roof-mount systems > 10 kW",
            "Fire setback: 3 ft from ridge, 3 ft from edges",
            "Rapid shutdown required per NEC 690.12",
        ],
        "permit_process_notes": "Submit online via Cincinnati's ePlans portal. Residential solar typically requires building + electrical permits.",
        "online_submission": True,
        "typical_turnaround_days": 10,
    },
    "AHJ-KY-COVINGTON": {
        "nec_version": "NEC 2020",
        "ibc_version": "IBC 2018 (as adopted by Kentucky)",
        "irc_version": "IRC 2018 (as adopted by Kentucky)",
        "special_requirements": [
            "Licensed electrician must pull electrical permit",
            "Roof structural letter required for systems > 5 kW",
        ],
        "permit_process_notes": "In-person submission at Neighborhood Services. Call ahead for appointment.",
        "online_submission": False,
        "typical_turnaround_days": 14,
    },
    "AHJ-KY-BOONE": {
        "nec_version": "NEC 2020",
        "ibc_version": "IBC 2018 (as adopted by Kentucky)",
        "irc_version": "IRC 2018 (as adopted by Kentucky)",
        "special_requirements": [
            "Zoning review required for ground-mount systems",
            "Licensed electrician must pull electrical permit",
        ],
        "permit_process_notes": "Submit at Boone County Planning Commission office. Residential solar is typically over-the-counter.",
        "online_submission": False,
        "typical_turnaround_days": 7,
    },
    "AHJ-KY-TAYLORMILL": {
        "nec_version": "NEC 2020",
        "ibc_version": "IBC 2018 (as adopted by Kentucky)",
        "irc_version": "IRC 2018 (as adopted by Kentucky)",
        "special_requirements": [
            "Licensed electrician must pull electrical permit",
            "HOA approval documentation may be requested",
        ],
        "permit_process_notes": "Small city — submit at city hall. Quick turnaround for residential solar.",
        "online_submission": False,
        "typical_turnaround_days": 5,
    },
    "AHJ-OH-BEAVERCREEK": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Structural engineering stamp required for systems > 10 kW",
            "Fire setback: 3 ft from ridge, 3 ft from edges",
        ],
        "permit_process_notes": "Submit at Building Division. Online submission planned but not yet available.",
        "online_submission": False,
        "typical_turnaround_days": 10,
    },
    "AHJ-OH-BATHTOWNSHIP": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Permits handled through Greene County Building Regulations",
        ],
        "permit_process_notes": "Submit at Greene County offices. Township does not have its own building department.",
        "online_submission": False,
        "typical_turnaround_days": 12,
    },
    "AHJ-OH-MADEIRA": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Architectural review may be required in historic district",
        ],
        "permit_process_notes": "Submit at city hall. Small volume — usually fast turnaround.",
        "online_submission": False,
        "typical_turnaround_days": 7,
    },
    "AHJ-KY-COLDSPRING": {
        "nec_version": "NEC 2020",
        "ibc_version": "IBC 2018 (as adopted by Kentucky)",
        "irc_version": "IRC 2018 (as adopted by Kentucky)",
        "special_requirements": [
            "Licensed electrician must pull electrical permit",
        ],
        "permit_process_notes": "Submit at city offices. Very small jurisdiction — call ahead.",
        "online_submission": False,
        "typical_turnaround_days": 5,
    },
    "AHJ-OH-MIDDLETOWN": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Structural engineering stamp required for commercial installations",
            "Fire setback: 3 ft from ridge, 3 ft from edges",
        ],
        "permit_process_notes": "Submit at Building Division. Online portal available for document upload.",
        "online_submission": True,
        "typical_turnaround_days": 10,
    },
    "AHJ-OH-INDIANHILL": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Architectural review board approval required",
            "Systems must not be visible from primary road frontage",
            "Ground-mount systems require zoning variance",
        ],
        "permit_process_notes": "Submit at village hall. Architectural review adds 2-4 weeks for solar installations.",
        "online_submission": False,
        "typical_turnaround_days": 21,
    },
    "AHJ-OH-BATAVIA": {
        "nec_version": "NEC 2023",
        "ibc_version": "IBC 2021 (as adopted by Ohio)",
        "irc_version": "IRC 2021 (as adopted by Ohio)",
        "special_requirements": [
            "Permits handled through Clermont County Building Department",
        ],
        "permit_process_notes": "Submit at Clermont County offices. Township does not have its own building department.",
        "online_submission": False,
        "typical_turnaround_days": 10,
    },
}


def _resolve_ahj_id(address: str | None, lat: float | None, lon: float | None) -> str | None:
    """Resolve an address or lat/lon to a mock AHJ ID."""
    if address:
        addr_lower = address.lower()
        for fragment, ahj_id in _ADDRESS_AHJ_MAP:
            if fragment in addr_lower:
                return ahj_id
    elif lat is not None and lon is not None:
        for (lat_min, lat_max, lon_min, lon_max), ahj_id in _LATLON_AHJ_MAP:
            if lat_min <= lat <= lat_max and lon_min <= lon <= lon_max:
                return ahj_id
    return None


async def get_ahj(
    *,
    address: str | None = None,
    lat: float | None = None,
    lon: float | None = None,
) -> AHJResult | None:
    """Look up AHJ information by address or lat/lon.

    When real SunSpec API access is available, replace the body of this function
    with HTTP calls. The signature and return type stay the same.
    """
    ahj_id = _resolve_ahj_id(address, lat, lon)
    if not ahj_id or ahj_id not in _MOCK_AHJS:
        return None
    return AHJResult(**_MOCK_AHJS[ahj_id])


async def get_ahj_requirements(*, ahj_id: str) -> AHJRequirementsResult | None:
    """Look up AHJ permitting requirements by AHJ ID.

    When real SunSpec API access is available, replace the body of this function
    with HTTP calls. The signature and return type stay the same.
    """
    if ahj_id not in _MOCK_REQUIREMENTS:
        return None
    return AHJRequirementsResult(ahj_id=ahj_id, **_MOCK_REQUIREMENTS[ahj_id])
