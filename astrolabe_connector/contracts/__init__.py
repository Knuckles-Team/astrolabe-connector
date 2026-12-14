"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .exoplanet_tap_tap import EXOPLANET_TAP_TAP_CONTRACTS, EXOPLANET_TAP_TAP_LINKS
from .gaia_tap_tap import GAIA_TAP_TAP_CONTRACTS, GAIA_TAP_TAP_LINKS
from .horizons_api import HORIZONS_API_CONTRACTS, HORIZONS_API_LINKS
from .swpc_json import SWPC_JSON_CONTRACTS, SWPC_JSON_LINKS

CONTRACTS = (
    *HORIZONS_API_CONTRACTS,
    *EXOPLANET_TAP_TAP_CONTRACTS,
    *GAIA_TAP_TAP_CONTRACTS,
    *SWPC_JSON_CONTRACTS,
)
LINKS = (
    *HORIZONS_API_LINKS,
    *EXOPLANET_TAP_TAP_LINKS,
    *GAIA_TAP_TAP_LINKS,
    *SWPC_JSON_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=("horizons-api", "exoplanet_tap-tap", "gaia_tap-tap", "swpc-json"),
    ),
)
