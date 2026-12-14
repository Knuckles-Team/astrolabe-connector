"""The place each Astrolabe upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import ExoplanetTapApi, GaiaTapApi, HorizonsApi, SwpcApi

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_horizons_http = client_factory(
    url_env="ASTROLABE_HORIZONS_BASE_URL",
    auth=NoAuth(),
    tls="horizons",
    delegation=True,
)

_exoplanet_tap_http = client_factory(
    url_env="ASTROLABE_EXO_BASE_URL",
    auth=NoAuth(),
    tls="exoplanet_tap",
    delegation=True,
)

_gaia_tap_http = client_factory(
    url_env="ASTROLABE_GAIA_BASE_URL",
    auth=NoAuth(),
    tls="gaia_tap",
    delegation=True,
)

_swpc_http = client_factory(
    url_env="ASTROLABE_SWPC_BASE_URL",
    auth=NoAuth(),
    tls="swpc",
    delegation=True,
)


def get_horizons_client() -> HorizonsApi:
    """Return the horizons client over the SDK-governed HTTP client."""
    return HorizonsApi(_horizons_http())


def get_exoplanet_tap_client() -> ExoplanetTapApi:
    """Return the exoplanet_tap client over the SDK-governed HTTP client."""
    return ExoplanetTapApi(_exoplanet_tap_http())


def get_gaia_tap_client() -> GaiaTapApi:
    """Return the gaia_tap client over the SDK-governed HTTP client."""
    return GaiaTapApi(_gaia_tap_http())


def get_swpc_client() -> SwpcApi:
    """Return the swpc client over the SDK-governed HTTP client."""
    return SwpcApi(_swpc_http())
