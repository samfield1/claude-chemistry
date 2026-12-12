# Prep context — start here

Everything a fresh session needs to pick up `claude-chemistry` during the hackathon. Facts here
are dated; re-verify anything older than a day.

## The event

Scripps AI x Science Hackathon, **Dec 11 to 14, 2026**, Kresge Library (10660 N Torrey Pines Rd
#401). Started 9am Thursday Dec 11, ends 5pm Monday Dec 14. Organizers Alexander Sun and
Gabriel Ong; club Slack is `research-aihq`. 85 registered.

Team: **Samuel Mansfield** (Seiple lab), **Lucas Abounader**, **Yiming Zhang** (Shenvi). Same
team as Spinhance (labounad.github.io/spinhance).

Goals Samuel set, in his words on the printed one-pager:

1. Do science. Answer a question or create something enabling, not just cool software.
2. Take full advantage of AWS Claude API, GPU, and compute.
3. Do chemistry. Physics, bio, and medicine are allowed, chemistry is the centerpiece.
4. Work in a data rich regime, curate the data, or generate our own data.

## AWS, verified 2026-12-12

Account `127696279288`, profile **`SAM-scripps`**, region **us-west-2**. Working:

```bash
export AWS_PROFILE=SAM-scripps
aws sso login --profile SAM-scripps     # token lasts 8 to 12 h
aws sts get-caller-identity             # role AWSReservedSSO_Hackathon-Participant_...
```

**Bedrock serves only Claude 4.x to this account.** Re-tested this morning with a real
`converse` call, not by reading the profile list:

| model | id | status |
|---|---|---|
| Opus 4.6 | `us.anthropic.claude-opus-4-6-v1` | **answers**, 3M TPM |
| Sonnet 4.6 | `us.anthropic.claude-sonnet-4-6` | **answers**, 6M TPM |
| Haiku 4.5 | `us.anthropic.claude-haiku-4-5-20251001-v1:0` | **answers**, 5M TPM |
| Opus 5.5, Sonnet 5.5, Opus 5, Fable 5.2, Opus 4.7, Opus 4.8 | various | denied, quota 0 |

`list-inference-profiles` reports all of them ACTIVE, which is misleading: the quota is what
gates access, so the profile list is not evidence. Only the organizers can raise it.

Reachable regions: us-west-2, us-east-1, us-east-2. **On campus without a VPN only us-west-2
resolves**, because Scripps DNS sinkholes the other bedrock-runtime endpoints to
blocked.scripps.edu.

Also available: `us.amazon.ergo-1.0`, 10M TPM, an open-weights agentic reasoning model. It emits
a `reasoningContent` block before any text, so give it a large maxTokens or you get reasoning and
no answer.

**Compute.** vCPU quotas: Standard 256, G/VT 192, P 96. Spot is 32/0/0, so plan on-demand. Best
hardware that passes a dry-run launch: **g7e** (RTX PRO 6000 Blackwell, 96 GB, up to 8 GPU),
**m8azn** and **x8aedz** for single-thread CPU at 5.0 GHz. The plain AL2023 AMI
`ami-07d0e20047e0bdffe` has no NVIDIA driver; use a DLAMI for GPU work.

**Spending posture, Samuel's call: spare no expense.** The point of the event is compute the lab
does not normally have. Prefer AWS when it beats Garibaldi queue time. Quotas are the real
ceiling, not the $500/mo account budget. Still terminate idle instances.

## What this means for the harness

The default backend is the Anthropic API on Opus 5.5. The AWS goal pulls the other way, and
Bedrock is two model generations behind for this account. Both work:

```bash
uv run claude-chem "..."                        # Anthropic API, Opus 5.5
AWS_PROFILE=SAM-scripps uv run claude-chem --bedrock "..."   # Bedrock, Opus 4.6
```

That gap is an asset, not just a limitation. A harness whose value is verification discipline
should make a weaker model behave better, and the two backends give a controlled A/B to show it.

## The obvious first eval

Anthropic's own NMR white paper, "Making Claude a chemist" (5 Jun 2026,
anthropic.com/research/making-claude-a-chemist), benchmarks **Opus 4.7, Opus 4.6 and Sonnet
4.6** against ChemDraw 25.0.2 and MestReNova 17.0.0. Two of those three arms are models we can
call. The protocol is fully specified and reproducible:

- 20 compounds from 4 post-cutoff ChemRxiv preprints (DOIs in the PDF:
  10.26434/chemrxiv.15002316/v1, .15002423/v1, chemrxiv-2025-59lfh, .15002274/v1)
- SMILES in, 1H and 13C shifts plus multiplicity and J out, in the original solvent, 3 replicates
- Hungarian atom matching, fixed denominators of 401 1H and 225 13C
- Headline metric: fraction within ±0.20 ppm (1H) and ±1.0 ppm (13C)
- Published result: Opus 4.7 1H MAE 0.079 ppm, 13C 1.37; order Opus 4.7 > Opus 4.6 > Sonnet 4.6

They state no temperature, no thinking config, and no system prompt: single turn, text in and
out. **That is the opening.** The same models with a chemistry operating prompt and tools that
check structures is a direct, honest comparison against a published number, and nobody has run
it. Explicitly out of scope in their paper, so also open: 2D NMR, stereochemistry, and solvents
beyond DMSO-d6, CDCl3 and D2O.

Full landscape notes: `docs/ideas/ANTHROPIC-CHEMISTRY-LANDSCAPE.md`.

## The idea set

`docs/ideas/` is a symlink to `~/hackathon-winter-2026/ideas/`, the live copies.

- `IDEAS-BAG.md` — six candidate projects at sketch level, with a decision table.
- `PRIOR-ART-REPORT.md` — overnight novelty check on all six. **Read before committing to one.**
- `ANTHROPIC-CHEMISTRY-LANDSCAPE.md` — what Anthropic has published on chemistry, and which of
  it is reproducible on our Bedrock access.
- `one-pager.pdf` — the printed two-sided handout for the team.

Ranked recommendation from the prior-art pass: **2 > 6 > 1-rescoped > 3-rescoped > 5 > 4**.

- **Idea 2** (racemization suppression in N-to-C peptide synthesis, the lutidine effect) is the
  strongest. A search for ML epimerization prediction returned one hit, a review. Two competing
  published mechanistic hypotheses now exist: Merck's noncovalent association and Ajiro's
  solubilization via proton-transfer equilibria (doi:10.26434/chemrxiv.15013082). They differ in
  what they predict for ortho substitution, which is testable.
- **Idea 4 is this repo**, and it ranked last on novelty. ChemCrow has 2591 citations. The
  defensible part is the verification discipline and a measured comparison, not the fact that it
  is an agent. Treat `claude-chemistry` as infrastructure for whichever science idea wins, and as
  a demo in its own right only if the eval numbers justify it.

## Data handling, not negotiable

- Unpublished structures, shifts, and routes from `~/thvr` are pre-publication. Do not paste them
  into third-party prediction servers, online sketchers, or any outside service.
- Signals ELN content is unpublished lab data. Signals API and local tools only.
- The Signals API key must never be printed, logged, echoed, or committed.
- Samuel's email is private. Do not send it to external services.
- `~/thvr` is not a git repository, so there is no undo. Prefer writing a new file to overwriting.
- The structure tools in this repo are offline by design. Keep them that way.

## Lab tooling already available

User-level skills in `~/.claude/skills/`, loaded because `setting_sources` includes `"user"`:

- `sciquest` — Scripps procurement, read-only. Price and availability by CAS. Never carts.
- `signals` — Revvity Signals ELN: notebooks, experiments, ChemDraw schemes as CDXML.
- `garibaldi` — Scripps Slurm cluster over ssh. `--account=grads` required.
- `windows-apps` — ChemDraw 25.5, MestReNova, PyMOL and friends under `/mnt/c`. Carries the
  Seiple Lab ChemDraw style (BondLength 14.4, LineWidth 0.6) and the house rule that a methyl is
  always labeled "Me".
- 21 ported Claude for Life Sciences skills: boltz, chai1, alphafold2, diffdock, proteinmpnn and
  the rest.

MCP servers: chemistry (PubChem, ChEBI, Rhea, BindingDB), literature (OpenAlex, arXiv), PubMed,
ChEMBL, OLS4, Playwright headless and headed.

ChemDraw pipeline in `~/claude-lab/scripts/`: `pdf2cdxml.py`, `scheme_kit.py`, `cdxml_library.py`,
and `cdxml_render.sh`, which renders CDXML through real ChemDraw over COM so output can be seen
rather than assumed. Relevant because ChemWand (github.com/ClickChemAI/chemwand, MIT, from the
Sharpless lab) generates CDXML from a description but never renders it, and its own round-trip
check admits it cannot catch a label on the wrong arrow.

## State as of 2026-12-12

Built and tested: the operating prompt, six RDKit structure tools over in-process MCP, three
subagents, a CLI with both backends, 8 passing tests, clean lint.

Not done:
- No live agent turn has been run. The harness assembles correctly but has never talked to a model.
- No reaction, retrosynthesis, or stoichiometry tools.
- No spectra tools, which is where the NMR eval above would need them.
- Nothing wired to SciQuest, Signals, or Garibaldi; `extra_mcp_servers` is the hook.
- Idea 7 (bacteria, Samuel asked for one) was never written.
