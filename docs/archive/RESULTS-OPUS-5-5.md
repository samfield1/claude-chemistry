# Opus 5.5 results (Dec 12, 2026)

Snapshot of every benchmark run on Claude Opus 5.5, kept apart from the same-model
comparison against the papers (see `docs/EVAL-LOG.md`). The papers used older models (the NMR
paper: Opus 4.7, Opus 4.6 and Sonnet 4.6), so these rows are **not** apples to apples with the
paper's. They show what the current model does with and without the harness.

Raw records: `evals/nmr/runs/*claude-opus-5-5*`. Tables: `evals/nmr/RESULTS.md` and
`RESULTS-inverse.md`.

## Forward NMR (SMILES to 1H/13C), test set 20 compounds × 3 replicates

| arm | backend | 1H MAE | 13C MAE | 1H ±0.2 | 13C ±1.0 | mult exact | ΔJ / ≤0.5 Hz |
|---|---|---|---|---|---|---|---|
| no tools | Bedrock | 0.060 | 0.79 | 95.9% | 77.4% | 85.0% | 0.39 / 81% |
| harness v4 | Bedrock | 0.063 | 0.79 | 95.7% | 76.5% | 87.2% | 0.37 / 83% |
| no tools | claude -p | 0.060 | 0.76 | 96.2% | 77.3% | 84.8% | 0.37 / 81% |
| harness v4 | claude -p | 0.059 | 0.78 | 96.1% | 76.8% | 85.4% | 0.41 / 80% |
| *paper, Opus 4.7* | | *0.079* | *1.375* | *91.2%* | *65.9%* | | *~0.5 / 80–84%* |

The arms tie on shifts. Multiplicity is about 2 points higher with the harness on both backends.

## Inverse NMR (formula + spectra to structure), 8 targets × 3

| arm | top-1 | top-3 |
|---|---|---|
| no tools, Bedrock | 24/24 | 24/24 |
| harness, Bedrock | 24/24 | 24/24 |
| *paper, Opus 4.7* | *21/24* | |

## Mnova

| | 13C MAE | 13C ±1.0 |
|---|---|---|
| Mnova alone, test set (`evals/nmr/mnova_only.py`) | 1.59 | 54.7% |
| *paper's Mnova row* | *1.484* | *58.2%* |
| harness + `mnova_predict`, dev 12×1 | 0.84 | 77.9% (v4 without it: 79.8%) |

Mnova is about half as accurate as Opus 5.5 on 13C and adds nothing to a forward prediction.

## Caveat

The source preprints were public before Opus 5.5's training cutoff (P1 is a 2021 ChemRxiv), so
part of the gain over the paper's numbers may be memorisation.
