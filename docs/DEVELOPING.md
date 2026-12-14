# claude-chemistry: developer notes

> Early (11–12 Dec) developer README, kept for reference. Some details are out of date. For the
> project and its results start at the top-level `README.md`. To run the app: `uv run claude-chem serve`.

An LLM harness tuned for synthetic organic chemistry, built on the
[Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk).

The Agent SDK is Claude Code packaged as a library: the agent loop, context management, the
file and shell tools, subagents and hooks, all on your own machine. What this repo adds is the
part that makes it a chemist rather than a software engineer.

Three things:

1. **An operating prompt for organic chemistry** (`prompts/system.md`). Structures are checked
   with a tool instead of recalled. Stereochemistry gets its own pass. Claims about routes come
   with the step most likely to fail. This file is the product; the rest is scaffolding.
2. **Deterministic structure tools** (`tools/molecules.py`), served in process over MCP so the
   model never has to remember a formula, an exact mass, an InChIKey, or a CIP descriptor.
   Nothing here leaves the machine.
3. **Subagents** (`agents.py`) for the jobs that read a lot and conclude a little: a
   stereochemistry auditor, a route critic, a literature scout.

## Install

```bash
cd ~/claude-chemistry
uv sync
```

Needs the `claude` CLI on PATH, which the SDK drives. Credentials come from `ant auth login`
or `ANTHROPIC_API_KEY`.

## Use

```bash
uv run claude-chem "Is CC(C)(C)OC(=O)N[C@H]1C[C@H](C(=O)O)N(...)C1 the trans (2R,4S) isomer?"
uv run claude-chem                       # interactive session
uv run claude-chem --chemistry-only ...  # drop the Claude Code preset entirely
```

As a library:

```python
import asyncio
from claude_agent_sdk import query
from claude_chemistry import build_options

async def main():
    async for msg in query(prompt="...", options=build_options()):
        print(msg)

asyncio.run(main())
```

## Tools

| tool | what it answers |
|---|---|
| `identity` | canonical SMILES, formula, MW, exact mass, InChIKey, ring and HBD/HBA counts |
| `stereocenters` | every stereocenter with its CIP label, flagging unassigned ones |
| `ring_relationship` | cis or trans for two ring substituents, measured from a 3D embedding |
| `compare` | identical, stereoisomers, or different constitution, by InChIKey layer |
| `enumerate_stereoisomers` | all isomers with labels and keys, to pin down a described configuration |
| `substructure` | SMARTS matching with atom indices |

`ring_relationship` exists because CIP descriptors do not answer it. Whether two ring
substituents are cis or trans depends on geometry, and the letters can change when a remote
substituent changes, so the tool embeds the molecule and measures which face each group sits on.

## Tests

```bash
uv run pytest
```

The fixtures are Fmoc-trans-4-(Boc-amino)-D-proline (2R,4S) and its cis (2S,4S) epimer, which
are sold under different CAS numbers at very different prices. If the harness cannot tell those
two apart, it is not useful.

## Status

Early. The prompt and the tool surface are the parts worth arguing about; expect both to change.
