<p align="center">
  <img src="docs/favicon.svg" width="96" alt="claude-chemistry logo">
</p>

<h1 align="center">claude-chemistry</h1>

<p align="center"><b>Does a chemistry agent actually help? We measured it.</b></p>

<p align="center">
  <a href="https://samfield1.github.io/claude-chemistry/"><img src="https://img.shields.io/badge/results-live%20page-263A77?style=flat-square" alt="Results page"></a>
  <a href="https://samfield1.github.io/claude-chemistry/talk/"><img src="https://img.shields.io/badge/talk-slides-263A77?style=flat-square" alt="Talk"></a>
  <a href="docs/SUBMISSION.md"><img src="https://img.shields.io/badge/write--up-SUBMISSION.md-263A77?style=flat-square" alt="Write-up"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0--or--later-blue?style=flat-square" alt="License: AGPL-3.0-or-later"></a>
  <br>
  <img src="https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <a href="https://github.com/astral-sh/uv"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json&style=flat-square" alt="uv"></a>
  <a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json&style=flat-square" alt="Ruff"></a>
  <img src="https://img.shields.io/badge/RDKit-offline%20tools-2E7D32?style=flat-square" alt="RDKit">
  <br>
  <img src="https://img.shields.io/badge/Claude-Opus%205.5-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Opus 5.5">
  <img src="https://img.shields.io/badge/Amazon%20Bedrock-322M%20tokens-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white" alt="Amazon Bedrock">
  <img src="https://img.shields.io/badge/Scripps-AI%20%C3%97%20Science%20Hackathon%202026-5BC1D1?style=flat-square" alt="Scripps AI x Science Hackathon 2026">
</p>

<p align="center">
  <img src="docs/assets/demo.gif" width="860" alt="The claude-chemistry app: taxol drawn in the sketcher, attached to a question, and answered with tool calls (formula, exact mass, 11 stereocenters, PubChem match)">
  <br>
  <sub>Taxol drawn in the sketcher and attached to a question. The formula, mass and stereocenters come from tools, not memory (real run, Opus 5.5, sped up 3.5×).</sub>
</p>

**Samuel Mansfield** (Seiple lab, Scripps Research), solo · Scripps AI × Science Hackathon, 11–14 Dec 2026

> [!IMPORTANT]
> **Hackathon judges and evaluators: start with [`docs/SUBMISSION.md`](docs/SUBMISSION.md).**
> It opens with a section for each of the three judging criteria (Scientific Impact & Originality,
> Interdisciplinary Reach & Communication, Technical Execution & Rigor), each claim linked to its evidence.
> Supporting documents: [`docs/PRIOR-ART.md`](docs/PRIOR-ART.md) (the pre-hackathon novelty check)
> and [`docs/RESULTS.md`](docs/RESULTS.md) (every measured result on one page).

**Results at a glance: [samfield1.github.io/claude-chemistry](https://samfield1.github.io/claude-chemistry/)**


---

## Where it started: do science first

Before any code was written, I set four goals on a printed one-pager the night before the
event ([`docs/one-pager.pdf`](docs/one-pager.pdf)). The first one:

> **"Do science. Answer a question or build something enabling, rather than making software
> that is only cool or convenient."**

That goal ruled out the project I was most tempted to build: "a Claude that is good at
chemistry", meaning a harness with RDKit, NMR tools, cluster access and procurement. That demos
well and answers nothing. So I turned it into a question that could come back negative:

> **Does a chemistry-specific agent harness (tools, an operating prompt, verification discipline)
> measurably improve an LLM on chemistry tasks with *published, physical* ground truth? If so,
> which part is responsible? If not, say so.**

The test bed is Anthropic's own 2026 chemistry results: forward NMR prediction (**June**) and
raw-FID processing (**August**). I rebuilt each benchmark from the primary literature, then
separated and measured every layer: base model, harness, individual tool, and tool *mandate*.

## The hypothesis, and the answer

**Hypothesis:** an LLM given a harness with the right chemistry tools is *better, faster and
cheaper* than the same LLM working alone, on tasks with physical ground truth.

**Answer: better on both tasks, decisively. Faster and cheaper on raw-data processing, by 8× and
9×. On NMR prediction it costs more time per compound, and that trade is worth making.**

**1. NMR prediction (June): on the paper's own model and benchmark, we beat the published
result on every metric, along with both commercial predictors the paper benchmarks against.**

| forward NMR, 13C and 1H | model | 13C MAE (ppm) | 13C within ±1 ppm | 1H MAE (ppm) | 1H within ±0.2 ppm |
|---|---|---|---|---|---|
| ChemDraw 25 (paper's figure) | — | 2.11 | 47.6% | | |
| MestReNova 17 (paper's figure) | — | 1.48 | 58.2% | | |
| **Anthropic paper, as published** | Opus 4.7 | 1.38 | 65.9% | 0.079 | 91.2% |
| **ours: harness + Simply2D** | **Opus 4.7** | **0.96** | **80.8%** | **0.067** | **96.7%** |
| ours: harness + Simply2D | Opus 5.5 | **0.56** | **83.0%** | **0.055** | **97.0%** |

- **Same model as the paper, so this is not a model upgrade.** On Opus 4.7, 13C error drops 30%
  (1.38 → 0.96 ppm), the share of carbons within 1 ppm rises from about two-thirds to
  four-fifths, and 1H improves on both metrics.
- **It holds up statistically.** Against our own rerun of the paper's protocol on the same 19
  compounds (paired t-test, 3 replicates each, every record kept): 13C within ±1 ppm 69.8% →
  80.8%, **p = 0.0022**; 13C median error **p = 0.011**. The published numbers are aggregates,
  so the p-values are against the rerun, which reproduces the paper (1.17 vs 1.38 ppm).
- **On the current model the gap widens:** 13C MAE 0.56 ppm is 2.5× lower than the paper's
  figure, and 3.8× lower than ChemDraw's.
- **Cost:** the tool calls make prediction slower, with a median of 74 s per compound vs 12 s on
  Opus 4.7, and 31 s vs 14 s on Opus 5.5. That is still seconds per molecule.
- **To be fair to the tool,** Simply2D run alone, with no model, gets 13C MAE 0.650 ppm and
  79.8% within 1 ppm. On Opus 4.7 the combination matches it on ±1 ppm and beats it on 1H,
  but not on 13C MAE. On Opus 5.5 the combination beats both the model alone and the tool
  alone on every metric. Detail: [`docs/RESULTS-JUNE.md`](docs/RESULTS-JUNE.md).

**2. Raw-FID processing (August): better, faster and cheaper, all at once.** On 150 matched
spectra (both arms Opus 5.5 on Bedrock):

| | protons found | integral error (H) | spurious peaks | minutes / spectrum | $ / spectrum |
|---|---|---|---|---|---|
| plain model (paper setting) | 89% | 0.38 | 4.8 | 19.1 | $2.56 |
| **harness** | **94%** | **0.27** | **1.3** | **2.3 (8× faster)** | **$0.29 (9× cheaper)** |

**3. The central finding: having a tool available is not the same as using it.** This is a
result about agent design, not about NMR. A trained NMR predictor (Simply2D) was wired in,
named in the prompt, and more accurate than the model. The model called it **once in 60
chances**, and scored exactly as if the tool weren't there. One sentence of instruction took
that to 60/60 and 13C error from 0.76 to 0.56 ppm. The cause was a budget rule in my own
prompt. The same pattern showed up again on synthesis planning, with different tools: zero
retrosynthesis calls until the call was required. Every chemistry-agent paper we read reports
what its agent *can* do with tools. We measured how often it *chooses* to.

**We report the negatives.** The harness *without* the predictor did nothing for NMR prediction
(p = 0.32), so the tool is what matters, provided it is actually used (finding 3).
The inverse task (spectra → structure) is at ceiling, 24/24 for both arms, so it can't tell them
apart. The synthesis segment is **partial**, with no route-quality comparison
([`evals/synthesis/GRADES.md`](evals/synthesis/GRADES.md), [`docs/EVAL-LOG.md`](docs/EVAL-LOG.md)).

---

## Run it

```bash
uv sync
uv run claude-chem serve                     # checks AWS SSO + cluster job, opens the browser
uv run claude-chem serve --fake              # UI only, no model calls
uv run pytest tests/                         # 46 tests
```

## What is not in this repo, and how to rebuild it

Left out to keep the download small: the **raw FIDs of the 384-spectrum `final400` set**
(~100 MB) and its **download cache** (~640 MB: harvested metadata, a 155 MB nmrshiftdb2 dump,
publisher SI files). Everything needed to read and check the results *is* included: every model
run, every score, the manifest of all 384 spectra with their sources, the June benchmark and its
verifier, and the 40 development spectra.

To rebuild `final400`, run `evals/processing/final400/select.py` (BMRB) and `harvest.py`
(nmrXiv). Both fetch public deposits by the ids in `manifest.json`; the selection rules are in
`select.py`'s docstring and in [`evals/processing/final400/README.md`](evals/processing/final400/README.md).
A coding agent pointed at that README can do it unattended.

## Map of the repo

| path | what |
|---|---|
| [`docs/SUBMISSION.md`](docs/SUBMISSION.md) | full writeup: question, prior art, June, August, limits, skeptic answers |
| [`docs/RESULTS-JUNE.md`](docs/RESULTS-JUNE.md) | the June table, decomposition, statistics |
| [`docs/EVAL-LOG.md`](docs/EVAL-LOG.md) | chronological lab notebook, including mistakes and discarded runs |
| [`docs/RESULTS.md`](docs/RESULTS.md) | every measured result on one page |
| [`docs/index.html`](https://samfield1.github.io/claude-chemistry/) | the results page, live on GitHub Pages |
| [`docs/talk/`](https://samfield1.github.io/claude-chemistry/talk/) | the hackathon slides (reveal.js), live on GitHub Pages |
| [`docs/PRIOR-ART.md`](docs/PRIOR-ART.md), [`docs/one-pager.pdf`](docs/one-pager.pdf) | the pre-hackathon novelty check and the one-pager with the goals |
| `src/claude_chemistry/prompts/` | the operating instructions (the product) |
| `src/claude_chemistry/tools/` | deterministic chemistry tools: structure, NMR, MS, route checks |
| `src/claude_chemistry/sidecar/` | Simply2D, RetroChimera, DECIMER, OPSIN, RXNMapper in isolated envs, local or on Slurm |
| `src/claude_chemistry/app/` | the browser app |
| `evals/nmr/`, `evals/processing/`, `evals/synthesis/` | benchmarks, runners, scorers, raw run outputs |
| `docs/archive/` | superseded mid-hackathon notes (out-of-date numbers) |

Built on the Claude Agent SDK and Amazon Bedrock (Opus 5.5) with RDKit, nmrglue, nmrshiftdb2,
Simply2D, RetroChimera/AiZynthFinder, and the Scripps garibaldi cluster.

## License

Code: [AGPL-3.0-or-later](LICENSE). If you modify this and run it as a network service, you must
offer your users the source of your version. Logos and trademarks (Scripps Research, Anthropic) and
third-party data are not covered; see [`NOTICE`](NOTICE).
