"""The Astrolabe API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


class HorizonsApi:
    """One method per Astrolabe Horizons API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def ephemeris_query(
        self,
        format: str | None = None,
        command: str | None = None,
        obj_data: str | None = None,
        make_ephem: str | None = None,
        ephem_type: str | None = None,
        center: str | None = None,
        start_time: str | None = None,
        stop_time: str | None = None,
        step_size: str | None = None,
        quantities: str | None = None,
    ) -> dict[str, Any]:
        """GET /api/horizons.api: JPL Horizons ephemeris, object data and element query."""
        return _send(
            self._http.get,
            "/api/horizons.api",
            params=_compact(
                {
                    "format": format,
                    "COMMAND": command,
                    "OBJ_DATA": obj_data,
                    "MAKE_EPHEM": make_ephem,
                    "EPHEM_TYPE": ephem_type,
                    "CENTER": center,
                    "START_TIME": start_time,
                    "STOP_TIME": stop_time,
                    "STEP_SIZE": step_size,
                    "QUANTITIES": quantities,
                }
            ),
        )


class ExoplanetTapApi:
    """One method per Astrolabe Exoplanet Tap API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def tap_sync(
        self, query: str | None = None, format: str | None = None
    ) -> dict[str, Any]:
        """GET /TAP/sync: Synchronous TAP query against the exoplanet archive."""
        return _send(
            self._http.get,
            "/TAP/sync",
            params=_compact({"query": query, "format": format}),
        )

    def tap_async(
        self, query: str, responseformat: str | None = None
    ) -> dict[str, Any]:
        """POST /TAP/async: Submit an asynchronous TAP job (UWS pattern)."""
        return _send(
            self._http.post,
            "/TAP/async",
            json=_compact({"query": query, "responseformat": responseformat}),
        )


class GaiaTapApi:
    """One method per Astrolabe Gaia Tap API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def tap_capabilities(self) -> dict[str, Any]:
        """GET /tap/capabilities: Gaia TAP service capabilities."""
        return _send(
            self._http.get,
            "/tap/capabilities",
        )

    def tap_sync(
        self,
        request: str | None = None,
        lang: str | None = None,
        query: str | None = None,
        format: str | None = None,
    ) -> dict[str, Any]:
        """GET /tap/sync: Synchronous TAP query against the Gaia archive."""
        return _send(
            self._http.get,
            "/tap/sync",
            params=_compact(
                {"request": request, "lang": lang, "query": query, "format": format}
            ),
        )


class SwpcApi:
    """One method per Astrolabe Swpc API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def solar_regions(self) -> dict[str, Any]:
        """GET /json/solar_regions.json: Active solar regions."""
        return _send(
            self._http.get,
            "/json/solar_regions.json",
        )

    def planetary_k_index(self) -> dict[str, Any]:
        """GET /json/planetary_k_index_1m.json: Planetary K-index."""
        return _send(
            self._http.get,
            "/json/planetary_k_index_1m.json",
        )

    def boulder_k_index(self) -> dict[str, Any]:
        """GET /json/boulder_k_index_1m.json: Boulder K-index."""
        return _send(
            self._http.get,
            "/json/boulder_k_index_1m.json",
        )

    def solar_radio_flux(self) -> dict[str, Any]:
        """GET /json/solar_radio_flux.json: Solar radio flux."""
        return _send(
            self._http.get,
            "/json/solar_radio_flux.json",
        )

    def sunspot_report(self) -> dict[str, Any]:
        """GET /json/sunspot_report.json: Sunspot report."""
        return _send(
            self._http.get,
            "/json/sunspot_report.json",
        )

    def edited_events(self) -> dict[str, Any]:
        """GET /json/edited_events.json: Edited solar and geomagnetic event list."""
        return _send(
            self._http.get,
            "/json/edited_events.json",
        )

    def forecast_45day(self) -> dict[str, Any]:
        """GET /json/45-day-forecast.json: 45-day forecast."""
        return _send(
            self._http.get,
            "/json/45-day-forecast.json",
        )

    def goes_xrays(self) -> dict[str, Any]:
        """GET /json/goes/primary/xrays-6-hour.json: GOES primary X-ray flux."""
        return _send(
            self._http.get,
            "/json/goes/primary/xrays-6-hour.json",
        )

    def solar_probabilities(self) -> dict[str, Any]:
        """GET /json/solar_probabilities.json: Solar flare probabilities."""
        return _send(
            self._http.get,
            "/json/solar_probabilities.json",
        )

    def f107_cm_flux(self) -> dict[str, Any]:
        """GET /json/f107_cm_flux.json: F10.7 cm flux."""
        return _send(
            self._http.get,
            "/json/f107_cm_flux.json",
        )

    def aurora_latest(self) -> dict[str, Any]:
        """GET /json/ovation_aurora_latest.json: Latest OVATION aurora."""
        return _send(
            self._http.get,
            "/json/ovation_aurora_latest.json",
        )

    def solar_wind_enlil(self) -> dict[str, Any]:
        """GET /json/enlil_time_series.json: ENLIL solar wind time series: speed, density, temperature and IMF."""
        return _send(
            self._http.get,
            "/json/enlil_time_series.json",
        )

    def icao_advisories(self) -> dict[str, Any]:
        """GET /json/icao-space-weather-advisories.json: ICAO space weather advisories."""
        return _send(
            self._http.get,
            "/json/icao-space-weather-advisories.json",
        )
