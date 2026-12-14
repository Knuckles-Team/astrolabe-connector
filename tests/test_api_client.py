"""Tests of the Astrolabe client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from astrolabe_connector.api_client import (
    ExoplanetTapApi,
    GaiaTapApi,
    HorizonsApi,
    SwpcApi,
)
from astrolabe_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        HorizonsApi,
        "ephemeris_query",
        "get",
        "/api/horizons.api",
        {
            "format": "x",
            "command": "x",
            "obj_data": "x",
            "make_ephem": "x",
            "ephem_type": "x",
            "center": "x",
            "start_time": "x",
            "stop_time": "x",
            "step_size": "x",
            "quantities": "x",
        },
        {
            "format": "x",
            "COMMAND": "x",
            "OBJ_DATA": "x",
            "MAKE_EPHEM": "x",
            "EPHEM_TYPE": "x",
            "CENTER": "x",
            "START_TIME": "x",
            "STOP_TIME": "x",
            "STEP_SIZE": "x",
            "QUANTITIES": "x",
        },
        None,
    ),
    (
        ExoplanetTapApi,
        "tap_sync",
        "get",
        "/TAP/sync",
        {"query": "x", "format": "x"},
        {"query": "x", "format": "x"},
        None,
    ),
    (
        ExoplanetTapApi,
        "tap_async",
        "post",
        "/TAP/async",
        {"query": "x", "responseformat": "x"},
        {},
        {"query": "x", "responseformat": "x"},
    ),
    (GaiaTapApi, "tap_capabilities", "get", "/tap/capabilities", {}, {}, None),
    (
        GaiaTapApi,
        "tap_sync",
        "get",
        "/tap/sync",
        {"request": "x", "lang": "x", "query": "x", "format": "x"},
        {"request": "x", "lang": "x", "query": "x", "format": "x"},
        None,
    ),
    (SwpcApi, "solar_regions", "get", "/json/solar_regions.json", {}, {}, None),
    (
        SwpcApi,
        "planetary_k_index",
        "get",
        "/json/planetary_k_index_1m.json",
        {},
        {},
        None,
    ),
    (SwpcApi, "boulder_k_index", "get", "/json/boulder_k_index_1m.json", {}, {}, None),
    (SwpcApi, "solar_radio_flux", "get", "/json/solar_radio_flux.json", {}, {}, None),
    (SwpcApi, "sunspot_report", "get", "/json/sunspot_report.json", {}, {}, None),
    (SwpcApi, "edited_events", "get", "/json/edited_events.json", {}, {}, None),
    (SwpcApi, "forecast_45day", "get", "/json/45-day-forecast.json", {}, {}, None),
    (
        SwpcApi,
        "goes_xrays",
        "get",
        "/json/goes/primary/xrays-6-hour.json",
        {},
        {},
        None,
    ),
    (
        SwpcApi,
        "solar_probabilities",
        "get",
        "/json/solar_probabilities.json",
        {},
        {},
        None,
    ),
    (SwpcApi, "f107_cm_flux", "get", "/json/f107_cm_flux.json", {}, {}, None),
    (SwpcApi, "aurora_latest", "get", "/json/ovation_aurora_latest.json", {}, {}, None),
    (SwpcApi, "solar_wind_enlil", "get", "/json/enlil_time_series.json", {}, {}, None),
    (
        SwpcApi,
        "icao_advisories",
        "get",
        "/json/icao-space-weather-advisories.json",
        {},
        {},
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-ASTROLABE-CONNECTOR-R001
@pytest.mark.spec("CONN-ASTROLABE-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-ASTROLABE-CONNECTOR-R002
@pytest.mark.spec("CONN-ASTROLABE-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = HorizonsApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-ASTROLABE-CONNECTOR-R002
@pytest.mark.spec("CONN-ASTROLABE-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = HorizonsApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-ASTROLABE-CONNECTOR-R002
@pytest.mark.spec("CONN-ASTROLABE-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"
