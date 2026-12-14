"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="horizons_ephemeris_query",
        source_id="horizons_horizons_ephemeris",
        record_type="HorizonsEphemeris",
        id_field="id",
        ontology_class="HorizonsEphemeris",
        fields={"id": "id"},
    ),
    source_meta(
        tool="exoplanet_tap_tap_sync",
        source_id="exoplanet_tap_exoplanet_record",
        record_type="ExoplanetRecord",
        id_field="id",
        ontology_class="ExoplanetRecord",
        fields={"id": "id"},
    ),
    source_meta(
        tool="gaia_tap_tap_capabilities",
        source_id="gaia_tap_gaia_source",
        record_type="GaiaSource",
        id_field="id",
        ontology_class="GaiaSource",
        fields={"id": "id"},
    ),
    source_meta(
        tool="swpc_solar_regions",
        source_id="swpc_space_weather_feed",
        record_type="SpaceWeatherFeed",
        id_field="id",
        ontology_class="SpaceWeatherFeed",
        fields={"id": "id"},
    ),
)
