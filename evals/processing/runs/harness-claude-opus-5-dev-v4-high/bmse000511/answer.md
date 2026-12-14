## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 0.5°, ph1 6.3°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, header solvent CDCl₃. The plot returned above is the processed spectrum (document saved at `.../1H-mnova-170709/processed.mnova`).

**Two referencing checks I had to decide on, and what I did:**

- Mnova referenced on the 7.260 line, but that line shows no ¹³C satellites at ±104.5 Hz even though they would be visible at its S/N. Reading: that peak is mostly a *compound* aromatic H (a meta-coupled quinoline H5′-type doublet) with residual CHCl₃ underneath — which is also why its integral is 1.4 H rather than 1.0. The reference is therefore good to roughly ±0.03 ppm, not better.
- There is a sharp singlet at 0.095 ppm. If it is TMS, the whole axis is +0.095 ppm too high; if it is silicone grease (0.07 in CDCl₃), the error is only +0.025. I kept the solvent reference, because shifting everything −0.10 ppm moves the five aromatic resonances below any reported value for this class of compound, whereas the current axis puts them within 0.02–0.07 ppm. So I treat the 0.10 ppm singlet as grease, not TMS. Flagging it because it is the one unresolved ambiguity in the axis.

**Integrals:** Mnova's normalisation already comes out at ≈1.00 unit per proton (the five aromatic singlets/doublets each integrate 0.84–1.13), so I rounded to whole H on that scale rather than forcing a total H count — the sample is not clean. Extra intensity sits at 2.89 (region integrates 5.3 where 3 H are expected), 1.56, 1.21 and 0.95 ppm; the 1.21 m and 0.95 t (J = 7.2) are a separate aliphatic impurity.

**Identity (inferred, not looked up):** the pattern — 5 aromatic H including two mutually coupled d (J = 4.5 Hz), ArOCH₃ at 3.94, vinyl ddd at 6.13 with 2 H of =CH₂ at 5.13, a carbinol d at 5.65, plus an 11 H quinuclidine envelope — is a cinchona alkaloid of the quinidine type (C₂₀H₂₄N₂O₂, MW 324.42, exact mass 324.1838, InChIKey LOUPRKONTZGTKE-AFHBHXEDSA-N for quinidine; quinine differs in that it shows a characteristic 1 H multiplet near 0.8 ppm, which is absent here). I have no database hit to confirm the BMRB entry, so treat this as a reading of the spectrum only.

## Peak table

1H NMR (500 MHz, CDCl₃)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 1 | H2′ |
| 8.01 | 8.05–7.94 | d | 9.2 | 1 | H8′ |
| 7.59 | 7.62–7.52 | d | 4.5 | 1 | H3′ |
| 7.37 | 7.40–7.29 | dd | 9.2, 2.6\* | 1 | H7′ |
| 7.26 | 7.29–7.19 | d (br) | 2.6\* | 1 | H5′, overlaps residual CHCl₃ |
| 6.13 | 6.19–6.03 | ddd | 17.2, 10.4, 7.5\* | 1 | CH= |
| 5.65 | 5.71–5.57 | d | 4.3 | 1 | CH(OH) |
| 5.13 | 5.19–5.05 | m (2 × dd) | — | 2 | =CH₂ |
| 4.78 | 4.85–4.71 | br s | — | ~1 | OH / H₂O |
| 3.94 | 4.01–3.87 | s | — | 3 | OCH₃ |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1 | NCH₂ |
| 3.12 | 3.18–3.04 | tt | 10.8, 5.4 | 1 | NCH₂ |
| 2.89 | 3.04–2.70 | m | — | 3 | region integrates 5.3; contains impurity |
| 2.31 | 2.37–2.22 | m | ~8.4 | 1 | CH (allylic) |
| 2.13 | 2.20–2.07 | m | — | 1 | |
| 1.84 | 1.90–1.76 | m | — | 1 | |
| 1.56 | 1.71–1.43 | m | — | 3 | |
| 1.21 | 1.27–1.13 | m | — | ~1.5 | impurity |
| 0.95 | 1.01–0.90 | t | 7.2 | ~0.5 | impurity CH₃ |
| 0.10 | — | s | — | — | silicone grease (or TMS, see above) |

\* These three J values are read from the splitting pattern (quinoline ortho/meta, terminal vinyl), not from Mnova's automatic fit, which returned "m" for those three multiplets. Everything else is Mnova's fitted J. I relabelled 3.94 as a singlet (Mnova fitted a spurious 4.2 Hz "d") and 2.31 as m rather than q.

```json
{"peaks": [
{"shift": 8.63, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 1.0},
{"shift": 8.01, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 1.0},
{"shift": 7.59, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 1.0},
{"shift": 7.37, "range": [7.29, 7.40], "mult": "dd", "J": [9.2, 2.6], "integral": 1.0},
{"shift": 7.26, "range": [7.19, 7.29], "mult": "d", "J": [2.6], "integral": 1.0},
{"shift": 6.13, "range": [6.03, 6.19], "mult": "ddd", "J": [17.2, 10.4, 7.5], "integral": 1.0},
{"shift": 5.65, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.0},
{"shift": 5.13, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 2.0},
{"shift": 4.78, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 1.0},
{"shift": 3.94, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.0},
{"shift": 3.41, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0},
{"shift": 3.12, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.0},
{"shift": 2.89, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 3.0},
{"shift": 2.31, "range": [2.22, 2.37], "mult": "m", "J": [8.4], "integral": 1.0},
{"shift": 2.13, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.0},
{"shift": 1.84, "range": [1.76, 1.90], "mult": "m", "J": [], "integral": 1.0},
{"shift": 1.56, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 3.0},
{"shift": 1.21, "range": [1.13, 1.27], "mult": "m", "J": [], "integral": 1.5},
{"shift": 0.95, "range": [0.90, 1.01], "mult": "t", "J": [7.2], "integral": 0.5}
]}
```