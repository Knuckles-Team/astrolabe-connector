---
name: astrolabe-operations
skill_type: skill
domain: connector
description: Operate Astrolabe through its MCP tools. Use when reading or changing Astrolabe records.
---

# Astrolabe operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Horizons
- `horizons_ephemeris_query`: read. JPL Horizons ephemeris, object data and element query.

## Exoplanet Tap
- `exoplanet_tap_tap_sync`: read. Synchronous TAP query against the exoplanet archive.
- `exoplanet_tap_tap_async`: write. Submit an asynchronous TAP job (UWS pattern).

## Gaia Tap
- `gaia_tap_tap_capabilities`: read. Gaia TAP service capabilities.
- `gaia_tap_tap_sync`: read. Synchronous TAP query against the Gaia archive.

## Swpc
- `swpc_solar_regions`: read. Active solar regions.
- `swpc_planetary_k_index`: read. Planetary K-index.
- `swpc_boulder_k_index`: read. Boulder K-index.
- `swpc_solar_radio_flux`: read. Solar radio flux.
- `swpc_sunspot_report`: read. Sunspot report.
- `swpc_edited_events`: read. Edited solar and geomagnetic event list.
- `swpc_forecast_45day`: read. 45-day forecast.
- `swpc_goes_xrays`: read. GOES primary X-ray flux.
- `swpc_solar_probabilities`: read. Solar flare probabilities.
- `swpc_f107_cm_flux`: read. F10.7 cm flux.
- `swpc_aurora_latest`: read. Latest OVATION aurora.
- `swpc_solar_wind_enlil`: read. ENLIL solar wind time series: speed, density, temperature and IMF.
- `swpc_icao_advisories`: read. ICAO space weather advisories.
