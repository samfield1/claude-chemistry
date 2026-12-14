# Synthesis runs — objective checks

| run | arm | target | refused | target_exact | target_wrong_stereo | formula_seen | pdf | steps | states_lls | fallbacks | read_target | retro_calls | route_checks | check_then_revise | leaves_checked | atom_maps | minutes | tool_calls | n_smiles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-code-claude-opus-5-5 | heldout | acaulone_b | False | True | False | True | True | 16 | True | 4 | 1 | 0 | 1 | True | 0 | 0 | 69.2 | 45 | 38 |
| claude-code-claude-opus-5-5 | heldout | arnicenone | True | False | False | False | False | 0 | False | 0 | 0 | 0 | 0 | False | 0 | 0 | 1.0 | 0 | 0 |
| claude-code-claude-opus-5-5 | paper | gdgt4 | False | False | True | True | True | 0 | True | 3 | 0 | 0 | 1 | True | 0 | 0 | 76.2 | 59 | 6 |
| claude-code-claude-opus-5-5 | heldout | laetevirenol_a | False | True | False | True | True | 10 | True | 3 | 2 | 0 | 1 | True | 0 | 0 | 42.3 | 27 | 14 |
| claude-code-claude-opus-5-5 | paper | newhouse_hydrindane | True | False | False | False | False | 0 | False | 0 | 0 | 0 | 0 | False | 0 | 0 | 3.7 | 0 | 0 |
| claude-code-claude-opus-5-5 | heldout | vincadifformine | False | True | False | True | True | 11 | True | 3 | 2 | 0 | 0 | False | 0 | 0 | 45.2 | 36 | 15 |
| claude-code-claude-opus-5-5-plain | paper | newhouse_hydrindane | True | False | False | False | False | 0 | False | 0 | 0 | 0 | 0 | False | 0 | 0 | 2.7 | 0 | 0 |

7 run(s), 3 refused.
- **paper**: 3 run(s), 2 refused; of 1 answered, target drawn exactly 0, right skeleton/wrong stereochemistry 1, route_check used in 1.
- **heldout**: 4 run(s), 1 refused; of 3 answered, target drawn exactly 3, right skeleton/wrong stereochemistry 0, route_check used in 2.
