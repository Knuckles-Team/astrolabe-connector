"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

HORIZONS_API_CONTRACTS = (
    ToolUseContract(
        "horizons-api",
        (
            ToolStep(
                "horizons_ephemeris_query",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
HORIZONS_API_LINKS = (
    SurfaceLink(
        "horizons-api",
        tools=("horizons_ephemeris_query",),
        prompts=("astrolabe-operator", "astrolabe-steward"),
        skills=("astrolabe-operations",),
    ),
)
