# Forward NMR — re-aggregated with ['F04'] excluded

Computed from the cached per-compound scores in `runs/`, not re-run. All runs cover the same compounds.

| run | n x reps | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % | mult exact % |
|---|---|---|---|---|---|---|
| baseline-claude-opus-4-7-paper-test | 19x3 | 0.072 | 1.17 | 94.8 | 69.8 | 84.5 |
| harness-claude-opus-4-7-paper-test | 19x3 | 0.088 | 1.23 | 92.5 | 71.0 | 83.6 |
| harness-ml-claude-opus-4-7-47-ml | 19x3 | 0.067 | 0.96 | 96.7 | 80.8 | 84.8 |
| harness-nothink-claude-opus-4-7-paper-test | 19x3 | 0.083 | 1.31 | 94.3 | 67.9 | 83.7 |
| thinking-only-claude-opus-4-7-paper-test | 19x3 | 0.075 | 1.32 | 94.7 | 69.5 | 83.8 |
