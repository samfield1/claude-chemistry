# Forward NMR benchmark — run log

Protocol and scorer: `evals/nmr/score.py`. Dataset: `evals/nmr/data/` (see CURATION.md).
Columns are means over replicates. Reference rows are read off Figures 2 and 4 of Anthropic's
"Making Claude a chemist" (5 Jun 2026), 20 compounds x 3 replicates.

| when | run | n x reps | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % | mult exact % | J mean / ≤0.5 Hz | unparsed | tokens in/out |
|---|---|---|---|---|---|---|---|---|---|---|
| paper | Opus 4.7 (reference) | 20x3 | 0.079 | 1.38 | 91.2 | 65.9 | | ~0.5 / 80–84% | | |
| paper | Opus 4.6 (reference) | 20x3 | 0.113 | 1.68 | 82.0 | 59.1 | | ~0.5 / 80–84% | | |
| paper | Sonnet 4.6 (reference) | 20x3 | 0.145 | 2.15 | 82.3 | 49.5 | | ~0.5 / 80–84% | | |
| paper | MestReNova 17 (reference) | 20x1 | 0.150* | 1.48 | 52.4 | 58.2 | | 1.9–2.0 / 26–35% | | |
| paper | ChemDraw 25 (reference) | 20x1 | 0.143 | 2.11 | 75.8 | 47.6 | | 1.9–2.0 / 26–35% | | |
| 2026-12-12 01:19 | baseline-claude-opus-4-6-v1 | 20x3 | 0.122 | 2.16 | 85.1 | 60.0 | 82.9 | 1.00 / 77% | 0 | 16k/70k |
| 2026-12-12 01:45 | baseline-claude-opus-4-6-v1-dev | 12x1 | 0.126 | 2.52 | 83.5 | 58.9 | 65.2 | 1.23 / 65% | 0 | 3k/15k |
| 2026-12-12 01:58 | harness-claude-opus-4-6-v1-dev-v3 | 4x1 | 0.140 | 2.15 | 74.1 | 57.4 | 75.9 | 1.26 / 44% | 0 | 15k/107k |
| 2026-12-12 02:01 | baseline-claude-opus-5-5-dev-v4 | 12x1 | 0.059 | 0.80 | 97.4 | 79.1 | 66.5 | 1.37 / 86% | 0 | 0k/0k |
| 2026-12-12 02:03 | harness-claude-opus-5-5-dev-v4 | 12x1 | 0.059 | 0.80 | 95.7 | 79.8 | 72.6 | 1.52 / 78% | 0 | 0k/0k |
| 2026-12-12 02:10 | baseline-claude-opus-5-5-test-v4 | 20x1 | 0.060 | 0.78 | 96.8 | 76.0 | 86.2 | 0.39 / 81% | 0 | 0k/0k |
| 2026-12-12 12:30 | baseline-claude-opus-5-5-test-v4 | 20x3 | 0.060 | 0.76 | 96.2 | 77.3 | 84.8 | 0.37 / 81% | 0 | 0k/0k |
| 2026-12-12 12:42 | harness-claude-opus-5-5-test-v4 | 20x3 | 0.059 | 0.78 | 96.1 | 76.8 | 85.4 | 0.41 / 80% | 0 | 0k/2k |
| 2026-12-12 12:49 | harness-claude-opus-5-5-dev-dev-v5-mnova | 12x1 | 0.056 | 0.84 | 97.4 | 77.9 | 68.7 | 1.33 / 86% | 0 | 0k/0k |
| 2026-12-12 13:19 | baseline-claude-opus-5-5-bedrock-test | 20x3 | 0.060 | 0.79 | 95.9 | 77.4 | 85.0 | 0.39 / 81% | 0 | 20k/96k |
| 2026-12-12 13:21 | harness-claude-opus-5-5-bedrock-test | 20x3 | 0.063 | 0.79 | 95.7 | 76.5 | 87.2 | 0.37 / 83% | 0 | 0k/117k |
| 2026-12-12 13:42 | baseline-claude-sonnet-4-6-paper-test | 20x3 | 0.120 | 2.61 | 84.6 | 50.8 | 80.1 | 0.88 / 83% | 0 | 16k/78k |
| 2026-12-12 13:43 | baseline-claude-opus-4-7-paper-test | 20x3 | 0.074 | 1.22 | 94.4 | 68.6 | 83.8 | 0.85 / 80% | 0 | 20k/83k |
| 2026-12-12 13:43 | baseline-claude-opus-4-6-v1-paper-test | 20x3 | 0.119 | 2.20 | 84.6 | 58.9 | 82.3 | 1.03 / 80% | 0 | 16k/70k |
| 2026-12-12 14:07 | harness-claude-opus-4-7-paper-test | 20x3 | 0.090 | 1.29 | 92.2 | 69.7 | 82.8 | 0.53 / 77% | 0 | 0k/349k |
| 2026-12-12 14:22 | thinking-only-claude-opus-4-7-paper-test | 20x3 | 0.077 | 1.36 | 94.3 | 68.4 | 83.3 | 0.54 / 79% | 0 | 20k/129k |
| 2026-12-12 14:24 | harness-nothink-claude-opus-4-7-paper-test | 20x3 | 0.085 | 1.36 | 93.9 | 67.1 | 83.0 | 1.03 / 80% | 0 | 0k/143k |
| 2026-12-12 15:10 | harness-claude-sonnet-4-6-paper-test | 20x3 | 0.141 | 2.30 | 23.8 | 12.9 | 25.0 | 0.95 / 62% | 41 | 0k/1804k |
| 2026-12-12 15:12 | harness-claude-opus-4-6-v1-paper-test | 20x3 | 0.120 | 1.64 | 77.0 | 50.4 | 72.1 | 0.73 / 79% | 8 | 239k/1382k |
| 2026-12-12 23:02 | harness-claude-opus-5-5-bedrock-simply2d | 20x3 | 0.061 | 0.78 | 95.3 | 76.6 | 87.2 | 0.38 / 80% | 0 | 0k/120k |
| 2026-12-12 23:17 | harness-ml-claude-opus-5-5-bedrock-ml | 20x3 | 0.056 | 0.57 | 96.6 | 82.3 | 86.5 | 0.38 / 83% | 0 | 0k/121k |
| 2026-12-13 13:58 | harness-ml-claude-opus-4-7-47-ml | 20x3 | 0.069 | 0.97 | 96.3 | 79.8 | 84.2 | 0.68 / 77% | 0 | 1k/2k |
