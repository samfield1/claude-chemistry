"""Run the harness on Amazon Bedrock instead of the Anthropic API.

The hackathon account (127696279288, us-west-2) is metered per model, and the 5.x family has a
quota of zero, so it returns AccessDeniedException even though `list-inference-profiles` reports
every profile ACTIVE. The IDs below are the ones that actually answered a `converse` call.

Re-verify with::

    AWS_PROFILE=SAM-scripps uv run python -m claude_chemistry.bedrock

Last verified 2026-12-12: Opus 4.6, Sonnet 4.6 and Haiku 4.5 answer; Opus 5.5 and Sonnet 5.5 are
denied. If the organizers raise the 5.x quota, the only change needed here is OPUS/SONNET below.
"""

from __future__ import annotations

import os

#: Regions that serve Claude for this account. On campus without a VPN, Scripps DNS sinkholes
#: every bedrock-runtime endpoint except us-west-2, so that is the default.
DEFAULT_REGION = "us-west-2"
WORKING_REGIONS = ("us-west-2", "us-east-1", "us-east-2")

#: Verified answering on 2026-12-12 from the SAM-scripps SSO role.
OPUS = "us.anthropic.claude-opus-4-6-v1"
SONNET = "us.anthropic.claude-sonnet-4-6"
HAIKU = "us.anthropic.claude-haiku-4-5-20251001-v1:0"

#: Denied for this account (quota 0), listed so nobody retries them by hand.
DENIED = (
    "us.anthropic.claude-opus-5-5",
    "us.anthropic.claude-sonnet-5-5",
    "us.anthropic.claude-opus-5",
    "us.anthropic.claude-fable-5-2",
    "us.anthropic.claude-opus-4-7",
    "us.anthropic.claude-opus-4-8",
)

#: Cross-region tokens per minute, queried 2026-12-11. The ceiling that actually bites.
TPM = {OPUS: 3_000_000, SONNET: 6_000_000, HAIKU: 5_000_000}


def bedrock_env(region: str = DEFAULT_REGION, profile: str = "SAM-scripps") -> dict[str, str]:
    """Environment for the `claude` CLI that the Agent SDK drives.

    Model selection on Bedrock goes through these variables rather than the `model` option,
    because Claude Code resolves tier aliases (opus / sonnet / haiku) against them.
    """
    env = {
        "CLAUDE_CODE_USE_BEDROCK": "1",
        "AWS_REGION": region,
        "AWS_PROFILE": os.environ.get("AWS_PROFILE", profile),
        "ANTHROPIC_DEFAULT_OPUS_MODEL": OPUS,
        "ANTHROPIC_DEFAULT_SONNET_MODEL": SONNET,
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": HAIKU,
        # Background and summarization calls go to the cheap tier; leaving this unset lets the
        # CLI reach for a 5.x haiku that this account cannot call.
        "ANTHROPIC_SMALL_FAST_MODEL": HAIKU,
    }
    return env


def _selftest() -> int:
    """Call every candidate model once and print what answers. Costs a few tokens."""
    import boto3  # imported lazily: only the selftest needs it

    client = boto3.Session(profile_name=os.environ.get("AWS_PROFILE", "SAM-scripps")).client(
        "bedrock-runtime", region_name=DEFAULT_REGION
    )
    failures = 0
    for model in (OPUS, SONNET, HAIKU, *DENIED):
        try:
            client.converse(
                modelId=model,
                messages=[{"role": "user", "content": [{"text": "Reply with: ok"}]}],
                inferenceConfig={"maxTokens": 16},
            )
            print(f"OK      {model}")
        except Exception as exc:  # noqa: BLE001
            print(f"DENIED  {model}  ::  {type(exc).__name__}")
            if model in (OPUS, SONNET, HAIKU):
                failures += 1
    return failures


if __name__ == "__main__":
    raise SystemExit(_selftest())
