## Processing

One pass of Advised Processing (FT + window), automatic phase (ph0 −1.3, ph1 0.0), full‑auto Whittaker baseline, GSD peak picking and automatic multiplet analysis in MestReNova.

Two things needed correcting, and both change the numbers:

- **The acqus header is wrong.** It says D₂O; the spectrum has a singlet at 7.26 carrying ¹³C satellites (J = 209 Hz), i.e. residual CHCl₃. The first pass had referenced the axis on a line it assumed was HDO, which put everything ~0.11 ppm too high. Re-processed with `solvent=CDCl3`, referenced on the satellite‑confirmed CHCl₃ line.
- **Reference cross-check:** on that axis the intense silyl singlet (S/N 1400) sits at −0.016 ppm, so CHCl₃ (7.26) and TMS (0.00) disagree by 8 Hz at 500 MHz. Below the precision of a two‑decimal table; I kept the satellite‑confirmed CHCl₃ reference.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193831/spectrum.png`
Processed document (open to inspect/touch up): `.../1H-mnova-193831/processed.mnova`

## What the sample is (inferred, not asked for, but it sets the integrals)

The pattern is a Δ⁴-3-ketosteroid with a 21-CH₂OH — deoxycorticosterone (11-deoxycorticosterone, C₂₁H₃₀O₃, 30 H). Supporting evidence from nmrshiftdb2 analogs at near-identical environments (r = 4–5): H4 5.72 obs/5.72 db; 19-CH₃ 1.17/1.18; 18-CH₃ 0.69/0.68; H9 0.96/1.00; 21-CH₂ 4.29/4.20. The 19.8 Hz geminal coupling is the giveaway: that size only occurs for a CH₂ flanked by a carbonyl, i.e. HO-CH₂-C(=O)-, and the 3.13 triplet (J = 4.8) is the OH coupling back to it.

Consequence for the table: the 4.24–4.34 multiplet that Mnova fits as a 1H "dd (4.6, 19.8)" is really the **2H AB quartet** of the 21-CH₂ (Δδ ≈ 0.04 ppm, J ≈ 19.8, each line further split ~4.6 by OH); its four lines span exactly the 0.10 ppm fitted window, and GSD under-integrates them. Integrals below are scaled to 30 H on that basis; the 1.51–1.91 envelope carries residual H₂O (1.56) on top of 8 skeletal H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.72 | 5.75–5.67 | br s | — | 1 |
| 4.29 | 4.34–4.24 | AB q (each line d, OH) | 19.8, 4.6 | 2 |
| 3.13 | 3.17–3.09 | t (OH, exch.) | 4.8 | 1 |
| 2.68 | 2.73–2.61 | m | — | 2 |
| 2.35 | 2.46–2.22 | m | — | 4 |
| 2.02 | 2.06–1.97 | ddd | 13.4, 5.1, 3.2 | 1 |
| 1.74 | 1.91–1.51 | m (+ H₂O 1.56) | — | 8 |
| 1.40 | 1.46–1.31 | m | — | 3 |
| 1.17 | 1.20–1.15 | s | — | 3 |
| 1.09 | 1.15–1.03 | m | — | 1 |
| 0.96 | 1.00–0.90 | ddd | 12.0, 10.6, 4.2 | 1 |
| 0.69 | 0.71–0.62 | s | — | 3 |

Not compound: CHCl₃ 7.26, TMS 0.00 (−0.016 as referenced), H₂O ~1.56 (inside the 1.74 envelope).

Caveats: the 2.68, 2.35, 1.74, 1.40 and 1.09 envelopes are overlapped ring multiplets and the individual J values there are not extractable from the 1D; the raw GSD areas before rounding were 0.83, 1.01, 0.81, 1.82, 4.11, 1.01, 8.61, 3.08, 2.92, 1.19, 1.00, 3.02 (sum 29.4), so the rounding to whole H is mine, from the 30-H assumption.

```json
{"peaks": [{"shift": 5.72, "range": [5.67, 5.75], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 4.29, "range": [4.24, 4.34], "mult": "ABq", "J": [19.8, 4.6], "integral": 2.0}, {"shift": 3.13, "range": [3.09, 3.17], "mult": "t", "J": [4.8], "integral": 1.0}, {"shift": 2.68, "range": [2.61, 2.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.35, "range": [2.22, 2.46], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.02, "range": [1.97, 2.06], "mult": "ddd", "J": [13.4, 5.1, 3.2], "integral": 1.0}, {"shift": 1.74, "range": [1.51, 1.91], "mult": "m", "J": [], "integral": 8.0}, {"shift": 1.40, "range": [1.31, 1.46], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.17, "range": [1.15, 1.20], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.09, "range": [1.03, 1.15], "mult": "m", "J": [], "integral": 1.0}, {"shift": 0.96, "range": [0.90, 1.00], "mult": "ddd", "J": [12.0, 10.6, 4.2], "integral": 1.0}, {"shift": 0.69, "range": [0.62, 0.71], "mult": "s", "J": [], "integral": 3.0}]}
```