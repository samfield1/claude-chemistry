# claude-chemistry

An LLM harness for synthetic organic chemistry, built on the **Claude Agent SDK**
(`claude-agent-sdk`), which is Claude Code packaged as a library. Not the `anthropic` package,
and not the Messages API Tool Runner. SDK reference is `code.claude.com/docs/en/agent-sdk`; the
`claude-api` skill explicitly does not cover this SDK, so do not take its shapes from there.

**Read `docs/PREP.md` first.** It carries the hackathon context: the event and team, verified AWS
and Bedrock state, the idea set and which one to pick, the first eval worth running, and the data
handling rules. This file is just how the code works.

## Who you are working with

Samuel Mansfield, Scripps chemistry grad student in the Seiple lab, advanced programmer, daily
Linux. Be direct and technical. Lead with the answer. Separate fact from inference. Cite sources
with working links when it matters. He has twice called out burning tokens on unnecessary agent
swarms, so do the work serially unless parallel genuinely pays.

## What is where

- `src/claude_chemistry/prompts/system.md` — the operating instructions. **This file is the
  product.** Changes here are the substance of the project; everything else is wiring.
- `src/claude_chemistry/tools/molecules.py` — RDKit structure tools served in process over MCP.
  Deterministic, offline, no network.
- `src/claude_chemistry/agents.py` — subagents: `stereo-auditor`, `route-critic`, `lit-scout`.
- `src/claude_chemistry/bedrock.py` — AWS backend, with the model IDs that actually answer and
  the ones that are denied. Run `python -m claude_chemistry.bedrock` to re-verify.
- `src/claude_chemistry/options.py` — builds `ClaudeAgentOptions` for either backend.
- `src/claude_chemistry/__main__.py` — the `claude-chem` CLI, one-shot and interactive.
- `tests/test_tools.py` — fixtures are the (2R,4S) and (2S,4S) proline epimers.
- `docs/PREP.md` — hackathon prep context. `docs/ideas/` symlinks the live idea docs in
  `~/hackathon-winter-2026/ideas/`.

## Environment

uv project, Python 3.13. `uv sync`, `uv run pytest`, `uv run ruff check .`,
`uv run claude-chem "..."`. The SDK drives the `claude` CLI, which must be on PATH.

Two backends. The Anthropic API gives Opus 5.5. Bedrock gives Opus 4.6, because the hackathon
account's quota for every 4.7+ and 5.x model is zero:

```bash
uv run claude-chem "..."                                     # API, Opus 5.5
AWS_PROFILE=SAM-scripps uv run claude-chem --bedrock "..."   # Bedrock, Opus 4.6
```

Use `--bedrock` for anything that has to satisfy the event's use-AWS goal, and for any
measurement that compares the two.

## Conventions that matter here

- **A tool answers, the model does not recall.** Any new capability that produces a number, a
  descriptor, or an identifier belongs in `tools/`, not in the prompt as a fact.
- **Tool output is for a model to read.** Plain aligned text, no JSON envelopes, no decoration.
  Errors return `{"is_error": True}` so the model sees the failure, not a traceback.
- **Nothing leaves the machine.** The structure tools are offline by design. If one ever needs
  the network, say so in its docstring and here. See the data handling section of `docs/PREP.md`
  for what must never be sent out at all.
- `@tool` returns an `SdkMcpTool`, so in tests call `tool.handler(args)`, not the name directly.
- `AgentDefinition` takes `tools`, and its other fields are camelCase (`disallowedTools`,
  `permissionMode`, `maxTurns`). Both verified by introspecting the installed SDK.
- Register a new tool in three places: the decorated function, `CHEMISTRY_TOOLS`, and
  `TOOL_NAMES` (which feeds `allowed_tools` as `mcp__chem__<name>`).
- Verify model availability by making a call, not by reading a profile list. Bedrock reports
  every profile ACTIVE regardless of quota.

## Chemistry house rules

- Never state a structure, descriptor, formula, mass, or CAS from memory. Use a tool.
- CIP letters do not answer cis/trans on a ring. Measure geometry (`ring_relationship`).
- Vendor names disagree across suppliers for the same CAS. Prefer CAS, InChIKey, or a published
  SMILES, and say when a name and a registry number conflict.
- When synthesis comes up, check commercial availability on SciQuest without being asked. Load
  the `sciquest` skill. Read-only, never carts.
- ChemDraw output follows the Seiple Lab style, and a methyl is always labeled "Me". See the
  `windows-apps` skill.

## Known gaps

- No live agent turn has been run yet. The harness assembles; it has never talked to a model.
- No reaction, retrosynthesis, or stoichiometry tools.
- No spectra tools, which the NMR eval in `docs/PREP.md` would need.
- `ring_relationship` takes raw atom indices, which is awkward for a model to supply. A
  SMARTS-based variant would be better.
- Nothing wired to SciQuest, Signals, or Garibaldi; `extra_mcp_servers` is the hook.

## Related

Grew out of Idea 4 in `docs/ideas/IDEAS-BAG.md`. `docs/ideas/PRIOR-ART-REPORT.md` is blunt that
the orchestrator framing is crowded, ChemCrow being the obvious precedent, and ranks this idea
last of six. The defensible part is the verification discipline and a measured comparison
against a published benchmark, not the fact that it is an agent.
