# astrolabe-connector

![PyPI - Version](https://img.shields.io/pypi/v/astrolabe-connector)
![PyPI - License](https://img.shields.io/pypi/l/astrolabe-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/astrolabe-connector)

> MCP connector for Astrolabe.

## Overview

The connector serves the Astrolabe API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `horizons_ephemeris_query` | JPL Horizons ephemeris, object data and element query |
| `exoplanet_tap_tap_sync` | Synchronous TAP query against the exoplanet archive |
| `exoplanet_tap_tap_async` | Submit an asynchronous TAP job (UWS pattern) |
| `gaia_tap_tap_capabilities` | Gaia TAP service capabilities |
| `gaia_tap_tap_sync` | Synchronous TAP query against the Gaia archive |
| `swpc_solar_regions` | Active solar regions |
| `swpc_planetary_k_index` | Planetary K-index |
| `swpc_boulder_k_index` | Boulder K-index |
| `swpc_solar_radio_flux` | Solar radio flux |
| `swpc_sunspot_report` | Sunspot report |
| `swpc_edited_events` | Edited solar and geomagnetic event list |
| `swpc_forecast_45day` | 45-day forecast |
| `swpc_goes_xrays` | GOES primary X-ray flux |
| `swpc_solar_probabilities` | Solar flare probabilities |
| `swpc_f107_cm_flux` | F10.7 cm flux |
| `swpc_aurora_latest` | Latest OVATION aurora |
| `swpc_solar_wind_enlil` | ENLIL solar wind time series: speed, density, temperature and IMF |
| `swpc_icao_advisories` | ICAO space weather advisories |

## Data sources

Declared in `astrolabe_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `horizons_horizons_ephemeris` | `horizons_ephemeris_query` | `HorizonsEphemeris` |
| `exoplanet_tap_exoplanet_record` | `exoplanet_tap_tap_sync` | `ExoplanetRecord` |
| `gaia_tap_gaia_source` | `gaia_tap_tap_capabilities` | `GaiaSource` |
| `swpc_space_weather_feed` | `swpc_solar_regions` | `SpaceWeatherFeed` |

## Installation

```bash
pip install astrolabe-connector
astrolabe-connector --transport stdio
```

For HTTP, `astrolabe-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `ASTROLABE_HORIZONS_BASE_URL` | Endpoint | The horizons API base URL. |
| `ASTROLABE_EXO_BASE_URL` | Endpoint | The exoplanet_tap API base URL. |
| `ASTROLABE_GAIA_BASE_URL` | Endpoint | The gaia_tap API base URL. |
| `ASTROLABE_SWPC_BASE_URL` | Endpoint | The swpc API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/astrolabe-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/astrolabe-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
