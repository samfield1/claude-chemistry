## Processing (nmrglue, from the raw Bruker FID)

| step | what I did |
|---|---|
| read | `fid` + `acqus`: TD 24576 (12288 complex), SW 2017.76 Hz (4.034 ppm), SFO1 500.132 MHz, O1 2000 Hz → window 6.02 → 1.98 ppm, zg30, NS 16, CDCl₃ listed, 298 K |
| digital filter | GRPDLY = 67.985 corrected exactly as a frequency‑domain linear ramp (no point truncation) |
| window / FT | exponential LB = 0.5 Hz, zero‑fill to 64 k, first point ×0.5, complex FT |
| phase | entropy(ACME)-minimisation → PH0 = +154.6°, PH1 = +14.7° (residual after the GRPDLY ramp). All lines come up pure‑absorptive, no negative lobes |
| baseline | asymmetric-least-squares (airPLS, λ=1e9) over the whole range; residual baseline < 0.004 % of the tallest line, noise σ = 1.8e‑5 × max |
| axis | referenced from `acqus` only (SF = SFO1, SR = 0 — no `procs` in the folder), so shifts are the uncalibrated Bruker axis |
| integrals | trapezoidal over the regions below, normalised to the 4.895 doublet = 1.00 H |

Figure written to **`spectrum.png`** (full spectrum with shaded/labelled integrals + zooms on 3.4–3.95 ppm and on the anomeric doublet); the processed trace is also in `spectrum_ppm_intensity.csv`.

```
ppm            vertical ×15
5.32 |##
4.92 |############################################################  d, J=3.6
4.87 |############################################################
4.07 |#########                                        (impurity)
3.87 |############################################################  t, J=6.6
3.72 |############################################################  d, J=2.9
3.67 |#######################################################       dd, 10.1/3.7
3.62 |#######################################################
3.57 |############################################################  OMe 3H + ring H
3.52 |############################################################  OMe 6H
3.42 |############################################################  OMe 3H + 3H
3.27 |###
3.02 |####
2.62 |############################################################  (impurity, sharp s)
2.32 |##############
2.17 |#############
```
(full-height view: only 3.52, 3.57 and 3.42 go off scale — the OMe singlets dominate)

## Peak table

Line positions from a shared-linewidth Lorentzian deconvolution (w ≈ 1.5–1.9 Hz); J's good to ±0.1 Hz.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|---|
| 1 | 4.895 | 4.855–4.935 | d | 3.6 | 1.00 | anomeric H (α) |
| 2 | 3.874 | 3.845–3.905 | t (dd) | 6.6, 6.5 | 1.00 | 1:2:1, lines 1930.8/1937.3/1943.9 Hz |
| 3 | 3.711 | 3.692–3.742 | d (br) | 2.9 | 1.03 | w 2.5 Hz → extra unresolved ~1 Hz coupling (i.e. dd 2.9, ~1) |
| 4 | 3.659 | 3.633–3.690 | dd | 10.1, 3.7 | 1.02 | lines 1823.1/1826.8/1833.2/1836.9 Hz |
| 5 | 3.591 | 3.583–3.613 | s | – | 3.31 | OCH₃ (+ a weak line at 3.600) |
| 6 | 3.568 | 3.552–3.583 | m | – | 1.92 | ring CH's, unresolvable under the OMe's |
| 7 | 3.538 | 3.513–3.552 | s | – | 6.70 | two coincident OCH₃ (resolved as 3.5366/3.5390, Δ 1.2 Hz) |
| 8 | 3.438 | 3.433–3.452 | s | – | 3.15 | OCH₃ |
| 9 | 3.428 | 3.412–3.433 | s | – | 2.86 | OCH₃ (Δδ to #8 = 4.8 Hz, not a J) |
| 10 | 2.637 | 2.620–2.670 | s | – | 0.35 | impurity/solvent |
| 11 | 2.340 | 2.325–2.350 | s | – | 0.08 | impurity |
| 12 | 2.195 | 2.180–2.210 | d | 3.1 | 0.09 | impurity |
| 13 | 4.096 | 4.085–4.110 | s | – | 0.05 | impurity |

Total 2.0–6.0 ppm = 23.0 H‑equivalents; the analyte accounts for ≈22 H.

**Reading of the data:** 15 H as five OCH₃ singlets (3.428, 3.438, 3.538 ×2, 3.591) + 7 ring protons — H1 d (J = 3.6 Hz, α), H2 dd (10.1, 3.6), H4 br d (2.9), H5 t (6.6), with H3/H6a/H6b buried at 3.55–3.58. That is exactly a methyl 2,3,4,6‑tetra‑O‑methyl‑α‑hexopyranoside (small J₄,₅ ≈ 1 Hz → galacto configuration), consistent with the dataset name "agal". Note the 4 ppm acquisition window: anything outside 1.98–6.02 ppm (OH, CHCl₃, TMS, chain CH₂) is filtered out and cannot be integrated.

```json
{"peaks": [
  {"shift": 4.895, "range": [4.855, 4.935], "mult": "d",  "J": [3.6],        "integral": 1.00},
  {"shift": 3.874, "range": [3.845, 3.905], "mult": "t",  "J": [6.6],        "integral": 1.00},
  {"shift": 3.711, "range": [3.692, 3.742], "mult": "d",  "J": [2.9],        "integral": 1.03},
  {"shift": 3.659, "range": [3.633, 3.690], "mult": "dd", "J": [10.1, 3.7],  "integral": 1.02},
  {"shift": 3.591, "range": [3.583, 3.613], "mult": "s",  "J": [],           "integral": 3.31},
  {"shift": 3.568, "range": [3.552, 3.583], "mult": "m",  "J": [],           "integral": 1.92},
  {"shift": 3.538, "range": [3.513, 3.552], "mult": "s",  "J": [],           "integral": 6.70},
  {"shift": 3.438, "range": [3.433, 3.452], "mult": "s",  "J": [],           "integral": 3.15},
  {"shift": 3.428, "range": [3.412, 3.433], "mult": "s",  "J": [],           "integral": 2.86},
  {"shift": 2.637, "range": [2.620, 2.670], "mult": "s",  "J": [],           "integral": 0.35},
  {"shift": 2.340, "range": [2.325, 2.350], "mult": "s",  "J": [],           "integral": 0.08},
  {"shift": 2.195, "range": [2.180, 2.210], "mult": "d",  "J": [3.1],        "integral": 0.09},
  {"shift": 4.096, "range": [4.085, 4.110], "mult": "s",  "J": [],           "integral": 0.05}
]}
```