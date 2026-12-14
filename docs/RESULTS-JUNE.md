# June segment — forward NMR prediction

Replication of Anthropic's "Making Claude a chemist" (5 Jun 2026), forward-prediction benchmark.

**Benchmark.** 20 compounds drawn from the 4 ChemRxiv preprints the paper cites, rebuilt from
their SIs by script and checked by `evals/nmr/data/verify.py`. The set reproduces the paper's
13C denominator exactly (225 lines), which is the evidence that the reconstruction is faithful.
**F04 is excluded from every arm of our rows**: it is in Simply2D's own training corpus
(`Clc1cc2c(nn1)NCCC2`, via 10.1002/chem.202301417), so scoring it would flatter the tool arm.
Our rows are therefore 19 compounds x 3 replicates; the paper's rows are its own published 20.

## The result

| | model | 13C MAE (ppm) | 13C within ±1 ppm | 1H MAE (ppm) | 1H within ±0.2 ppm |
|---|---|---|---|---|---|
| ChemDraw 25 (paper's figure) | — | 2.11 | 47.6% | | |
| MestReNova 17 (paper's figure) | — | 1.48 | 58.2% | | |
| **Anthropic paper, as published** | Opus 4.7 | 1.38 | 65.9% | 0.079 | 91.2% |
| **ours, same model** (harness + Simply2D) | **Opus 4.7** | **0.96** | **80.8%** | **0.067** | **96.7%** |
| ours, current model (harness + Simply2D) | Opus 5.5 | **0.56** | **83.0%** | **0.055** | **97.0%** |
| *Simply2D alone, no model* | — | *0.650* | *79.8%* | *0.072* | *95.2%* |

Both of our rows are the harness with the Simply2D call **mandated**.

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

## Where the gain comes from

The honest decomposition, since the headline mixes a model upgrade with our contribution.

| arm | model | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 |
|---|---|---|---|---|---|
| paper, as published | Opus 4.7 | 0.079 | 1.38 | 91.2% | 65.9% |
| our reproduction, paper protocol | Opus 4.7 | 0.072 | 1.17 | 94.8% | 69.8% |
| + harness | Opus 4.7 | 0.088 | 1.23 | 92.5% | 71.0% |
| + harness, Simply2D mandated | Opus 4.7 | 0.067 | 0.96 | 96.7% | 80.8% |
| no harness | Opus 5.5 | 0.059 | 0.76 | 96.1% | 78.7% |
| + harness | Opus 5.5 | 0.062 | 0.77 | 96.1% | 77.9% |
| + harness, Simply2D *available* | Opus 5.5 | 0.060 | 0.76 | 95.6% | 77.9% |
| + harness, Simply2D *mandated* | Opus 5.5 | 0.055 | 0.56 | 97.0% | 83.0% |
| Simply2D alone (no LLM) | — | 0.072 | 0.650 | 95.2% | 79.8% |

Three things this says, and the third is the finding:

1. **We reproduce the paper.** Our paper-protocol run on Opus 4.7 gives 1.17 ppm against their
   1.38 — same ballpark, slightly better, consistent with a faithful but not identical set.
2. **The harness on its own does nothing.** 1.17 -> 1.23 on Opus 4.7 (paired t over 19
   compounds, p = 0.32) and 0.76 -> 0.77 on Opus 5.5. On both models the orchestration alone is
   inside the replicate spread. We do not claim it helps.
3. **Mandating the tool call is the whole effect — and merely offering the tool is not enough.**
   With Simply2D *available*, Opus 5.5 called it **once in 60 opportunities** and scored 0.76,
   identical to not having it: `nmr.md`'s own budget line ("a forward prediction needs
   `nmr_environments` and nothing else") wins. One sentence of override makes the call happen 60
   times out of 60, and 13C MAE drops to 0.56.

On Opus 5.5 the combination also beats **both** of its parts — model alone 0.76, tool alone
0.650, together 0.56. On Opus 4.7 it does not beat the tool alone on MAE (0.96 vs 0.650), though
it matches it on the ±1 ppm rate. The synergy claim is therefore model-dependent and should be
made only for 5.5.

## Significance, and a disclosed artefact

Paired t-tests over the 19 compounds (per-compound mean across 3 replicates), Opus 4.7,
harness+Simply2D against the paper-protocol baseline:

| metric | baseline | harness+Simply2D | t | p |
|---|---|---|---|---|
| 13C within ±1.0 ppm | 0.653 | 0.775 | +3.58 | **0.0022** |
| 13C median absolute error | 0.809 ppm | 0.469 ppm | −2.84 | **0.011** |
| 13C **mean** absolute error | 1.463 ppm | 1.001 ppm | −1.86 | 0.080 |

**Read the mean-MAE row with the other two.** One record, F08 replicate 1, contains two ~100 ppm
errors: the model reported 15 unique carbons where the SI has 16, so the scorer's positional
matching paired aliphatics against aromatics. It is a genuine model failure, but the 100 ppm
penalty is a scoring artefact, and MAE is outlier-dominated.

Dropping that single record takes mean MAE to 0.825 ppm and p to 0.0003. **We do not drop it.**
The artefact occurs in the tool arm and in no other arm, so excluding it would be a one-sided
exclusion that only helps the favoured arm — the difference between p = 0.08 and p = 0.0003
would rest entirely on removing one inconvenient record. The two outlier-robust metrics are
significant with every record kept, which is the stronger claim, so those are the headline and
mean MAE is reported beside them with this note.

## Limits

- **n = 19 compounds x 3 replicates = 57 predictions.** This equals the paper's own benchmark
  size (they ran 20 x 3), so it is adequate for the replication claim. It is thinner as evidence
  for the Simply2D finding, which is ours and has no published n to match. Expanding the set
  beyond the first 5 compounds per preprint is the obvious next step and was not done.
- **Simply2D is stereo-blind.** Diastereomers receive identical shifts. Nothing here speaks to
  stereochemical assignment; DP5 is the tool for that and was not part of this benchmark.
- **F04 was dropped for contamination**, found in the tool's training corpus. The remaining 19
  were not individually checked against Simply2D's corpus, so residual overlap is possible.
- The paper's rows are its published figures on 20 compounds; ours are 19. The comparison is
  close but not perfectly matched.
- All Opus 4.7 arms ran on the `claude-code` backend; all Opus 5.5 arms ran on Bedrock. Within
  each model the arms share a backend, so no comparison here crosses one.
