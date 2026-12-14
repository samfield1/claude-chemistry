"""Command line entry point.

    claude-chem "is this SMILES the (2R,4S) trans isomer? ..."
    claude-chem            # interactive, multi-turn, one session
    claude-chem serve      # the app in your browser (see `claude-chem serve --help`)

Credentials come from `ant auth login` or ANTHROPIC_API_KEY. The Claude Agent SDK also needs the
`claude` CLI on PATH.
"""

from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeSDKClient,
    ResultMessage,
    TextBlock,
    query,
)

from claude_chemistry.options import build_options


def _render(message: object) -> None:
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(block.text, end="", flush=True)
    elif isinstance(message, ResultMessage):
        cost = getattr(message, "total_cost_usd", None)
        if cost:
            print(f"\n\n[{message.num_turns} turns, ${cost:.4f}]", file=sys.stderr)


async def run_once(prompt: str, **kw) -> None:
    async for message in query(prompt=prompt, options=build_options(**kw)):
        _render(message)
    print()


async def run_interactive(**kw) -> None:
    async with ClaudeSDKClient(options=build_options(**kw)) as client:
        print("claude-chemistry. Ctrl-D to exit.\n")
        while True:
            try:
                line = input("chem> ").strip()
            except EOFError:
                print()
                return
            if not line:
                continue
            await client.query(line)
            async for message in client.receive_response():
                _render(message)
            print("\n")


def main() -> None:
    # `claude-chem serve ...` is the app. Everything else is the terminal chat below.
    if sys.argv[1:2] == ["serve"]:
        from claude_chemistry.app.main import main as serve_main

        raise SystemExit(serve_main(sys.argv[2:]))

    parser = argparse.ArgumentParser(prog="claude-chem", description=__doc__)
    parser.add_argument("prompt", nargs="*", help="one-shot prompt; omit for interactive")
    parser.add_argument("--model", default=None, help="override the model id")
    parser.add_argument(
        "--bedrock",
        action="store_true",
        help="run on the hackathon AWS account (Opus 5.5; needs AWS_PROFILE=SAM-scripps)",
    )
    parser.add_argument("--region", default="us-west-2", help="AWS region for --bedrock")
    parser.add_argument("--cwd", type=Path, default=None)
    parser.add_argument(
        "--chemistry-only",
        action="store_true",
        help="replace the Claude Code system prompt instead of appending to it",
    )
    args = parser.parse_args()

    kw = {
        "model": args.model,
        "cwd": args.cwd,
        "backend": "bedrock" if args.bedrock else "api",
        "region": args.region,
        "append_to_claude_code": not args.chemistry_only,
    }

    if args.prompt:
        asyncio.run(run_once(" ".join(args.prompt), **kw))
    else:
        asyncio.run(run_interactive(**kw))


if __name__ == "__main__":
    main()
