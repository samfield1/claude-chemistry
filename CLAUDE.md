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

- `src/claude_chemistry/prompts/system.md` and `nmr.md` — the operating instructions. **These
  are the product.** `engine.default_system_prompt()` joins them, then appends the skills index
  and the network rule from `integrations.py`.
- `src/claude_chemistry/engine.py` — our own agent loop on the Messages API (Bedrock or
  first-party), plus `ClaudeCodeSession`, the same interface over `claude -p` (Opus 5.5 on the
  user's plan; used for evals while Bedrock denies 5.x). Not a wrapper over Claude Code.
- `src/claude_chemistry/integrations.py` + `integrations.json` — MCP client hub (servers named in
  the json, command/env read from `~/.claude.json` at runtime so keys never enter the repo) and
  the skills loader (`load_skill`, `skill_file`). Bundled skills in `src/claude_chemistry/skills/`.
- `src/claude_chemistry/tools/` — native tools, registered in `molecules.py` (`CHEMISTRY_TOOLS`,
  `TOOL_NAMES`): RDKit structure tools; `nmrdb.py` (nmrshiftdb2 environment lookup,
  `nmr_environments`); `ms.py` (hrms_check, ms_assign, formula_search); `si.py` (si_check,
  reaction_table); `route.py` (route_check); `nmrproc.py` (nmr_process: FID to peak report);
  `mnova.py` (mnova_predict, via the installed MestReNova); `ontology.py` (RXNO/CHMO via OLS4,
  the one network tool); `sketch.py` (show_structure); `sidecars.py` (nmr_predict_ml = Simply2D,
  iupac_name = Orthonym, name_to_structure = OPSIN, atom_map = RXNMapper, retrosynthesis =
  Syntheseus/RetroChimera with AiZynthFinder as the second opinion, structure_from_image =
  DECIMER); `sciquest.py` (sciquest_check: route leaves to search terms, offline unless
  `resolve_cas`); `hpc_tools.py` (dp5_submit, hpc_jobs).
- `src/claude_chemistry/sidecar/` — third-party models that would fight over torch/TF/Java/RDKit
  pins, each in its own micromamba env under `~/.local/share/claude-chemistry/envs/<tool>` with a
  JSON-in/JSON-out runner (`runners/run_<tool>.py`). `python -m claude_chemistry.sidecar setup
  <tool>` builds one (env spec in `envs/<tool>.yml`, weights fetched by the runner's `--setup`).
  Set `CHEM_REMOTE_SIDECAR="host=…;jobid=…;base=…"` and a sidecar runs as a step inside one of
  Samuel's own Slurm allocations instead of in the 15 GB WSL VM; local runs are booked against
  `memguard` first.
- `src/claude_chemistry/memguard.py` — machine-wide memory admission control: an flock'd JSON
  ledger under `$XDG_RUNTIME_DIR`, shared by every session and eval run, that the python sandbox
  and the sidecars book against before they launch. Replaces a per-call MemAvailable poll that
  was racy enough to take the VM down twice on 2026-12-12. `CHEM_MEM_GUARD=0` disables it.
- `src/claude_chemistry/hpc.py` — Slurm over ssh, Claude-Science style: submit (tar over ssh,
  sbatch), poll, fetch, local job registry. Config `~/.config/claude-chemistry/hpc.json` (cluster,
  account, partition, workdir, per-app python/modules). DP5 runs the Goodman lab's PyDP4
  unchanged in one job on garibaldi (MacroModel + Gaussian 16), env at
  `~/claude-jobs/envs/dp5` + `DP5-src` there. Inputs go to the user's own cluster only.
- `src/claude_chemistry/spectra/` — spectrum loading and peak/multiplet analysis; `spectrum.py`
  and `solvents.py` vendored from `~/sidekick/src/sidekick/grading`.
- `src/claude_chemistry/mnova/` — QtScript run inside Mnova (pattern from sidekick's driver).
- `src/claude_chemistry/app/` — Starlette + websocket server, Claude-Science-style UI, Ketcher
  standalone. `uv run claude-chem serve` in WSL (preflights AWS SSO and the sidecar job, opens the browser;
  `--fake`, `--backend claude-code`, `--sidecar-job`) — **this is how the product is
  demoed and run.** There is no Windows executable and no plan for one (see below).
- `evals/nmr/`, `evals/synthesis/` — the paper replications. `docs/EVAL-LOG.md` is the record.
- `tests/` — pytest; fixtures are real SI lines from the eval data and the proline epimers.
- `docs/PREP.md` — hackathon prep context.

## Environment

uv project, Python 3.13. `uv sync`, `uv run pytest`, `uv run ruff check .`,
`uv run claude-chem "..."`. The SDK drives the `claude` CLI, which must be on PATH.

Two backends, and since 12 Dec 2026 both give Opus 5.5. The hackathon account's 5.x quota was
zero all morning and opened during the day, so `bedrock.OPUS` is now
`us.anthropic.claude-opus-5-5`; `OPUS_46` is kept as the paper-comparison model. Verify by
making a call, not by reading a profile list:

```bash
uv run claude-chem "..."                                     # API, Opus 5.5
AWS_PROFILE=SAM-scripps uv run claude-chem --bedrock "..."   # Bedrock, Opus 5.5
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

- Simply2D is a 2D model: stereo-blind, diastereomers get identical shifts. DP5 is the stereo
  tool. The sidecar envs add ~1-3 GB each under `~/.local/share/claude-chemistry`.
- RetroChimera's default checkpoint is trained on Pistachio (NextMove, commercial). Microsoft
  released it openly on figshare, but **the figshare license field is empty** — fine for research
  here, and the question only becomes live if this is ever redistributed. The USPTO-50K
  checkpoint (285 MB) has no such question.
- Retrosynthesis searches against the public ZINC in-stock set, so results compare to published
  benchmarks. What Scripps can actually order is a separate check: `sciquest_check` prepares the
  leaves and their CAS numbers, but the SciQuest search itself is behind Entra SSO and stays with
  the `sciquest` skill's browser. One call still does not get you a price.
- `memguard` is admission control, not enforcement: it books what a caller *declares*. Anything
  that runs outside it (another session, a Windows process) is only caught by the MemAvailable
  arm of the check. Heavy work belongs on the cluster, not in the VM.

- **No Windows executable, by decision (2026-12-12).** One was built and worked as far as
  starting Python and RDKit, but it fought the environment the whole way: uv cannot lock files
  on `\\wsl.localhost`, `--windowed` leaves the process with no stdout so uvicorn's log
  formatter dies on `None.isatty()`, the sidecar envs could not be bundled anyway, and the API
  access this is built against ends with the hackathon. WSL is the target environment; run the
  app there. `packaging/` and the PyInstaller plumbing are deleted — don't reintroduce them.
- Mnova: prediction only, and in practice not even that. Processing, multiplet analysis and
  assignment through Mnova are not wired, and `nmr_process` (nmrglue) is not a stopgap but the
  whole raw-data path: across 225 processing runs the model made 354 `nmr_process` calls and
  **zero** `mnova_predict` calls. The "advised processing -> auto phase -> Whittaker baseline"
  Mnova spec is therefore not what the August benchmark measures; say so when reporting it.
- `nmr_process` multiplet reads are first-order; validated by eye on real Bruker data, not
  against a reference set.
- claude.ai connectors (CAS, ChEMBL, PubMed) reach only the claude-code backend.
- Bedrock: Opus 5.5 since 12 Dec 2026, with an unlisted daily token cap of a few million tokens
  per region. It **refuses total-synthesis route planning** -- 14 attempts, 14 refusals
  (`stop_reason: refusal`), while NMR prediction on the same backend runs fine. The synthesis
  eval therefore runs on the `claude-code` backend; refusals there are per-target, not total.

## Related

Grew out of Idea 4 in `docs/ideas/IDEAS-BAG.md`. `docs/ideas/PRIOR-ART-REPORT.md` is blunt that
the orchestrator framing is crowded, ChemCrow being the obvious precedent, and ranks this idea
last of six. The defensible part is the verification discipline and a measured comparison
against a published benchmark, not the fact that it is an agent.
