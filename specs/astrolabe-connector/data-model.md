# CONN-ASTROLABE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-ASTROLABE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `astrolabe_connector/ontology/astrolabe.ttl`.

## Record classes

- `HorizonsEphemeris` (Horizons Ephemeris) rolls up onto `core:Observation`, `core:Concept`.
  - Source `horizons_horizons_ephemeris` read by `horizons_ephemeris_query`; the id is `id`; fields: `id` from `id`.
- `ExoplanetRecord` (Exoplanet Record) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `exoplanet_tap_exoplanet_record` read by `exoplanet_tap_tap_sync`; the id is `id`; fields: `id` from `id`.
- `GaiaSource` (Gaia Source) rolls up onto `core:ScientificEntity`, `core:Concept`.
  - Source `gaia_tap_gaia_source` read by `gaia_tap_tap_capabilities`; the id is `id`; fields: `id` from `id`.
- `SpaceWeatherFeed` (Space Weather Feed) rolls up onto `core:Observation`, `core:Concept`.
  - Source `swpc_space_weather_feed` read by `swpc_solar_regions`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `identityBridge` joins `HorizonsEphemeris` onto the core class `IdentityGroup`.
- `periodicSequence` joins `ExoplanetRecord` onto the core class `Series`.
- `issuedAsAlert` joins `SpaceWeatherFeed` onto the core class `Alert`.
- `locatedInRegion` joins `GaiaSource` onto the core class `Region`.
