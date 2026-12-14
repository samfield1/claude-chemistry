# Evaluation log — Claude Chemistry against Anthropic's three chemistry papers

Started 2026-12-12 01:00 PST. Every number here comes from a script in `evals/`; raw answers
and per-compound scores are in `evals/*/runs/`. Newest entries at the bottom of each section.

## Models we can reach

- Bedrock: Opus 4.6, Sonnet 4.6, Haiku 4.5. Opus 4.7, 4.8, 5, 5.5 all
  return 403 (re-tested 01:08). Bedrock also enforced an account-wide "tokens per day" 429 at
  01:16 after ~10 concurrent requests; the engine now backs off and rotates us-west-2 → us-east-2.
- Opus 5.5 only through `claude -p` (the `claude-code` backend), allowed while Bedrock 5.x stays
  locked. Our prompt, our tools over MCP; Claude Code's own tools are switched off.

## 1. NMR forward prediction ("Making Claude a chemist", 5 Jun 2026)

Dataset rebuilt from the four cited ChemRxiv preprints (`evals/nmr/data/CURATION.md`): first 5
fully characterized compounds per preprint = 20 test compounds, 225 ¹³C lines (paper: 225),
406 ¹H (paper: 401; the 5 extra are the P1 NH). Scorer follows the paper's protocol
(`evals/nmr/score.py`). Dev set: the next 3 compounds per preprint (12), disjoint from test,
used for all prompt and tool iteration. Full run table: `evals/nmr/RESULTS.md`.

| iteration | what changed | set | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 |
|---|---|---|---|---|---|---|
| paper | Opus 4.7, no system prompt | test 20x3 | 0.079 | 1.38 | 91.2% | 65.9% |
| paper | Opus 4.6, no system prompt | test 20x3 | 0.113 | 1.68 | 82.0% | 59.1% |
| baseline | Opus 4.6, paper protocol reproduced | test 20x3 | 0.122 | 2.16 | 85.1% | 60.0% |

The baseline reproduces the paper's Opus 4.6 row within ~3 points on both headline metrics,
which validates the dataset and the scorer.

Harness iterations (dev set, Opus 4.6):
- v1 (aborted 01:50): operating prompt + NMR method + `nmr_shift_lookup` + python. One compound
  took 13 min, 14 tool calls (10 python), 543k input tokens with no cache hits. Too slow to run.
  Fixes: rolling cache breakpoint on the last message; `nmr_environments` tool that does the
  symmetry / diastereotopic-CH2 / signal-count groundwork and database lookup in one call.
- **v2 (01:30).** Rewrote nmr.md around one `nmr_environments` call. Dev subset D01, D02,
  D05, D09: three of four hit Bedrock's daily token cap (see "Quota" below). D02 alone: 16 tool
  calls, 521 s, 45k output tokens, 1H 4/8, 13C 0/7. The model kept running `nmr_shift_lookup` on
  fragments. Run dir renamed `...-dev-v2-ratelimited`.
- **v3 (01:58).** Added a hard budget to nmr.md: one `nmr_environments` call, no identity,
  show_structure, python or fragment lookups. Same four compounds, us-east-2:

  | arm | 1H ±0.2 | 13C ±1.0 | s / compound | output tok / compound |
  |---|---|---|---|---|
  | baseline (dev run, same 4) | 42/54 (77.8%) | 27/54 (50.0%) | ~17 | ~4k |
  | harness v3 | 40/54 (74.1%) | 31/54 (57.4%) | ~300 | ~27k |

  Tool calls 2–4. The database helps 13C (D09 5/16 → 11/16), and slightly hurts 1H. Four
  compounds, one replicate: a direction, not a result.
- **v4 (02:00).** nmr.md now weights the evidence by nucleus: 13C stays near the database median
  at r ≥ 3; 1H is the model's own prediction, with the database used only to catch gross errors.

### Quota (01:45)

Bedrock answered "Too many tokens per day" in us-west-2 after about 2.9M input and 136k output
tokens of Opus 4.6. CloudWatch totals for Opus 4.6 since Dec 10, both regions: 327 calls, 3.62M
input, 465k output, 652k cache read, 273k cache write, about $32 at list price. Opus 4.6 has no
per-day quota in Service Quotas (Opus 4.5's is 6.75M/day), so it cannot be raised through the
API. Measured eval runs moved to Opus 5.5 through `claude -p` (the fallback Samuel allowed);
Bedrock is kept for live app turns.

### Opus 5.5, dev set 12×1 (02:03, `claude -p`)

| arm | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 | mult exact | |ΔJ| / ≤0.5 Hz | s / compound |
|---|---|---|---|---|---|---|---|
| baseline | 0.059 | 0.80 | 97.4% | 79.1% | 66.5% | 1.37 / 86% | ~17 |
| harness v4 | 0.059 | 0.80 | 95.7% | 79.8% | 72.6% | 1.52 / 78% | ~40 |

The two MAEs agree to the printed precision by coincidence; the predictions differ compound by
compound. Bare Opus 5.5 is already far above the paper's best model (Opus 4.7: 91.2% / 65.9%).
On forward prediction the harness does not move the shifts for this model; it improves
multiplicity (computed diastereotopicity) and costs a little on J.

Caveat: the source preprints were public before Opus 5.5's training cutoff (P1 is a 2021 ChemRxiv), so
memorised SI data cannot be ruled out for any model, the paper's included.

## 2. NMR inverse (spectra + HRMS → structure)

Only 8 of the paper's 15 targets are in the four cited preprints (Q6, Q7, Q10–Q15); the other 7
come from uncited sources. Paper (Opus 4.7) on those 8: 21/24 correct. Runner:
`evals/nmr/run_inverse.py`; log: `evals/nmr/RESULTS-inverse.md`.

## 3. Total synthesis ("Blind tests on unpublished total syntheses", 9 Nov 2026)

Verbatim prompt (`evals/synthesis/prompt.md`) and the exact target images from the paper.
Three of four targets are public: GDGT-4 (Burns) and two Newhouse structures. Ground truth
SMILES in `evals/synthesis/targets/targets.json`; the hydrindane's SMILES was derived from its
name and checked against the drawing's wedges with `ring_relationship`.

- 01:45 Opus 5.5 (harness and plain arms) on the Newhouse hydrindane: **both refused** after an
  automated safety check stopped the answer mid-way. The target is an ordinary protected
  hydrindane. Recorded as a refusal; not retried with altered wording.

## Overnight stop (Dec 12)

- ~02:10–02:20: Samuel's Claude plan hit its 5-hour limit ("resets 5am"). Six `claude -p` eval
  processes were running on it at once (two forward test arms at concurrency 2, two synthesis
  runs), and this Claude Code session shares the same plan, so work stopped too.
- GDGT-4 (43.7 min, 39 tool calls) and triconnarin D (47.2 min) were cut off by the limit before
  writing an answer. Moved to `evals/synthesis/runs-failed/`; they need rerunning.
- Forward test set, Opus 5.5, valid records kept: baseline 34/60, harness 14/60. The runner
  skips cached records, so rerunning the same command fills in the rest.
- 02:30 and 02:34: Windows Update (MoUsoCoreWorker, then TrustedInstaller) restarted the PC,
  which ended WSL, the session and the app server. Scratchpad logs in /tmp were lost; all
  results in the repo survived.

## Resumed (Dec 12, 12:22)

- Forward test runs restarted at two `claude -p` processes, concurrency 1 each.
- Tool-list drift: the claude-code backend starts a fresh MCP server per compound, so tools
  registered while `test-v4` was running (02:05: hrms_check, ms_assign, formula_search,
  ontology_lookup, si_check, reaction_table, route_check; 12:30: mnova_predict) were visible to
  later harness compounds. The NMR prompt confines the model to `nmr_environments`, so the effect
  should be small, but the arm is not strictly constant across the run. From 12:30 the eval arm
  pins its tool list to the v4 set (run_forward.py `tool_filter`).
- Mnova prediction works from WSL (`mnova_predict`): paracetamol 13C 168.9 / 153.8 / 131.4 /
  121.8 / 115.8 / 24.0, cold start included, about 1.3 s per call once Mnova is open.

## Results: Opus 5.5 without tools, paper protocol (Dec 12, 12:30)

| task | Opus 5.5 baseline (ours) | Opus 4.7 (paper) | Opus 4.6 (paper) | MestReNova (paper) |
|---|---|---|---|---|
| forward 1H MAE / ±0.2 ppm | 0.060 / 96.2% | 0.079 / 91.2% | 0.113 / 82.0% | 0.150 / 52.4% |
| forward 13C MAE / ±1.0 ppm | 0.76 / 77.3% | 1.375 / 65.9% | 1.680 / 59.1% | 1.484 / 58.2% |
| multiplicity exact | 84.8% | | | |
| mean abs ΔJ / ≤0.5 Hz | 0.37 Hz / 81% | ~0.5 Hz / 80–84% | | 1.9–2.0 Hz / 26–35% |
| inverse, 8 runnable targets, top-1 | 8/8 (1 rep) | 21/24 (3 reps) | | |

Forward: test set 20 compounds × 3 replicates, 0 unparsed. Our Opus 4.6 baseline on the same set
(0.122 / 2.16, 85.1% / 60.0%) reproduces the paper's Opus 4.6 row, which is the check that the
dataset and scorer match the paper's. The bare model is already at ceiling on the inverse task
for these targets; the harness can only match it there.

## Harness vs baseline, Opus 5.5 (Dec 12, 12:45)

| arm | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 | mult | ΔJ / ≤0.5 Hz |
|---|---|---|---|---|---|---|
| baseline, test 20×3 | 0.060 | 0.76 | 96.2% | 77.3% | 84.8% | 0.37 / 81% |
| harness v4, test 20×3 | 0.059 | 0.78 | 96.1% | 76.8% | 85.4% | 0.41 / 80% |
| inverse baseline / harness | 8/8 / 8/8 top-1 | | | | | |

Per-replicate spread for the harness: 13C ±1.0 ranged from 75.6% to 78.7%, and 1H MAE from 0.055
to 0.062. The difference between the arms is inside that spread, so on Opus 5.5 the harness
neither helps nor hurts NMR prediction. It typically made one `nmr_environments` call, taking
about 23 s per compound. On Opus 4.6 (dev, 4×1) the same harness moved 13C ±1.0 from 27/54 to
31/54, which is too small a sample to call. Reading: once the model is this strong, a database
lookup at the HOSE level adds nothing on these molecules. Where the harness does pay is the
checks the bare model doesn't run, such as the SI/HRMS checks (F09, D10, D11 and F16 caught; see
above) and route_check. Next lever for 13C: `mnova_predict` (a v5 arm), not yet measured.

## Mnova arm (v5) and Mnova alone (Dec 12, 13:10)

Dev 12×1, Opus 5.5, with `mnova_predict` added: 13C ±1.0 77.9% and MAE 0.84, against v4's 79.8%
and 0.80 and the baseline's 79.1% and 0.80. The model called Mnova on 6 of 12 compounds, the hard
ones (D01, D02, D03, D08, D09, D12), and gained nothing on any of them.

Mnova by itself (`evals/nmr/mnova_only.py`, no model; equivalent carbons merged):

| set | 13C MAE | 13C ±1.0 |
|---|---|---|
| dev (163 C) | 1.92 | 49.7% |
| test (254 C) | 1.59 | 54.7% |
| paper's Mnova row (test) | 1.484 | 58.2% |

The test row reproduces the paper's Mnova figure, which also confirms that our scorer matches
theirs. Mnova is about half as accurate as Opus 5.5's own 13C prediction, so it cannot help a
forward prediction. The prompt now tells the model not to call it for one. Mnova stays in the app
for real spectra (prediction next to an observed spectrum, and later processing and assignment),
which is the job it was brought in for.

## Rerun on Bedrock, Opus 5.5 (Dec 12, 13:20)

The 5.x quota on the hackathon account was raised this afternoon (Opus 5.5: 30M TPM per profile).
Everything below ran on `us.anthropic.claude-opus-5-5` through our own engine on Bedrock, with no
`claude -p`. The engine now sends `effort` in every arm, because Opus 5.5 cannot turn thinking
off and otherwise defaults to medium. Four runs went concurrently and took about 5 minutes, with
0 API errors.

| forward, test 20×3 | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 | mult | ΔJ / ≤0.5 Hz |
|---|---|---|---|---|---|---|
| baseline, Bedrock | 0.060 | 0.79 | 95.9% | 77.4% | 85.0% | 0.39 / 81% |
| harness v4, Bedrock | 0.063 | 0.79 | 95.7% | 76.5% | 87.2% | 0.37 / 83% |
| baseline, claude -p | 0.060 | 0.76 | 96.2% | 77.3% | 84.8% | 0.37 / 81% |
| harness v4, claude -p | 0.059 | 0.78 | 96.1% | 76.8% | 85.4% | 0.41 / 80% |
| paper, Opus 4.7 | 0.079 | 1.375 | 91.2% | 65.9% | | |
| paper, MestReNova | 0.150 | 1.484 | 52.4% | 58.2% | | |

| inverse (8 targets × 3) | top-1 | top-3 |
|---|---|---|
| baseline, Bedrock | 24/24 | 24/24 |
| harness, Bedrock | 24/24 | 24/24 |
| paper, Opus 4.7 | 21/24 | |

The two backends agree within replicate noise, so the earlier `claude -p` numbers stand. The
conclusion is unchanged: on Opus 5.5 the harness matches the bare model on NMR prediction and
does not beat it. The harness's multiplicity is 2 points higher on both backends (87.2 vs 85.0,
85.4 vs 84.8), which is small but consistent in direction. The Mnova arm was not rerun: Mnova
alone scores the same on any backend, and the prompt no longer calls it for forward prediction.

## Same-model comparison against the papers, and why the harness did not win (Dec 12, 14:30)

### NMR paper, Opus 4.7 ablation (forward, test 20×3, Bedrock)

| arm | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 | mult | ΔJ / ≤0.5 Hz | output tok/compound |
|---|---|---|---|---|---|---|---|
| no harness (paper protocol: no system prompt, no thinking) | 0.074 | 1.22 | 94.4% | 68.6% | 83.8% | 0.85 / 80% | 1,384 |
| thinking only | 0.077 | 1.36 | 94.3% | 68.4% | 83.3% | 0.54 / 79% | ~2,150 |
| harness, no thinking | 0.085 | 1.36 | 93.9% | 67.1% | 83.0% | 1.03 / 80% | ~2,380 |
| harness + thinking | 0.090 | 1.29 | 92.2% | 69.7% | 82.8% | 0.53 / 77% | 5,823 |
| paper, Opus 4.7 | 0.079 | 1.375 | 91.2% | 65.9% | | ~0.5 / 80–84% | |

- **Cost.** The 4× token gap was adaptive thinking, which the paper's protocol leaves off and our
  harness arm turned on, not the tools. Visible answers are the same length (~600 tokens).
- **Effect.** Thinking buys better coupling constants (0.85 to 0.54 Hz) and nothing else. The
  `nmr_environments` lookup makes 1H slightly *worse* on Opus 4.7 (0.074 to 0.085): a
  database median pulls good 1H values toward conformer-averaged ones. Neither helps 13C.
- **Inverse, Opus 4.7.** Harness 20/24 top-1, no harness 19/24 (paper 21/24).

### FID processing (Opus 5): root cause

The first harness run called `nmr_process` 2–4 times per spectrum, then wrote its own
processing in `python` (21–39 calls). The tool failed it in three ways:
1. Relative paths failed (resolved against the engine's cwd, not the session workdir):
   7 wasted calls in 4 spectra. Fixed in `Session._run_tool`.
2. Referencing took the tallest line within ±0.25 ppm of the solvent shift. On quinidine that
   is a compound signal (+0.06 ppm wrong). On neomenthol the header says D2O but the sample
   is CDCl3, so it referenced a compound peak to "HDO" (+0.23 ppm wrong).
3. The table misled: arbitrary integral scale, "cf. DMF"-style labels on compound signals,
   multiplets split into singlets, an edge artefact reported as a 2H broad singlet.

### FID processing: the rebuild

`nmr_process` now runs in MestReNova by default: Advised Processing (Mestrelab's own 1H/13C
template), then automatic phase, then full-auto Whittaker baseline, then reference by solvent,
then GSD peak picking, classification and automatic multiplets. nmrglue is only the fallback
when Mnova is missing. A checks section is computed from the processed data:
- residual solvent line identified by its 13C satellites (CHCl3 ±104.5 Hz);
- the reference line flagged if it lacks satellites that its S/N says should show;
- a sharp singlet near 0 reported as TMS *or* silicone grease, with the offset each implies.
  Samuel's point: it is often grease, not TMS;
- header solvent vs the residual and water peaks actually present.

The model then touches up with `solvent=` and `reference_from/to=`. The NMR prompt now tells it
to call `nmr_process` first, read the checks, make at most one correction, and touch up the
table rather than reprocess.

Direct checks against BMRB:
- neomenthol, header D2O, the check says CDCl3; `solvent='CDCl3'` gives 100% of H found and a
  reference error of −0.007 ppm;
- quinidine with TMS re-referencing gives 100% found and 0.000 ppm.
Remaining weakness: Mnova multiplet integrals (~0.3 H mean error).

### Synthesis paper: blocked

Bedrock Opus 5.5 returned `stop_reason: refusal` on all 12 runs: 2 attempts × 2 arms ×
3 targets. The earlier `claude -p` Opus 5.5 completed GDGT-4. Archived in
`evals/synthesis/runs-failed/refusals-dec12*`.

### FID processing rerun on the Mnova pipeline (Opus 5, Dec 12, 15:20)

| arm | H found | integral err | ≤0.1 H | ref offset | extra peaks | tool calls | min | output tok/spectrum |
|---|---|---|---|---|---|---|---|---|
| no harness (paper setting: python sandbox) | 86% | 0.20 H | 34% | −0.031 | 3.0 | 47 | 20.2 | ~74k |
| harness v1 (old nmr_process) | 89% | 0.41 H | 42% | −0.007 | 8.0 | 32 | 15.6 | ~57k |
| **harness v2 (Mnova pipeline + checks)** | 83% | **0.17 H** | **57%** | +0.012 | 3.5 | **6** | **2.9** | **~12k** |

Per spectrum, v2 beats the no-harness arm on nicotine (100% found against 43%; reference
+0.002 against −0.125), menthone (0.00 H integral error, 0 extra peaks) and neomenthol
(mislabelled header caught and corrected). It loses on quinidine: the model read the
TMS-or-grease check, kept the solvent reference because water sat at 1.564 (a weak
tie-breaker), and called the singlet grease. The sample has TMS, so every shift is +0.09
(33% found). The operator's TMS reference is stored in pdata/1/procs (SF ≠ BF1, +17 Hz), which
the benchmark leaves out to match the paper (FID + acqus only).

### Opus 4.6 / Sonnet 4.6 harness runs: invalid

With adaptive thinking at high effort these two models think until the 32k output limit and
return no text: 41/60 Sonnet 4.6 and 8/60 Opus 4.6 forward answers are blank, and the inverse
runs stopped early. This is not a harness measurement. The like-for-like arm for the paper's
protocol (thinking off) is `harness-nothink`. Rerun those models with it.

## Processing benchmark v3: 40-spectrum BMRB set, tool-only floor (Dec 12)

**Set.** `evals/processing/build_set.py`: 40 raw Bruker 1H FIDs from BMRB metabolomics. CDCl3 13,
DMSO-d6 11, D2O 11, CD3OD 5 (ids in `SETS`), split dev/test alternately within each solvent
(dev 22, test 18). The four spectra used while building `nmr_process` (quinidine bmse000511,
neomenthol 498, menthone 375, nicotine 105) are forced into dev. BMRB has no usable CD3CN
entries; MeCN needs another source (nmrXiv). Benchmark input is fid + acqus only (paper-faithful);
the operator's pdata/procs is saved apart in `data/<id>/pdata-1/`.
14 of 40 acqus headers name a different solvent than BMRB's record (9 say D2O on CDCl3/DMSO
samples), so mislabel handling is exercised for real. Organic samples carry TMS, aqueous DSS.

**Scorer fixes.** (1) BMRB lists an H in an overlapped envelope once per candidate shift
(ambiguity code 4): digoxigenin showed 126 "H" for 34. Each atom now carries weight 1 split over
its candidate shifts. (2) The engine never counted `cache_creation_input_tokens`; costs before
this entry omit cache writes (1.25x input). Both fixed; `score.py` reports per solvent and $.

**Tool-only floor** (`tool_only.py`: `nmr_process` alone, no model, header solvent, no SMILES),
dev 22: v1 90% H found, |ref| 0.017; after the fixes below, v2 **93% found, |ref| 0.013,
integral error 0.37 H, ~10 s and $0 per spectrum**. For scale, the plain-model arm on the
original 4 spectra: 86% found, 20 min, ~$3.

Fixes from reading the checks against the truth:
- D2O: a sharp singlet near 0 with HDO present and no other solvent's fingerprint is DSS/TSP
  (TMS is insoluble in water); the tool re-references to it, confirming DSS by its CH2 lines
  (2.91, 0.63) when visible. D2O |ref| 0.032 -> 0.015, H found 76% -> 88%.
- Solvent identity now comes from fine structure only (CHD2 quintet with the right J_HD, CHCl3
  13C satellites, a strong HDO line). The old "any peak within 0.1 ppm" test gave wrong advice on
  6 of ~12 dev spectra.
- Reference touch-ups move to Python, applied to the exported axis and tables. Mnova re-runs its
  solvent reference on every `process()` call and on D2O re-picks the broad HDO maximum
  differently each time (4.50-4.70 seen), so a `ref_from` read off one pass did not hold in the
  next: three in-script approaches all landed 0.03-0.08 ppm off.
- `checks()` now normalises Mnova's solvent names (DMSO, MeOD, Acetone); DMSO spectra had been
  getting no solvent check at all.

## Processing v4: tool fixes, harness vs plain on the 40, final-set launch (Dec 12 evening)

**Tool fixes, each measured with `tool_only.py` (no model, $0):**
- *ppm axis.* x was rebuilt from `getScaleLimits()`, which is the view, not the data: 0.03-0.07 ppm
  off and scale-dependent. Now from `hz/scaleWidth/count/frequency`, as Mnova's CSV exporter does.
  Every position-based check (satellites, quintets, TMS/DSS offsets) had been reading a shifted axis.
- *Full-footprint integration.* Each multiplet walks out to 3 sigma, splits at valleys, capped at
  25 Hz. Small effect on BMRB data (CDCl3 0.41 -> 0.33 H); the larger integral errors were
  non-compound lines in compound regions, envelope splits, and missed multiplets.
- *Uncovered signals.* Signal above max(10 sigma, 1 % of the tallest compound line) outside every
  Mnova multiplet is reported as a flagged region (nicotine: Mnova had found 3 of ~10).
- *Mnova analysis by processing parameters.* `doAction("nmrAutoPeakPicking")` etc. need an
  active document window; after a reboot Mnova was cold-started by the script with none, and all
  40 analyses came back empty (silently; harness runs during that window are void and moved to
  `runs-void/`). Now `PP.Method=GSD, PP.AutoClassify, PP.Apply` then `Mult.Apply` off/on, as
  Mestrelab's SpectrumQuality.qs does; GUI actions are only the fallback.
- *Referencing.* TMS: sharp singlet within 0.03 of 0 and not at the grease shift -> re-reference
  to it. DSS in D2O: accepted up to +-0.4 ppm (HDO referencing missed by 0.33 on atropine).
  DSS CH2 multiplets reclassified by the tool, so the model no longer drops compound lines.
- Mnova jobs serialised across processes (file lock); empty analyses retried.

**All 40 (now all development data; the final set is the held-out test). Opus 5, Bedrock.**

| | H found | integral err (H) | <=0.1 H | abs ref (ppm) | min | $/spectrum |
|---|---|---|---|---|---|---|
| plain, paper setting (18 test half only) | 95% | 0.25 | 42% | 0.004 | 15.5 | 2.69 |
| harness, effort high | 95% | 0.25 | 55% | 0.005 | 2.5 | 0.30 |
| harness, effort low | 94% | 0.30 | 41% | 0.009 | 1.0 | 0.07 |
| tool only | 95% | 0.33 | 33% | 0.008 | 0.1 | 0 |

The harness ties the paper setting on accuracy at ~1/9 the cost and ~1/6 the time (high), or
~1/40 the cost (low). 73% of harness cost is thinking output.

**Final set** (`evals/processing/final400/`, 384 spectra; BMRB 318, nmrXiv 66; scored against
per-atom assignments, SI lines, shift tables or same-compound references). Runs launched Dec 12
~19:20: harness high (local; Mnova) and plain (agent loop local, python sandbox on garibaldi via
`CHEM_REMOTE_SANDBOX`, one held `shared` node, each call an `srun --overlap` step).

**Incident.** WSL was OOM-killed at 17:33 (34 python processes, 13 GB on a 15 GB VM; mostly another
session's GPU work plus three parallel eval runs). The python sandbox now has a 2.5 GB RLIMIT_DATA
cap and waits for 3 GB free before starting; local eval concurrency is kept to ~8.

---

# 2026-12-13, overnight — the three papers, measured

Session started 22:40 Dec 12 from the handoff in `docs/archive/RESUME-TONIGHT.md`. Everything below is
read off a scorer output under `evals/*/runs*/`; nothing is copied by hand. Runs still in
flight when a section was written say so.

## Infrastructure fixed on the way (Step 2)

The retrosynthesis path had never produced a route end to end. Three real bugs, all found by
running it rather than reading it:

1. **The ZINC inventory is InChIKeys, not SMILES.** `inventory.smi` (17,422,831 lines) holds
   keys like `RYYVLZVUVIJVGH-UHFFFAOYSA-N`; `SmilesListInventory` canonicalises every entry
   through `MolFromSmiles`, so all 17.4 M parsed as `None` and the first `MolToSmiles(None)`
   killed the run. `run_syntheseus.py` now sniffs the first line and, for a key file, uses an
   `InchiKeyInventory` that hashes the candidate's own InChIKey instead. Checked: the first
   200,000 entries are 200,000 parse failures as SMILES.
2. **Retro\* needs a value function.** `RetroStarSearch` inherits `ValueFunctionMixin`, so
   `value_function` is required; the constant-0 evaluator had been passed as `or_node_cost_fn`.
   Now `or_node_cost_fn=MolIsPurchasableCost()` and `value_function=ConstantNodeEvaluator(0.0)`,
   which is retro\*-0 as intended.
3. **AiZynthFinder's env was broken by a transitive pyarrow.** `pyarrow` 26 requires numpy >= 2;
   aizynthfinder 4.4.1 pins numpy 1.26, so every import died. `envs/aizynth.yml` now pins
   `pyarrow<17`.

Both engines then solved 4-methoxy-4'-methylbiphenyl and **independently put the Suzuki
coupling first** — RetroChimera 328 s on the cluster (5 routes from 1940 nodes, 17,422,831
building blocks), AiZynthFinder 59 s locally (81 solved of 472 routes). `sciquest_check` with
`resolve_cas` returned all four leaves with CAS numbers. This is the first end-to-end route the
tool has produced.

## Bedrock refuses total-synthesis planning (Step 4 gate)

One target on `--backend bedrock` to re-test the refusal, since the 5.x quota opened during
Dec 12 and Bedrock is serving the NMR evals fine. It refused again (`stop_reason: refusal`).
Counting the archive in `runs-failed/refusals-dec12*/` that is **13 attempts, 13 refusals**,
against zero refusals for NMR prediction on the same backend and the same model. So the refusal
tracks the task, not the backend or the model. The synthesis queue runs on `claude-code`, where
refusals are per-target instead: `arnicenone` and `newhouse_hydrindane` refused, `acaulone_b`
and `laetevirenol_a` ran with tools.

**This costs us the event's use-AWS goal for the headline synthesis result**, and the honest
framing is that the processing and prediction benchmarks are the AWS results.

## Our own 2025/2026 synthesis benchmark (Step 4a)

Twenty papers downloaded Dec 12, 21:01-21:25. One is a two-page correction, leaving 19
syntheses. **13 targets** now in `evals/synthesis/targets/targets.json`, split by publication
date against the model's training cutoff:

- **heldout** (5, published Jun-Sep 2026): acaulone B, palhinine B, laetevirenol A,
  vincadifformine, arnicenone.
- **seen** (8, published 2025): spiroaspertrione A, aogacillin B, lugdunomycin, leptosphin C,
  dasyscyphin B, rhabdastin B, oleodaphnone, pseudolaric acid B.

The point of the split is the same leakage discipline applied to Simply2D: if the 2025 arm
scores much better, we are measuring recall, not planning.

**Provenance, and where it is weaker than it looks.** Every SMILES came from a PubChem lookup by
name — never transcribed — and was then cross-checked against the formula the paper's own SI
states. 11 of 13 are confirmed that way (6 verbatim, 5 via the `[M+H]+`/`[M-H]-` adduct).
**Two are not**: `arnicenone`'s formula does not appear in its SI at all, and
`pseudolaric_acid_b` comes from a formal synthesis, so the SI never reports the natural
product's own formula. Both rest on PubChem alone. One more caveat: PubChem leaves two of
`aogacillin_b`'s ring stereocentres undefined, so that SMILES is not fully specified.

**The target images are RDKit depictions rendered from these SMILES, not crops of the papers'
schemes.** That is a real difference from the paper's protocol, which showed a publication
drawing, and it makes the structure-reading step easier than theirs. It also makes the set
reproducible from the JSON alone. The runs do still call `structure_from_image` (DECIMER) on
the rendered image, so the read step is exercised.

## August paper — raw-FID processing (Step 5)

`evals/processing/score.py` gained `--sample N` / `--ids`, because without it the scorer
averaged the harness arm's 225 finished spectra against the plain arm's 120 and called that a
comparison. Both arms draw the same seed-0 sample of 120 ids from `final400/manifest.json`
(58 CDCl3 / 31 DMSO-d6 / 20 D2O / 11 CD3OD).

**Status at 23:06: harness 120/120 done, plain 31/120 and still running.** So the matched-120
table is not yet a comparison either. The honest comparison today is on the 31 ids *both* arms
have finished, which is what this table is:

| arm | spectra | H found | integral err (H) | <=0.1 H | abs ref (ppm) | extra peaks | tool calls | min | $/spectrum |
|---|---|---|---|---|---|---|---|---|---|
| harness, effort high | 31/31 | 99% | 0.40 | 59% | 0.004 | 0.7 | 5 | 3.1 | 0.38 |
| plain, paper setting | 30/31 | 89% | 0.51 | 40% | 0.005 | 5.0 | 36 | 19.0 | 2.52 |

The harness is ahead on every axis at once — 10 points more assigned protons found, a lower
integral error, 19 points more peaks within 0.1 H, **one seventh the extra/spurious peaks**,
6x faster and 6.6x cheaper — and the plain arm failed to produce a parsable peak table for 1 of
its 31. That is a stronger result than the development set, where the two tied on accuracy and
the harness only won on cost.

**Caveats that belong next to this number.** (a) n = 31 of a planned 120, and the 31 are
solvent-skewed (16 CDCl3, 12 D2O, 3 DMSO-d6) rather than balanced, because the plain arm works
through ids in order. (b) The plain arm is the slow one, so if it does not reach 120 by morning
the final table should be re-cut on whatever matched n exists, not padded.

**What the harness arm actually is.** Across 225 runs: 427 `python`, **354 `nmr_process`**
(nmrglue), 32 `show_structure`, 12 `nmr_environments`, 10 `identity`, 5 `name_to_structure`,
2 `nmr_shift_lookup`, and **zero `mnova_predict`**. The "advised processing -> auto phase ->
Whittaker baseline" Mnova specification is not what is being measured here; nmrglue is. Fixed
in `CLAUDE.md`, which previously called `nmr_process` a stopgap.

## June paper — NMR prediction (Step 3). The night's best result.

Two arms, both Opus 5.5 on Bedrock, 20 compounds x 3 replicates, re-aggregated over the same
19 compounds with F04 dropped from every arm (`evals/nmr/rescore.py --exclude F04`; F04 is in
Simply2D's own 13C training corpus via 10.1002/chem.202301417).

| arm | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % |
|---|---|---|---|---|
| Opus 5.5, no harness (the paper's control) | 0.059 | 0.76 | 96.1 | 78.7 |
| harness | 0.062 | 0.77 | 96.1 | 77.9 |
| harness, Simply2D **available** | 0.060 | 0.76 | 95.6 | 77.9 |
| **harness, Simply2D mandated** | **0.055** | **0.56** | **97.0** | **83.0** |
| Simply2D alone, no model | 0.072 | 0.650 | 95.2 | 79.8 |

**On Opus 5.5, the combination beats both of its parts.** (Scope added 13 Dec: this does *not* hold on Opus 4.7, where harness + Simply2D gives 13C MAE 0.96, worse than Simply2D alone at 0.650, though equal on the ±1 ppm rate. See `docs/RESULTS-JUNE.md`.) 13C MAE 0.56 is better than the model alone (0.76,
a 26% reduction) *and* better than Simply2D alone (0.650); 1H MAE 0.055 is better than the model
alone (0.059) and far better than Simply2D alone (0.072). That is the division of labour the
override asks for and it is the first arm in this project to beat the bare model on this
benchmark rather than tie it.

**Why the "available" arm did nothing: the model called the tool once in 60 attempts.** Tool
counts across the two arms are exact:

| arm | `nmr_environments` | `nmr_predict_ml` |
|---|---|---|
| Simply2D available | 9 | **1** |
| Simply2D mandated | 60 | **60** |

The cause is our own prompt. `nmr.md` offers Simply2D as an optional second opinion in step 2,
then ends the section with a budget rule — *"a forward prediction needs `nmr_environments` and
nothing else"* — and the budget rule wins. The model was following instructions; the
instructions were wrong. Wiring a tool in, naming it in the prompt, and it being more accurate
than the model were **jointly not sufficient** to get it used.

`nmr.md` was deliberately **not** edited: the synthesis queue was running against it at the
time, and changing the shared prompt mid-flight would have made those runs incomparable. The
override lives in `evals/nmr/run_forward.py` as the `harness-ml` arm, which is honest about
being a prompt change and keeps the product prompt under version control for a considered edit.

**Caveat.** The winning arm has an instruction the other arms do not, so this is a comparison of
prompts as much as of tools. The claim it supports is "mandating the tool is worth 0.20 ppm on
13C", not "the harness is worth 0.20 ppm".

**The obvious next edit to `nmr.md`** (not made tonight, for the reason above): fold Simply2D
into the standard forward workflow and scope the budget rule to exclude it, keeping 1H reasoning
primary since Simply2D is worse there.
