"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

GAIA_TAP_TAP_CONTRACTS = (
    ToolUseContract(
        "gaia_tap-tap",
        (
            ToolStep(
                "gaia_tap_tap_capabilities",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "gaia_tap_tap_sync",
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
GAIA_TAP_TAP_LINKS = (
    SurfaceLink(
        "gaia_tap-tap",
        tools=("gaia_tap_tap_capabilities", "gaia_tap_tap_sync"),
        prompts=("astrolabe-operator", "astrolabe-steward"),
        skills=("astrolabe-operations",),
    ),
)
