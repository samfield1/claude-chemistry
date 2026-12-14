**Processed.** 500 MHz, DMSO‑*d*₆, TMS present (S/N 9150) and the axis is referenced on it (the solvent reference put the TMS line at −0.017, so +0.017 ppm was applied; residual DMSO then sits at 2.50).

Pipeline run in MestReNova: Advised Processing (window + FT), automatic phase (ph0 1.2, ph1 1.9), full‑auto Whittaker baseline, reference by solvent then by TMS, GSD peak picking + automatic multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185500/spectrum.png`
Document: `.../processed.mnova`

### Peak table

No structure was supplied, so integrals are relative. I normalised them so the two upfield singlets = 3H each (they are a clean internal anchor: a gem‑dimethyl/prenyl pair).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 11.05 | 11.11–10.98 | s, br | – | 0.5 (exchangeable) |
| 7.98 | 8.02–7.94 | m | ~7.5, ~1.4 | 1.7 |
| 7.81 | 7.87–7.75 | m | ~7.4, ~1.4 | 2.1 |
| 5.12 | 5.16–5.09 | t (br, allylic fine coupling) | 7.2 (1.4) | 0.9 |
| 3.16 | 3.24–3.12 | d | 7.2 | 2.2 |
| 1.72 | 1.75–1.70 | s (br) | – | 2.9 |
| 1.63 | 1.68–1.61 | s (br) | – | 3.1 |

Corrections I made to Mnova's automatic output:

- **2.52 (0.30H) removed** — residual DMSO‑*d*₆ (CHD₂ quintet), not compound. Mnova had already flagged that it skipped the multiplet fit there.
- **Aromatic region relabelled "m".** Mnova returned 7.98 as "ddd, 1.4/7.5/**10.3**" and 7.81 as "dtd, 1.4/7.4/**24.7**". 10.3 and 24.7 Hz are not aromatic couplings, and the 7.87–7.75 envelope is 60 Hz wide at 500 MHz — too wide for one dd. These are two overlapping signals each fitted as a single multiplet. The physically real couplings in there are ortho ~7.5 Hz and meta ~1.4 Hz.
- **1.72 / 1.63 called singlets**, not "d, 1.3/1.5 Hz": that splitting is the long‑range allylic coupling to the 5.12 vinyl H, which also broadens the 5.12 triplet into the "tp" Mnova reported.
- **3.16 (d, 7.2)** and **5.12 (t, 7.2)** are a reciprocal pair — consistent, and the classic CH₂–CH= of a prenyl group with the two vinyl methyls at 1.72/1.63.

Two things I did not resolve and you should check on the plot: the aromatic integrals come to 3.8H total but split 1.7/2.1 rather than 2/2, so either the two envelopes overlap and the integration boundary at 7.94/7.87 is misplaced, or the pattern is 1H + 3H. And 11.05 integrates to only 0.5H, normal for a partially exchanged NH/OH/COOH in DMSO — treat it as 1H.

```json
{"peaks": [{"shift": 11.05, "range": [11.11, 10.98], "mult": "s", "J": [], "integral": 0.5}, {"shift": 7.98, "range": [8.02, 7.94], "mult": "m", "J": [], "integral": 1.7}, {"shift": 7.81, "range": [7.87, 7.75], "mult": "m", "J": [], "integral": 2.1}, {"shift": 5.12, "range": [5.16, 5.09], "mult": "t", "J": [7.2], "integral": 0.9}, {"shift": 3.16, "range": [3.24, 3.12], "mult": "d", "J": [7.2], "integral": 2.2}, {"shift": 1.72, "range": [1.75, 1.70], "mult": "s", "J": [], "integral": 2.9}, {"shift": 1.63, "range": [1.68, 1.61], "mult": "s", "J": [], "integral": 3.1}]}
```