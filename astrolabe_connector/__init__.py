"""MCP connector for Astrolabe."""

from scion_sdk.connector import Connector

from .api_client import ExoplanetTapApi, GaiaTapApi, HorizonsApi, SwpcApi
from .auth import (
    get_exoplanet_tap_client,
    get_gaia_tap_client,
    get_horizons_client,
    get_swpc_client,
)

connector = Connector(
    api=HorizonsApi,
    get_client=get_horizons_client,
    tool_prefix="horizons",
    verbose_targets=(
        {
            "client_cls": ExoplanetTapApi,
            "get_client": get_exoplanet_tap_client,
            "prefix": "exoplanet_tap",
        },
        {
            "client_cls": GaiaTapApi,
            "get_client": get_gaia_tap_client,
            "prefix": "gaia_tap",
        },
        {"client_cls": SwpcApi, "get_client": get_swpc_client, "prefix": "swpc"},
    ),
    instructions="Operate Astrolabe. Read before you change; confirm before you delete.",
)
