"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "horizons_horizons_ephemeris",
        ("HorizonsEphemeris",),
        "ASTROLABE_HORIZONS_BASE_URL",
        "horizons_ephemeris_query",
        federation_key="id",
    ),
    DataLocation(
        "exoplanet_tap_exoplanet_record",
        ("ExoplanetRecord",),
        "ASTROLABE_EXO_BASE_URL",
        "exoplanet_tap_tap_sync",
        federation_key="id",
    ),
    DataLocation(
        "gaia_tap_gaia_source",
        ("GaiaSource",),
        "ASTROLABE_GAIA_BASE_URL",
        "gaia_tap_tap_capabilities",
        federation_key="id",
    ),
    DataLocation(
        "swpc_space_weather_feed",
        ("SpaceWeatherFeed",),
        "ASTROLABE_SWPC_BASE_URL",
        "swpc_solar_regions",
        federation_key="id",
    ),
)
