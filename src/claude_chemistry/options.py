"""Assemble the ClaudeAgentOptions for a chemistry session."""

from __future__ import annotations

from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions

from claude_chemistry import bedrock
from claude_chemistry.agents import AGENTS
from claude_chemistry.tools.molecules import TOOL_NAMES, chemistry_server

PROMPT_PATH = Path(__file__).parent / "prompts" / "system.md"

DEFAULT_MODEL = "claude-opus-5-5"

#: Built-in Claude Code tools worth keeping. The harness is for chemistry, so the editing tools
#: are present but the agent is not pointed at a codebase by default.
BUILTIN_TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Bash", "WebSearch", "WebFetch", "Task"]


def load_system_prompt() -> str:
    """The organic chemistry operating instructions. This file is the product."""
    return PROMPT_PATH.read_text(encoding="utf-8")


def build_options(
    *,
    cwd: str | Path | None = None,
    model: str | None = None,
    backend: str = "api",
    region: str = bedrock.DEFAULT_REGION,
    append_to_claude_code: bool = True,
    permission_mode: str = "default",
    extra_mcp_servers: dict | None = None,
) -> ClaudeAgentOptions:
    """Build the options object.

    Args:
        cwd: working directory for the session, usually the project being worked on.
        model: model id. Defaults to Opus on whichever backend is selected, because
            stereochemical reasoning is where this harness earns its keep and that is not the
            place to economize. On Bedrock that means Opus 4.6, which is the newest Opus the
            hackathon account is allowed to call.
        backend: "api" for the Anthropic API, "bedrock" for the hackathon AWS account. Bedrock
            is the one that satisfies the event's use-AWS goal, and it is two model generations
            behind. See `bedrock.py`.
        region: AWS region, only used when backend is "bedrock".
        append_to_claude_code: when True the chemistry instructions are appended to Claude Code's
            own system prompt, so the file and shell tools keep working as documented. Set False
            to replace it outright and get a chemistry-only agent.
        permission_mode: one of "default", "acceptEdits", "plan", "dontAsk", "bypassPermissions",
            "auto".
        extra_mcp_servers: additional MCP servers to merge in, for example the lab's own
            instrument or ELN servers.
    """
    if backend not in ("api", "bedrock"):
        raise ValueError(f"backend must be 'api' or 'bedrock', got {backend!r}")

    env: dict[str, str] = {}
    if backend == "bedrock":
        env = bedrock.bedrock_env(region=region)
        model = model or bedrock.OPUS
    else:
        model = model or DEFAULT_MODEL

    instructions = load_system_prompt()
    system_prompt: object
    if append_to_claude_code:
        system_prompt = {"type": "preset", "preset": "claude_code", "append": instructions}
    else:
        system_prompt = instructions

    servers: dict = {"chem": chemistry_server()}
    if extra_mcp_servers:
        servers.update(extra_mcp_servers)

    return ClaudeAgentOptions(
        model=model,
        system_prompt=system_prompt,
        mcp_servers=servers,
        allowed_tools=[*TOOL_NAMES, *BUILTIN_TOOLS],
        agents=AGENTS,
        permission_mode=permission_mode,
        cwd=str(cwd) if cwd else None,
        env=env,
        # The user's own skills and settings are deliberately loaded: the sciquest, signals,
        # windows-apps and garibaldi skills are part of this lab's tool surface.
        setting_sources=["user", "project"],
    )
