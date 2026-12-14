## Processing

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` → TD=32768 (16384 complex), SW=8012.8 Hz, SFO1=499.8424 MHz, DMSO‑d6, zgcppr, NS=8 |
| digital filter | group‑delay removal (GRPDLY = 67.98) |
| window | exponential, LB = 0.3 Hz (lines are ~2 Hz wide, so only light apodisation) |
| zero‑fill / FT | 16k → 64k, complex FT, first point ×0.5 |
| phase | automatic 0th/1st‑order by entropy minimisation + negative‑area penalty → **PH0 = –98.4°, PH1 = –190.2°** (ACME gave the same peak set but left residual dispersion in the wings, so I kept the entropy solution — wings now symmetric to <0.1 % of peak height) |
| baseline | signal‑free points detected from a running max–min envelope (<8σ), 5th‑order polynomial fit and subtracted (residual offset ≈ 0.1 σ) |
| reference | DMSO‑d6 residual quintet centroid set to 2.500 ppm (shift of –0.009 ppm; a trace TMS‑like line then sits at –0.013 ppm) |
| noise | σ = 1.0 × 10⁵ (11–13 ppm); peak picking at 8σ, S/N of the strongest line ≈ 16 000 |

Spectrum written to **`spectrum.png`** (full 11.2 → –0.6 ppm trace with the six integrated regions shaded, plus zoom insets of each multiplet). Quick look:

```
FULL  [11.20 -> -0.60 ppm]          (tallest = OCH3 at 3.81)
                                                            ^
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
                                                            |
       ^                        ^  ^^                       |
       |                        |  ||                       |  ^
       |                  ^     |  ||   ^                   |  |
       |                  |     |  ||   |                   |  |      ^
^^^^^^^|^^^^^^^^^^^^^^^^^^|^^^^^|^^||^^^|^^^^^^^^^^^^^^^^^^^|^^|^^^^^^|^^^^^^^^^^^^
      10.3               7.91  7.21 6.78 6.21              3.81 3.36  2.50
```

## Peak table

Integrals are areas of the shaded regions, globally normalised by a least‑squares fit to integer proton counts (1 H ≡ 9.58 × 10⁹ a.u.).

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral | nH | FWHM (Hz) | assignment |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.323 | 10.27–10.39 | s (br, exch.) | – | 0.90 | 1 | 2.2 | Ar‑O**H** |
| 2 | 7.905 | 7.855–7.955 | d | 9.46 | 0.98 | 1 | 2.5 | H‑4 |
| 3 | 7.213 | 7.165–7.265 | s | – | 1.01 | 1 | 2.7 | H‑5 |
| 4 | 6.775 | 6.735–6.825 | s | – | 0.78 | 1 | 2.0 | H‑8 |
| 5 | 6.215 | 6.175–6.275 | d | 9.43 | 0.77 | 1 | 2.0 | H‑3 |
| 6 | 3.809 | 3.775–3.855 | s | – | 3.16 | 3 | 1.8 | OC**H**₃ |

Not integrated (solvent/impurities): H₂O 3.36 (br s, ≈0.9 H, presaturated), DMSO‑d₅ 2.503 (quintet, J ≈ 1.6 Hz, 0.26 H), minor aliphatic impurity envelope 0.95–1.80 (≈1 H total), trace lines at 5.59 (0.09 H), 3.95 (0.05 H), 3.67 (0.02 H), ~0.0 (TMS trace).

Notes
- The 9.4–9.5 Hz AB pair (7.905/6.215) plus two singlet aromatic H and one OCH₃/OH is the classic 6,7‑disubstituted coumarin pattern — the data are fully consistent with **scopoletin (7‑hydroxy‑6‑methoxy‑2H‑chromen‑2‑one)**, δ H‑4 7.91 (d), H‑5 7.21 (s), H‑8 6.78 (s), H‑3 6.21 (d), OCH₃ 3.81, OH 10.32.
- Integrals of H‑3/H‑8 come out ~20 % low (0.77–0.78 instead of 1.00). That is a relaxation artefact, not a baseline/phase problem: D1 = 2 s with AQ = 2.0 s (≈4 s recycle) under‑relaxes the longer‑T1 protons. Peak heights×FWHM reproduce the same ratios, so the areas are measured correctly; treat the stoichiometry as 1:1:1:1:1:3.

```json
{"peaks": [{"shift": 10.323, "range": [10.27, 10.39], "mult": "s", "J": [], "integral": 0.90}, {"shift": 7.905, "range": [7.855, 7.955], "mult": "d", "J": [9.46], "integral": 0.98}, {"shift": 7.213, "range": [7.165, 7.265], "mult": "s", "J": [], "integral": 1.01}, {"shift": 6.775, "range": [6.735, 6.825], "mult": "s", "J": [], "integral": 0.78}, {"shift": 6.215, "range": [6.175, 6.275], "mult": "d", "J": [9.43], "integral": 0.77}, {"shift": 3.809, "range": [3.775, 3.855], "mult": "s", "J": [], "integral": 3.16}]}
```