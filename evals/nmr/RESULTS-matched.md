# Forward NMR — re-aggregated with ['F04'] excluded

Computed from the cached per-compound scores in `runs/`, not re-run. All runs cover the same compounds.

| run | n x reps | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % | mult exact % |
|---|---|---|---|---|---|---|
| baseline-claude-opus-5-5-bedrock-test | 19x3 | 0.059 | 0.76 | 96.1 | 78.7 | 85.7 |
| harness-claude-opus-5-5-bedrock-simply2d | 19x3 | 0.060 | 0.76 | 95.6 | 77.9 | 87.9 |
| harness-claude-opus-5-5-bedrock-test | 19x3 | 0.062 | 0.77 | 96.1 | 77.9 | 87.9 |
| harness-ml-claude-opus-5-5-bedrock-ml | 19x3 | 0.055 | 0.56 | 97.0 | 83.0 | 87.3 |
