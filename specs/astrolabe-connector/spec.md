# CONN-ASTROLABE-CONNECTOR — Astrolabe connector

Owner: astrolabe-connector.

## Outcome

The Astrolabe connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Astrolabe.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Astrolabe operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Astrolabe tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Astrolabe upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Astrolabe record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which astrolabe bodies and exoplanets resolve through concordance identities, and which theorema sequences enumerate their orbital periods?

- Join keys: Horizons body name and Gaia source_id to concordance QID; period values to OEIS sequences
- OWL: HorizonsEphemeris identityBridge core:IdentityGroup; ExoplanetRecord periodicSequence core:Series
- SHACL: every ephemeris body carries an identity bridge; every exoplanet record with a period names its series
- UQL: SELECT ?b ?id WHERE { ?b a as:HorizonsEphemeris ; as:identityBridge ?id }

The join properties the ontology declares for this question:

- `:identityBridge` joins `:HorizonsEphemeris` onto the declared core class `core:IdentityGroup`.
- `:periodicSequence` joins `:ExoplanetRecord` onto the declared core class `core:Series`.

### CQ-2 Which space weather events in astrolabe disrupt the services that townsquare communities and breakwater coastlines depend on?

- Join keys: SWPC event time windows to community alert windows and coastal gauge windows
- OWL: SpaceWeatherFeed issuedAsAlert core:Alert
- SHACL: every disruption event maps to an alert with a time window
- UQL: SELECT ?f ?a WHERE { ?f a as:SpaceWeatherFeed ; as:issuedAsAlert ?a }

The join properties the ontology declares for this question:

- `:issuedAsAlert` joins `:SpaceWeatherFeed` onto the declared core class `core:Alert`.

### CQ-3 Which Gaia sources mark the stellar context for the stratigraph sites and concordance identities in the same sky region?

- Join keys: Gaia source_id and sky coordinates to site region and identity
- OWL: GaiaSource locatedInRegion core:Region
- SHACL: every Gaia source carries a sky region
- UQL: SELECT ?g ?r WHERE { ?g a as:GaiaSource ; as:locatedInRegion ?r }

The join properties the ontology declares for this question:

- `:locatedInRegion` joins `:GaiaSource` onto the declared core class `core:Region`.
