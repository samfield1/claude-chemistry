**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185518/spectrum.png` (500 MHz, DMSO-d6; TMS-referenced, S/N 9150 — the reference is confirmed on TMS).

Processing done in MestReNova: Advised Processing (FT, window, zero-fill), autophase (ph0 1.2, ph1 1.9), full-auto Whittaker baseline, solvent/TMS reference, then GSD peak picking and automatic multiplet analysis.

Table (integrals normalised so the two methyl singlets = 3H; no structure was supplied, so scaling is relative):

| shift (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 11.05 | 11.11–10.98 | s (br, exchangeable NH/OH) | – | 0.5 |
| 7.98 | 8.02–7.94 | dd | 7.5, 1.4 | 1.7 |
| 7.81 | 7.87–7.75 | m (overlapped, ~dt core 7.4, 1.4) | – | 2.0 |
| 5.12 | 5.16–5.09 | t (br, with allylic fine coupling) | 7.2, ~1.4 | 0.9 |
| 3.16 | 3.24–3.12 | d | 7.2 | 2.2 |
| 1.72 | 1.75–1.70 | s (br) | – | 2.9 |
| 1.63 | 1.68–1.61 | s (br) | – | 3.1 |

Notes, separating measured from judged: the 2.52 line is residual DMSO-d5 and is removed from the compound list. The "J = 24.7 Hz" and "10.3 Hz" that Mnova fitted at 7.81/7.98 are artefacts of overlapping aromatic multiplets, not real couplings, so I relabelled those. The 1.72/1.63 "d, 1.3–1.5 Hz" are the usual allylic 4J of a prenyl gem-dimethyl group — chemically singlets with fine structure. The 11.05 and 5.12 integrals being low is consistent with partial exchange/broadening (11.05) and baseline-limited GSD fitting. The pattern (CH2 d 3.16 / vinyl t 5.12 / two 3H at 1.72, 1.63) is a 3-methylbut-2-enyl (prenyl) group on an aromatic ring bearing an exchangeable NH/OH.

```json
{"peaks": [
 {"shift": 11.05, "range": [10.98, 11.11], "mult": "s", "J": [], "integral": 0.5},
 {"shift": 7.98, "range": [7.94, 8.02], "mult": "dd", "J": [7.5, 1.4], "integral": 1.7},
 {"shift": 7.81, "range": [7.75, 7.87], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 5.12, "range": [5.09, 5.16], "mult": "t", "J": [7.2], "integral": 0.9},
 {"shift": 3.16, "range": [3.12, 3.24], "mult": "d", "J": [7.2], "integral": 2.2},
 {"shift": 1.72, "range": [1.70, 1.75], "mult": "s", "J": [], "integral": 2.9},
 {"shift": 1.63, "range": [1.61, 1.68], "mult": "s", "J": [], "integral": 3.1}
]}
```