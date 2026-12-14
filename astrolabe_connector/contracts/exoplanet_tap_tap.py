"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXOPLANET_TAP_TAP_CONTRACTS = (
    ToolUseContract(
        "exoplanet_tap-tap",
        (
            ToolStep(
                "exoplanet_tap_tap_sync",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "exoplanet_tap_tap_async",
                params=("query",),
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
EXOPLANET_TAP_TAP_LINKS = (
    SurfaceLink(
        "exoplanet_tap-tap",
        tools=("exoplanet_tap_tap_sync", "exoplanet_tap_tap_async"),
        prompts=("astrolabe-operator", "astrolabe-steward"),
        skills=("astrolabe-operations",),
    ),
)
