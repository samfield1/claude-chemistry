# Results: every measured outcome, one page

Supporting document for [`SUBMISSION.md`](SUBMISSION.md). Every number is read off a scorer
output under `evals/*/runs*/`. Method, limits and statistics are in the writeup; the full
chronological record, including discarded runs, is [`EVAL-LOG.md`](EVAL-LOG.md).

**Hypothesis:** a harness with the right chemistry tools makes the model better, faster and
cheaper. **Outcome:** better on both tasks; faster and cheaper on raw-data processing; slower
(seconds per compound) on NMR prediction; and only when the tool is actually used.

## 1. Forward NMR prediction (June paper): beats the published result

20 compounds rebuilt from the four ChemRxiv SIs the paper cites (225 13C lines, matching the
paper exactly). F04 is dropped from every one of our arms (it is in Simply2D's training set), so
our rows are 19 compounds × 3 replicates. Full breakdown: [`RESULTS-JUNE.md`](RESULTS-JUNE.md).

| | model | 13C MAE (ppm) | 13C within ±1 ppm | 1H MAE (ppm) | 1H within ±0.2 ppm |
|---|---|---|---|---|---|
| ChemDraw 25 (paper's figure) | — | 2.11 | 47.6% | | |
| MestReNova 17 (paper's figure) | — | 1.48 | 58.2% | | |
| **Anthropic paper, as published** | Opus 4.7 | 1.38 | 65.9% | 0.079 | 91.2% |
| our rerun of the paper's protocol | Opus 4.7 | 1.17 | 69.8% | 0.072 | 94.8% |
| **ours: harness + Simply2D** | **Opus 4.7** | **0.96** | **80.8%** | **0.067** | **96.7%** |
| ours: harness + Simply2D | Opus 5.5 | **0.56** | **83.0%** | **0.055** | **97.0%** |
| Simply2D alone, no model | — | 0.650 | 79.8% | 0.072 | 95.2% |

Paired t-tests, Opus 4.7, harness + Simply2D vs the rerun, every record kept:
13C within ±1 ppm **p = 0.0022**, 13C median error **p = 0.011**, 13C mean error p = 0.080
(a single scoring artifact kept in; see SUBMISSION §4.6).

Median time per compound: 12 s → 74 s (Opus 4.7), 14 s → 31 s (Opus 5.5).

## 2. Which layer did it: the decomposition

| arm | model | 13C MAE | 13C ±1 ppm | Simply2D calls |
|---|---|---|---|---|
| no harness | Opus 5.5 | 0.76 | 78.7% | — |
| + harness | Opus 5.5 | 0.77 | 77.9% | — |
| + harness, Simply2D **available** | Opus 5.5 | 0.76 | 77.9% | **1 / 60** |
| + harness, Simply2D **mandated** | Opus 5.5 | **0.56** | **83.0%** | **60 / 60** |
| rerun, paper protocol | Opus 4.7 | 1.17 | 69.8% | — |
| + harness | Opus 4.7 | 1.23 | 71.0% | — (p = 0.32 vs rerun) |
| + harness, Simply2D mandated | Opus 4.7 | 0.96 | 80.8% | 60 / 60 |

The harness alone does nothing. A tool that is available but optional does nothing, because it
goes unused. The gain appears only once the tool is actually called.

## 3. Raw-FID processing (August paper): better, faster and cheaper

`final400`: 384 raw Bruker 1H FIDs (318 BMRB + 66 nmrXiv), curated here. The paper's result is a
demonstration on **one** sample; ours is n = 150. Both arms Opus 5.5 on
Bedrock, scored on the 150 spectra both completed.

| | protons found | integral error (H) | within 0.1 H | spurious peaks | min / spectrum | $ / spectrum |
|---|---|---|---|---|---|---|
| plain model (paper setting) | 89% | 0.38 | 44% | 4.8 | 19.1 | $2.56 |
| **harness** | **94%** | **0.27** | **63%** | **1.3** | **2.3** | **$0.29** |

## 4. Inverse NMR (spectra → structure): at ceiling, no harness effect

| run | top-1 |
|---|---|
| paper, Opus 4.7 | 21/24 |
| rerun, Opus 4.7 | 19/24 |
| + harness, Opus 4.7 | 20/24 |
| Opus 5.5, with and without harness | 24/24 |

## 5. Synthesis planning (November paper): partial

Not completed; there is no route-quality comparison. Per-run objective checks are in
[`../evals/synthesis/GRADES.md`](../evals/synthesis/GRADES.md). The adoption pattern from §2
recurred: zero `retrosynthesis` calls across the completed unmandated routes, and one call on
each of the three targets started under the mandate before usage limits stopped the runs.
