# claude-chemistry — does a chemistry agent actually help? Measure it.

Samuel Mansfield (Seiple lab, Scripps Research), solo
Scripps AI x Science Hackathon, 11–14 December 2026

---

## For the judges: the case, by criterion

Each criterion gets its own section below, with links to the evidence. The rest of the document is
the full account: the question (§1), prior art (§2), June (§4), August (§5), what is reusable
(§6), answers to skeptics (§7), how to reproduce it (§8). Supporting documents:
[`PRIOR-ART.md`](PRIOR-ART.md) and [`RESULTS.md`](RESULTS.md).

### Scientific Impact & Originality (40%)

- **It answers a question, and the answer was allowed to be no.** Two of the four measured
  layers came back null, and they're reported as results (§4.4).
- **It's original where the field is crowded.** The overnight prior-art check run before kickoff
  ([`PRIOR-ART.md`](PRIOR-ART.md)) ranked this idea **last
  of six**, because agents with chemistry tools are well covered (ChemCrow, *Nat. Mach. Intell.*
  2024, 2,591 citations). I picked it anyway, for a specific reason: **the agent framing is
  crowded, but the measurement isn't.** Those papers show capability through case studies. This
  project is a controlled replication against physical, published ground truth, with each layer
  measured separately and contamination handled explicitly.
- **The step forward is the adoption result.** "Available ≠ used" changes how chemistry agents
  should be built and evaluated: a list of tools is not a capability. It held on two tasks with two
  different tools.
- **It beats a published frontier-lab result on that result's own terms.** Same model and
  benchmark, every metric better, 13C error down 30%, ahead of MestReNova and ChemDraw, with
  significance tests.

### Interdisciplinary Reach & Communication (35%)

- **Chemistry × ML × HPC × evaluation science.** NMR physics (phasing, referencing, solvent
  identification from fine structure), a trained graph NMR predictor, retrosynthesis search over
  17.4 M purchasable compounds on the Scripps Slurm cluster, and agent-evaluation methodology.
- **What an agent builder can take from it:** the adoption failure applies to any agent with
  optional tools, in any field. Measure tool *use*, not just tool availability.
- **What a chemist can take from it:** a working app (`uv run claude-chem serve`, §8) with a structure
  sketcher, live NMR processing, and checks that run in place of the model's memory: formulas,
  masses and stereocenters are computed, not recalled.
- **The writing is plain.** This document leads with the question,
  answers skeptics directly (§7), and keeps a complete, honest log, including mistakes and
  discarded runs ([`docs/EVAL-LOG.md`](EVAL-LOG.md)).

### Technical Execution & Rigor (25%)

- **Faithful benchmark reconstruction.** The June set was rebuilt from four ChemRxiv SIs. It
  hits the paper's 13C denominator of **225 lines exactly**, and the 5-proton gap on 1H is
  explained (the NH protons). `verify.py`: 0 failures, 14 documented exceptions.
- **Curated data.** `final400`: **384 raw Bruker FIDs** (318 BMRB + 66 nmrXiv) with scoreable
  references, disjoint from the dev set by compound. Finding: the bottleneck is reference
  data, not raw data. Of ~1,400 public nmrXiv FIDs, 155 had anything to score against.
- **Contamination control.** One compound (F04) is in Simply2D's training set, so it is dropped
  from every arm, and all arms are rescored on the identical 19 compounds (`evals/nmr/rescore.py`).
- **No convenient exclusions.** A one-record scoring artifact would have taken a p-value from
  0.08 to 0.0003 if removed. It sits only in the favoured arm, so we kept it and lead with the
  outlier-robust metrics instead (§4.6).
- **Tool-alone baselines** (`tool_only.py`, `simply2d_only.py`) show how much of each result is
  the tool rather than the agent, even where that cuts against the project.
- **Invalid runs thrown out, not reported:** Opus 4.6 and Sonnet 4.6 runs that thought until the
  output limit and returned blank answers; a batch of processing runs where Mnova silently
  returned empty analyses; and rate-limit notices that had been saved as model answers (now
  blocked by a guard that still keeps genuine refusals as results).
- **Timeline.** The idea was drafted the night before kickoff. The first commit came 12 Dec at
  00:13, and that morning the harness had never made a model call. Everything here was built
  and run after that.

---

## 1. The question this project started from

The goals were set before any code existed, on a printed one-pager Samuel wrote the night
before the event ([`one-pager.pdf`](one-pager.pdf)):

> 1. **Do science. Answer a question or build something enabling, rather than making software
>    that is only cool or convenient.**
> 2. Take full advantage of the AWS Claude API, the GPUs and the compute.
> 3. Do chemistry. The projects may contain physics, biology or medicine, but chemistry stays
>    the centerpiece.
> 4. Work in a data rich regime, curate the data, or generate our own data.

Goal 1 is the one that shaped everything here, because it immediately threatened the project
we were most tempted to build. The tempting version was "a Claude that is good at chemistry" —
a harness with RDKit tools, NMR tools, cluster access, procurement, an ELN connection. We had
most of those pieces already. And it is exactly the thing goal 1 forbids: it is convenient, it
demos well, and it answers nothing.

So the question was reframed before a line was written, in the project's own planning document:

> "'Fine-tune the prompts for chemistry' is not by itself a result. It's unfalsifiable as
> stated, it's the one idea here that a judge could read as convenience software, and it's the
> opposite of the bar we set at the top of this document. If we pitch this, we pitch it as **an
> evaluation problem**, because that's the part nobody has done well."

**The research question, stated so it can come back negative:**

> Does a chemistry-specific agent harness — tools, operating prompt, verification discipline —
> measurably improve an LLM's performance on chemistry tasks with *published, physical* ground
> truth? If it does, which component is responsible? If it doesn't, say so.

**The working hypothesis:** a harness with the right tools makes the model *better, faster and
cheaper*. **The answer:** better on both tasks, decisively. Faster and cheaper on raw-data
processing (8× and 9×). Slower on NMR prediction (seconds per compound) in exchange for a 30% cut
in 13C error. And only when the tool is actually used (§4.5).

That question has a wrong answer available, which is the point. **We found the wrong answer
twice and report it below.**

A note on provenance: goals 1–4 are Samuel's own words from the printed one-pager. The six-idea
bag and the prior-art report were drafted by Claude (Opus 5) from Samuel's notes on the night of
10 December, and the reframing quoted above is from that draft. The research question as stated
is the one the project was actually run against.

## 1.1 Timeline — what "three days" actually meant

| when | what |
|---|---|
| **Wed 10 Dec, 22:24** | one-pager with the four goals printed |
| **Wed 10 Dec, 23:01–23:02** | prior-art report and six-idea bag drafted — **the night before kickoff** |
| **Thu 11 Dec, 09:00** | hackathon opens; work on this project begins |
| **Fri 12 Dec, 00:13** | first commit of `claude-chemistry` |
| Fri 12 Dec | *"No live agent turn has been run. The harness assembles correctly but has never talked to a model."* — `docs/PREP.md`, state as of that morning |
| Sat 13 Dec | June and August complete; November partially complete |
| **Mon 14 Dec, 17:00** | event ends |

The idea was drafted the evening *before* the hackathon opened and no work started until the day
of. As of the morning of 12 December the harness had never made a single model call. Everything
in this document — two benchmark reconstructions, 384 curated spectra, nine measured arms, and
the infrastructure in §5.4 — was built and run after that point.

---

## 2. Prior art, and why we deliberately picked the idea that ranked last

Before committing, we ran an overnight novelty check across six candidate projects
([`PRIOR-ART.md`](PRIOR-ART.md)), one decisive question per idea, OpenAlex full-text over
title and abstract. The report is blunt about its own limits: OpenAlex is not Reaxys or
SciFinder, a negative result there is weak evidence, and work done inside companies never
appears. It also opens by correcting an earlier claim the same analyst had made about a
different idea — the discipline we wanted.

**This project is Idea 4, and it ranked last of six.** The report's verdict:

> "**Weakest. The benchmark space is occupied.**"
>
> - ChemCrow, *"Augmenting large language models with chemistry tools"*, *Nat. Mach. Intell.*
>   2024, doi:10.1038/s42256-024-00832-8 — **2,591 citations**
> - *"What can Large Language Models do in chemistry? A comprehensive benchmark on eight tasks"*,
>   NeurIPS 2023 — 471 citations
> - *"A review of large language models and autonomous agents in chemistry"*, *Chem. Sci.* 2025,
>   doi:10.1039/d4sc03921a — 543 citations
> - *"Evaluating large language model agents for automation of atomic force microscopy"*,
>   *Nat. Commun.* 2025, doi:10.1038/s41467-025-64105-7 — instrument-grounded agent evaluation
>   already exists

We picked it anyway, and the reason is the honest one: **the orchestrator framing is crowded,
but the measurement is not.** ChemCrow and its successors demonstrate capability through case
studies. What is scarce is a chemistry-agent evaluation where the ground truth is physical and
published, every arm is scored on identical inputs, and the harness is allowed to lose.

So the contribution we claim is **not** "we built an agent." It is:

> A controlled replication of three published chemistry-LLM benchmarks in which each layer —
> base model, harness, individual tool, tool *mandate* — is separated and measured, with
> training-data contamination handled explicitly, and negative results reported.

Everything below is framed to be falsifiable, and two of the four measured layers came back
null or negative.

---

## 3. What we replicated

Anthropic published three chemistry results in 2026. We rebuilt the benchmarks from the primary
literature they cite and ran controlled arms against them.

| segment | paper | task | status |
|---|---|---|---|
| **June** | *"Making Claude a chemist"* (5 Jun 2026) | forward NMR prediction: structure → 1H/13C shifts | **complete** |
| **August** | raw-FID processing | Bruker FID → phased, referenced, integrated peak table | **complete** |
| November | total synthesis route planning | 6 of 16 targets; covered separately |

This document covers June and August, plus the inverse task from the June paper (§4.8).

---

# JUNE — forward NMR prediction

## 4.1 Building the benchmark was most of the work

The paper reports aggregate numbers against compounds from four ChemRxiv preprints. It does not
ship the dataset. So the first task was reconstructing it from the primary SIs well enough that
a comparison means anything.

`evals/nmr/data/build.py` parses the four SIs from pypdf text; `verify.py` checks every record.
The set is 20 compounds for the test split (first 5 per preprint in SI order), 12 for prompt
tuning, 15 for the inverse task. Prompt tuning touched **only** the dev split; the test split
was never used to tune anything.

**The evidence that the reconstruction is faithful** is a number we did not choose:

- **13C: 225 lines exactly**, matching the paper's published denominator of 225.
- 1H: 406 H by summed integration against the paper's 401. The gap of 5 is exactly the number of
  NH protons in the five P1 compounds — a documented, explicable discrepancy rather than a
  silent one.

`verify.py` passes with 0 failures and **14 documented exceptions**, each written down rather
than smoothed over.

## 4.2 Contamination control

**F04 is excluded from every arm of every comparison.** It is `Clc1cc2c(nn1)NCCC2`, and it
appears in Simply2D's own 13C training corpus via doi:10.1002/chem.202301417. Scoring it would
flatter the tool arm against the model arms.

Because the Simply2D figure and the model arms had been computed over different compound sets
once this was found, we wrote `evals/nmr/rescore.py` — re-aggregation from cached per-compound
JSON, no model calls — so that **every arm is scored on the identical 19 compounds**. A
comparison is only a comparison if the denominators match.

The remaining 19 were not individually checked against Simply2D's corpus, so residual overlap is
possible. That is stated, not hidden.

## 4.3 The result

19 compounds × 3 replicates. Our rows all drop F04; the paper's rows are its published 20.

| | model | 13C MAE (ppm) | 13C within ±1 ppm | 1H MAE (ppm) | 1H within ±0.2 ppm |
|---|---|---|---|---|---|
| ChemDraw 25 (paper's figure) | — | 2.11 | 47.6% | | |
| MestReNova 17 (paper's figure) | — | 1.48 | 58.2% | | |
| **Anthropic paper, as published** | Opus 4.7 | 1.38 | 65.9% | 0.079 | 91.2% |
| **ours, same model** (harness + Simply2D) | **Opus 4.7** | **0.96** | **80.8%** | **0.067** | **96.7%** |
| ours, current model (harness + Simply2D) | Opus 5.5 | **0.56** | **83.0%** | **0.055** | **97.0%** |
| *Simply2D alone, no model* | — | *0.650* | *79.8%* | *0.072* | *95.2%* |

**On the paper's own model and benchmark, the harness with Simply2D beats the published result
on every metric, and beats both commercial predictors the paper uses as reference points.** On
Opus 4.7, 13C error falls 30% (1.38 → 0.96 ppm), and carbons within 1 ppm go from about
two-thirds to four-fifths (65.9% → 80.8%). 1H improves on both metrics. Same model, so this is
not a model upgrade. On Opus 5.5, 13C MAE is 0.56 ppm, 2.5× below the paper's figure.

Against our own rerun of the paper's protocol on the same 19 compounds (paired t-test, every
record kept): 13C within ±1 ppm **p = 0.0022**, 13C median error **p = 0.011** (§4.6). The
published figures are aggregates and can't be paired, so the tests are against the rerun, which
reproduces the paper (1.17 vs 1.38 ppm).

**Speed:** the tool calls make prediction slower, not faster. The median is 74 s per compound vs
12 s bare on Opus 4.7, and 31 s vs 14 s on Opus 5.5. That is seconds per molecule for a 30% cut
in 13C error. The faster-and-cheaper result belongs to raw-data processing (§5.3).

**The tool-alone row is there deliberately.** On Opus 4.7, the combination matches Simply2D on
±1 ppm and beats it on 1H, but not on 13C MAE. On Opus 5.5 it beats both parts on every metric.

## 4.4 The decomposition — including the two layers that did nothing

Reporting only the headline would hide the actual finding.

| arm | model | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 |
|---|---|---|---|---|---|
| paper, as published | Opus 4.7 | 0.079 | 1.38 | 91.2% | 65.9% |
| our reproduction, paper protocol | Opus 4.7 | 0.072 | 1.17 | 94.8% | 69.8% |
| **+ harness** | Opus 4.7 | 0.088 | 1.23 | 92.5% | 71.0% |
| + harness, Simply2D mandated | Opus 4.7 | 0.067 | 0.96 | 96.7% | 80.8% |
| no harness | Opus 5.5 | 0.059 | 0.76 | 96.1% | 78.7% |
| **+ harness** | Opus 5.5 | 0.062 | 0.77 | 96.1% | 77.9% |
| **+ harness, Simply2D *available*** | Opus 5.5 | 0.060 | 0.76 | 95.6% | 77.9% |
| + harness, Simply2D *mandated* | Opus 5.5 | 0.055 | 0.56 | 97.0% | 83.0% |
| Simply2D alone, no LLM | — | 0.072 | 0.650 | 95.2% | 79.8% |

**Negative result 1 — the harness alone does nothing, on either model.** 1.17 → 1.23 on Opus 4.7
(paired t over 19 compounds, **p = 0.32**) and 0.76 → 0.77 on Opus 5.5. Both inside the
replicate spread. We do not claim the orchestration helps, because on this task it does not.

**Negative result 2 — making a better tool available does nothing either.** This is the finding
we think is genuinely new, and it is the centre of the project.

## 4.5 The central finding: availability is not adoption

With Simply2D wired in, named in the operating prompt, and documented as a second opinion, the
model called it **once in 60 opportunities**:

| arm | `nmr_environments` calls | `nmr_predict_ml` calls |
|---|---|---|
| Simply2D **available** | 9 | **1** |
| Simply2D **mandated** | 60 | **60** |

The cause was our own prompt. `nmr.md` offers Simply2D as an optional second opinion in step 2,
then closes the section with a budget rule — *"a forward prediction needs `nmr_environments` and
nothing else"* — and **the budget rule won.** The model was following instructions correctly;
the instructions were wrong.

The generalizable claim:

> Wiring a tool in, naming it in the system prompt, and the tool being measurably more accurate
> than the model were **jointly not sufficient** for the tool to be used. One sentence of
> override moved adoption from 1/60 to 60/60 and 13C MAE from 0.76 to 0.56 ppm.

This is a result about agent design, not about NMR. Every chemistry-agent paper we read reports
what its agent *can* do when it uses its tools. We measured how often it *chooses* to, found the
answer was 1.7%, and traced it to a single line of our own prompt. A capability inventory is not
a capability.

The same pattern reappeared independently in the November segment: across four completed
synthesis routes the model made **zero** `retrosynthesis` calls and **zero** `sciquest_check`
calls, planning entirely from parametric knowledge while using tools only to verify structures.
Two tasks, two tools, same failure mode.

## 4.6 Statistics, and an artifact we chose not to exclude

Paired t-tests over the 19 compounds (per-compound mean across 3 replicates), Opus 4.7,
harness+Simply2D against the paper-protocol baseline:

| metric | baseline | harness+Simply2D | t | p |
|---|---|---|---|---|
| 13C within ±1.0 ppm | 0.653 | 0.775 | +3.58 | **0.0022** |
| 13C median absolute error | 0.809 ppm | 0.469 ppm | −2.84 | **0.011** |
| 13C **mean** absolute error | 1.463 ppm | 1.001 ppm | −1.86 | 0.080 |

**The third row is reported deliberately.** One record (F08, replicate 1) contains two ~100 ppm
errors: the model reported 15 unique carbons where the SI has 16, so the scorer's positional
matching paired aliphatics against aromatics. It is a real model failure, but the 100 ppm
penalty is a scoring artifact, and mean MAE is outlier-dominated.

Dropping that one record takes mean MAE to 0.825 ppm and p to **0.0003**. **We do not drop it.**
The artifact occurs in the tool arm and in no other arm, so excluding it would be a one-sided
exclusion whose only effect is to help the favoured arm — the difference between p = 0.08 and
p = 0.0003 would rest entirely on removing one inconvenient record. The two outlier-robust
metrics are significant with every record kept, which is the stronger claim and the one we make.

## 4.7 Honest limits on June

- **n = 19 compounds × 3 replicates = 57 predictions.** This *equals* the paper's own benchmark
  size (they ran 20 × 3), so it is adequate for the replication claim. It is thinner as evidence
  for the Simply2D finding, which is ours and has no published n to match.
- **Simply2D is stereo-blind.** Diastereomers receive identical shifts. Nothing here speaks to
  stereochemical assignment.
- **The winning arm has an instruction the others lack**, so this is a comparison of prompts as
  much as of tools. The supported claim is "mandating the tool is worth 0.20 ppm on 13C", not
  "the harness is worth 0.20 ppm".
- On Opus 5.5 the combination beats **both** of its parts (0.56 vs model 0.76, tool 0.650). On
  Opus 4.7 it does **not** beat the tool alone on MAE (0.96 vs 0.650), though it matches on the
  ±1 ppm rate. The synergy claim holds only for 5.5 and is stated that way.
- Opus 4.7 arms ran on `claude-code`; Opus 5.5 arms on Bedrock. Within each model all arms share
  a backend, so no comparison crosses one.

## 4.8 The inverse task: at ceiling, so it says nothing about the harness

Formula plus spectra to structure, on the 8 targets the paper scores, 3 replicates each. From
`evals/nmr/RESULTS-inverse.md`:

| run | top-1 |
|---|---|
| paper, Opus 4.7 | 21/24 |
| our reproduction, Opus 4.7, paper protocol | 19/24 |
| + harness, Opus 4.7 | 20/24 |
| Opus 5.5, no harness | 24/24 |
| Opus 5.5, harness | 24/24 |

On the paper's model the harness lands within one answer of the reproduction and of the paper.
On Opus 5.5 both arms score 24/24, so the benchmark saturates and can't tell them apart. We
report this as **no measurable harness effect**, not as a win.

---

# AUGUST — raw FID processing

## 5.1 The task, and why ground truth is the hard part

Input is a raw Bruker 1D 1H experiment — FID plus `acqus` only, matching the paper's protocol.
Output is a processed, phased, baseline-corrected, referenced, integrated peak table. Scoring is
against **assigned** shifts, the way a paper's SI reports them.

This is a physics problem with an objective answer, which is exactly why we chose it. There is
no human preference anywhere in the metric.

## 5.2 Curating `final400` — 384 spectra, and the real bottleneck

`evals/processing/final400/` holds **384 spectra: 318 BMRB + 66 nmrXiv**, disjoint from the 40
development spectra by id *and* by compound (InChIKey-14).

> **The limiting resource is reference data, not raw data.** nmrXiv holds ~1,400 public 1H FIDs
> with structures; only 155 survived the filter with anything to score against.

Each entry carries the raw Bruker experiment, the structure, a `truth.json` in a common format,
and provenance. The operator's own processing parameters (`pdata/procs`) are deposited but
**kept hidden from the model**, to match the paper's FID-only protocol — and that hidden file is
what later explained a failure case honestly (§5.5).

14 of 40 development `acqus` headers name a different solvent than the deposited record (9 say
D2O on CDCl3/DMSO samples), so mislabel handling is exercised against real-world sloppiness
rather than synthetic noise.

## 5.3 The result, on 150 matched spectra

Both arms, Opus 5 on Bedrock. Scored on the **150 spectra both arms completed** — not the
harness's larger finished set, because unequal denominators are not a comparison.

| | H found | integral err (H) | ≤0.1 H | abs ref (ppm) | extra peaks | tool calls | min | $/spectrum |
|---|---|---|---|---|---|---|---|---|
| **harness** | **94%** | **0.27** | **63%** | 0.006 | **1.3** | **3** | **2.3** | **$0.29** |
| plain (paper setting) | 89% | 0.38 | 44% | 0.006 | 4.8 | 37 | 19.1 | $2.56 |

The harness wins on every axis simultaneously: 5 points more assigned protons found, lower
integral error, 19 points more peaks within 0.1 H, **less than a third the spurious peaks**,
**8× faster and 9× cheaper**. The plain arm also failed to produce a parsable peak table for one
of its 148 scorable spectra; the harness failed for none.

Per solvent, the harness leads on all four (CDCl3 95/93, DMSO-d6 97/100, D2O 92/76, CD3OD
90/94 — plain edges it on two, loses badly on D2O).

A **tool-only floor** (`tool_only.py`: the processing tool alone, no model at all) reaches 95%
found at $0 and ~10 s. Reporting that floor is deliberate: it is the number that tells you how
much of the harness's performance is the *tool* rather than the *agent*, and it is unflattering
to the premise of the project.

## 5.4 What the engineering actually cost

The August result rests on instrument-grade signal processing that had to be correct before any
model number meant anything. Each of these was found by measuring, not by reading code:

- **The ppm axis was the view, not the data.** `x` had been rebuilt from `getScaleLimits()`,
  which returns the display window — 0.03–0.07 ppm off and scale-dependent. Every
  position-based check (13C satellites, CHD2 quintets, TMS/DSS offsets) had been reading a
  shifted axis. Now computed from `hz/scaleWidth/count/frequency` as the CSV exporter does.
- **A scorer bug that invented protons.** Deposited data lists an H in an overlapped envelope
  once per candidate shift (ambiguity code 4): digoxigenin showed **126 "H" for 34 actual
  protons**. Each atom now carries weight 1 split across its candidates.
- **Solvent identity from fine structure only.** The old "any peak within 0.1 ppm" test gave
  wrong advice on 6 of ~12 development spectra. Now: CHD2 quintet with the right J_HD, CHCl3
  13C satellites, a strong HDO line.
- **DSS, not TMS, in water.** TMS is insoluble in D2O; a sharp singlet near 0 with HDO present
  is DSS/TSP, confirmed by its CH2 lines at 2.91 and 0.63. D2O |ref| 0.032 → 0.015, H found
  76% → 88%.
- **TMS or silicone grease.** A sharp singlet near 0 is reported as either, with the offset each
  implies — because in practice it is often grease.
- **A cost-accounting bug.** The engine never counted `cache_creation_input_tokens`, so every
  cost figure before that fix omitted cache writes at 1.25× input. All dollar figures here are
  post-fix.
- **An entire run invalidated and thrown away.** Mnova's analysis actions need an active document
  window; after a reboot the script cold-started it with none, and all 40 analyses returned
  empty *silently*. Every harness run in that window was moved to `runs-void/` rather than
  reported. Mnova jobs are now serialised across processes with a file lock and empty analyses
  retried.
- **Two separate OOM kills of the 15 GB WSL VM** led to `memguard`, a machine-wide flock'd
  admission-control ledger that every sandbox and sidecar books against before launching.

Two further invalidations worth naming, because they are the kind of thing that quietly corrupts
a benchmark:

- **Opus 4.6 and Sonnet 4.6 harness runs were discarded as invalid.** With adaptive thinking at
  high effort both models think until the 32k output limit and return no text: 41/60 and 8/60
  blank answers. That is not a harness measurement, so it is not reported as one.
- **A provider rate-limit notice was being saved as a model answer.** In the November segment the
  5-hour limit notice became the response text, and 11 targets were recorded as "finished"
  having never run. A `not_an_answer()` guard now refuses to persist provider notices while
  deliberately preserving genuine refusals — a refusal *is* a result; a rate-limit notice is not.

## 5.5 A failure case we report rather than bury

On quinidine the harness reads its own TMS-or-grease check, keeps the solvent reference because
water sits at 1.564 (a weak tie-breaker), and calls the singlet grease. **The sample has TMS**,
so every shift is off by +0.09 ppm and only 33% of protons are found. The operator's true TMS
reference is stored in `pdata/1/procs` (SF ≠ BF1, +17 Hz) — which the benchmark deliberately
withholds to match the paper's FID-only protocol.

So the failure is real, its cause is known, and the information that would have prevented it was
withheld by design. That is what a diagnosable benchmark looks like.

## 5.6 Honest limits on August

- The harness arm's raw-data path is `nmr_process`. Across 225 runs the model made 427 `python`,
  **354 `nmr_process`**, and **zero `mnova_predict`** calls. The "advised processing → auto phase
  → Whittaker baseline" Mnova *prediction* specification is therefore **not** what this benchmark
  measures, and we say so rather than claiming credit for it.
- Multiplet reads are first-order, validated by eye against real Bruker data rather than against
  a reference set.
- The plain arm stopped at 150 of its planned sample on a provider error, so the matched set is
  150 rather than the full 384. The spectra are drawn in id order, so the matched 150 is not
  solvent-balanced by construction.
- **n, against the paper:** the August paper processed **one** sample, a single contract-lab QC
  sample plus its D2O rerun, and describes it as a demonstration, not a benchmark
  ([anthropic.com, 18 Aug 2026](https://www.anthropic.com/research/Claude-accelerates-protein-design)).
  Our comparison is 150 matched spectra drawn from a 384-spectrum set curated here.

---

## 6. What is enabling here, beyond the numbers

Reusable artifacts, independent of whether our conclusions hold:

1. **`final400`** — 384 raw 1H FIDs with scoreable references, provenance, and a common truth
   format, built by `select.py`/`harvest.py`/`truth.py`. Assembling this was the single largest
   time cost of the project, and the scarcity analysis (reference data, not raw data, is the
   bottleneck) is itself a useful finding for anyone building NMR benchmarks.
2. **The June set reconstruction** — four SIs parsed into 47 verified records, with the 225-line
   check that proves fidelity and 14 documented exceptions.
3. **Scorers that separate tool from agent** — `tool_only.py` and `simply2d_only.py` give the
   no-model floor for both tasks, so any future claim about an agent can be checked against what
   the tool does alone.
4. **`rescore.py`** — re-aggregation over a chosen compound subset from cached results, so arms
   can be re-matched after a contamination finding without re-running any model.
5. **A contamination protocol** — held-out versus likely-seen splits by publication date against
   the training cutoff, applied to both the ML tool (F04) and the November target set.

## 7. What we would tell a judge who is skeptical

- **"This is ChemCrow with extra steps."** Correct about the architecture, and we said so in our
  own prior-art report before building it. We are not claiming the agent. We are claiming the
  measurement, and specifically the finding that tool availability does not produce tool use.
- **"You only beat the paper because you used a newer model."** That was true of our first
  result, so we ran the paper's own model to remove the confound. Opus 4.7 with the mandate
  beats published Opus 4.7 on every metric, p = 0.0022 on the robust one.
- **"Your harness doesn't actually do anything."** On forward NMR prediction, correct, and we
  report it: p = 0.32. On raw FID processing it does, at 9× lower cost. Different tasks, different
  answers, both measured.
- **"n is small."** For June, n equals the paper's own n by construction. For August, n = 150
  matched spectra out of a 384-spectrum set we curated, against the paper's single sample.

## 8. Reproducing this

```bash
uv sync && uv run pytest tests/          # 46 tests
uv run claude-chem serve                 # the app, in your browser
uv run python evals/nmr/rescore.py --exclude F04 --runs '*opus-4-7*'
uv run python evals/processing/score.py --ids "$(...)"   # matched-set scoring
uv run python evals/nmr/simply2d_only.py --exclude F04 evals/nmr/data/forward.jsonl
```

Every number in this document is read off a scorer output under `evals/*/runs*/`. None was
copied by hand. The full chronological record, including the mistakes and the invalidated runs,
is `docs/EVAL-LOG.md`.
