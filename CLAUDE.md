# claude-chemistry

An LLM harness for synthetic organic chemistry, built on the **Claude Agent SDK**
(`claude-agent-sdk`), which is Claude Code packaged as a library. Not the `anthropic` package,
and not the Messages API Tool Runner. If you need SDK reference, the docs are at
`code.claude.com/docs/en/agent-sdk`; the `claude-api` skill explicitly does not cover this SDK.

## What is where

- `src/claude_chemistry/prompts/system.md` — the operating instructions. **This file is the
  product.** Changes here are the substance of the project; everything else is wiring.
- `src/claude_chemistry/tools/molecules.py` — RDKit structure tools served in process over MCP.
  Deterministic, offline, no network. The agent calls these instead of recalling values.
- `src/claude_chemistry/agents.py` — subagents: `stereo-auditor`, `route-critic`, `lit-scout`.
- `src/claude_chemistry/options.py` — builds `ClaudeAgentOptions`.
- `src/claude_chemistry/__main__.py` — the `claude-chem` CLI, one-shot and interactive.
- `tests/test_tools.py` — the fixtures are the (2R,4S) and (2S,4S) proline epimers.

## Environment

uv project, Python 3.13. `uv sync`, then `uv run pytest`, `uv run ruff check .`,
`uv run claude-chem "..."`. The SDK drives the `claude` CLI, which must be on PATH.

## Conventions that matter here

- **A tool answers, the model does not recall.** Any new capability that produces a number, a
  descriptor, or an identifier belongs in `tools/`, not in the prompt as a fact.
- **Tool output is for a model to read.** Plain aligned text, no JSON envelopes, no decoration.
  Errors come back as `{"is_error": True}` so the model sees the failure rather than a traceback.
- **Nothing leaves the machine.** These tools are offline by design. Unpublished structures from
  `~/thvr`, Signals, or an in-progress route must not be sent to outside services. If a tool
  ever needs the network, that goes in its docstring and in this file.
- `@tool` returns an `SdkMcpTool`, so in tests call `tool.handler(args)`, not the name directly.
- Register a new tool in three places: the decorated function, `CHEMISTRY_TOOLS`, and
  `TOOL_NAMES` (which feeds `allowed_tools` as `mcp__chem__<name>`).

## Known gaps

- No reaction tools yet. Transformations, retrosynthesis, and stoichiometry are unimplemented.
- No spectra. NMR prediction and comparison are the obvious next surface.
- `ring_relationship` takes raw atom indices, which is awkward for the model to supply. A
  SMARTS-based variant would be better.
- Nothing is wired to SciQuest, Signals, or garibaldi yet; `extra_mcp_servers` is the hook.

## Related

Grew out of Idea 4 in `~/hackathon-winter-2026/ideas/IDEAS-BAG.md`. The prior-art note there
(`PRIOR-ART-REPORT.md`) is blunt that the orchestrator framing is crowded, ChemCrow being the
obvious precedent. The defensible part is the chemistry-specific verification discipline, not
the fact that it is an agent.
