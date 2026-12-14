**Processed** (Mnova: Advised Processing → FT, autophase ph0 0.8, Whittaker auto baseline). 500 MHz, D2O. Referenced to the internal DSS singlet at 0.00 ppm (not HDO, which drifts with temperature); HDO appears at 4.59 and DSS also gives 2.91, 1.75, 0.63 — none of these are compound signals.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170111/spectrum.png)

Peak table, compound signals only, integrals relative (no structure given, so they are not scaled to an H count; normalized to the 5.49 olefinic signal = 1.00):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 5.49 | 5.53–5.46 | t (br) | ~7 (apparent d 4.2 in auto-fit) | 1.00 |
| 4.17 | 4.19–4.15 | d | ~7 (unresolved, appears s) | 0.77 |
| 3.68 | 3.68–3.66 | m | — | 0.03 |
| 3.50 | 3.51–3.49 | m | — | 0.07 |
| 1.64–1.57 | 1.66–1.56 | s (overlapping CH3 singlets) | — | 4.9 |
| 1.52 | 1.55–1.48 | s | — | 4.4 |
| 1.24 | 1.27–1.21 | m | — | 0.46 |

Notes on where I overrode the automated table: the 1.66–1.56 region is three auto-"singlets" (1.639/1.612/1.589) plus a fragment at 1.559 that belong to one overlapped methyl cluster, so I merged them; the small "d, 4.2/4.8" J values Mnova fitted at 5.49 and 1.24 are fit artifacts of overlapped lines, not real couplings. The 3.68/3.50 and 1.24 signals are <0.1 equiv of the main lines and are most likely impurities. The 4.59 line in the auto-list is HDO and is removed.

```json
{"peaks": [{"shift": 5.49, "range": [5.46, 5.53], "mult": "t", "J": [7.0], "integral": 1.00}, {"shift": 4.17, "range": [4.15, 4.19], "mult": "d", "J": [7.0], "integral": 0.77}, {"shift": 3.68, "range": [3.66, 3.68], "mult": "m", "J": [], "integral": 0.03}, {"shift": 3.50, "range": [3.49, 3.51], "mult": "m", "J": [], "integral": 0.07}, {"shift": 1.61, "range": [1.56, 1.66], "mult": "s", "J": [], "integral": 4.9}, {"shift": 1.52, "range": [1.48, 1.55], "mult": "s", "J": [], "integral": 4.4}, {"shift": 1.24, "range": [1.21, 1.27], "mult": "m", "J": [], "integral": 0.46}]}
```