# Raw-FID processing benchmark

Matched subset: the seed-0 sample of 150 ids that both arms ran.

| run | split | group | spectra | H found | integral err (H) | ≤0.1 H | |ref| (ppm) | extra peaks | tool calls | min | $/spectrum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| harness-claude-opus-5-final-high | final | all | 150/150 | 94% | 0.27 | 63% | 0.006 | 1.3 | 3 | 2.3 | 0.29 |
| harness-claude-opus-5-final-high | final | CD3OD | 11/11 | 90% | 0.29 | 49% | 0.010 | 1.8 | 2 | 2.2 | 0.27 |
| harness-claude-opus-5-final-high | final | CDCl3 | 61/61 | 95% | 0.45 | 52% | 0.008 | 1.2 | 4 | 2.7 | 0.33 |
| harness-claude-opus-5-final-high | final | D2O | 47/47 | 92% | 0.13 | 74% | 0.003 | 1.0 | 3 | 2.1 | 0.26 |
| harness-claude-opus-5-final-high | final | DMSO-d6 | 31/31 | 97% | 0.11 | 74% | 0.005 | 1.6 | 3 | 1.9 | 0.25 |
| harness-claude-opus-5-final-high | final | truth:assigned_atoms | 135/135 | 95% | 0.29 | 62% | 0.005 | 1.3 | 3 | 2.4 | 0.30 |
| harness-claude-opus-5-final-high | final | truth:assigned_same_cmpd | 11/11 | 85% | 0.07 | 79% | 0.014 | 1.1 | 3 | 1.6 | 0.18 |
| harness-claude-opus-5-final-high | final | truth:si_line | 2/2 | 99% | 0.59 | 0% | 0.010 | 2.5 | 9 | 4.0 | 0.58 |
| harness-claude-opus-5-final-high | final | truth:table | 2/2 | 100% | 0.00 | 100% | 0.000 | 1.0 | 1 | 0.9 | 0.11 |
| plain-claude-opus-5-final | final | all | 147/148 | 89% | 0.38 | 44% | 0.006 | 4.8 | 37 | 19.1 | 2.56 |
| plain-claude-opus-5-final | final | CD3OD | 11/11 | 94% | 0.41 | 44% | 0.007 | 6.4 | 38 | 18.2 | 2.51 |
| plain-claude-opus-5-final | final | CDCl3 | 60/60 | 93% | 0.56 | 30% | 0.004 | 5.0 | 38 | 18.3 | 2.69 |
| plain-claude-opus-5-final | final | D2O | 45/46 | 76% | 0.24 | 57% | 0.009 | 4.4 | 36 | 22.4 | 2.45 |
| plain-claude-opus-5-final | final | DMSO-d6 | 31/31 | 100% | 0.23 | 53% | 0.004 | 4.3 | 36 | 16.3 | 2.46 |
| plain-claude-opus-5-final | final | truth:assigned_atoms | 133/134 | 90% | 0.40 | 43% | 0.005 | 4.8 | 37 | 19.5 | 2.61 |
| plain-claude-opus-5-final | final | truth:assigned_same_cmpd | 10/10 | 83% | 0.17 | 55% | 0.011 | 3.7 | 36 | 14.4 | 2.13 |
| plain-claude-opus-5-final | final | truth:si_line | 2/2 | 100% | 0.85 | 6% | 0.011 | 9.0 | 40 | 18.4 | 2.27 |
| plain-claude-opus-5-final | final | truth:table | 2/2 | 100% | 0.03 | 100% | 0.000 | 1.0 | 31 | 17.1 | 1.33 |
