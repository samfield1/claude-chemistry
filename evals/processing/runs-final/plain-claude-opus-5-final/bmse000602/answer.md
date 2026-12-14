## Processing

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` — TD 32768 (16384 cplx), SW 7002.8 Hz (14.01 ppm), SFO1 499.8423 MHz, BF1 499.84 MHz, `zgpr` (water presat), D₂O |
| digital filter | `remove_digital_filter` (DECIM 24 / DSPFVS 12) → 16312 cplx points |
| window | exponential, LB = 0.5 Hz (lines are 1.7–2.1 Hz wide, so this is non-degrading) |
| zero-fill / FT | ZF to 64 k, FT, reverse |
| phase | PH0 = −66.5°, PH1 = −65.9°. Obtained by fitting the phase of the isolated singlets (8.99/3.78/3.34/2.51) vs. frequency, then refined by a negative-area minimiser. Residual negative lobe = −0.3 % of the tallest peak |
| baseline | `proc_bl.baseline_corrector` (median/node, wd = 40) — flat to ±1.6 × noise over 10.5–13 ppm |
| referencing | carrier (O1 = 2349.75 Hz) = 4.701 ppm; this puts the internal DSS standard at **0.005 ppm**, so the scale is self-consistent (no further shifting applied) |
| S/N | 3350:1 on the 3.78 singlet |

**Spectrum: `spectrum.png`** (full 10 → −0.5 ppm trace + 6 zoomed multiplet panels with the integrals annotated). Quick ASCII preview:

```
                                                                   |
                                                                   |
                                                                   |
       |                                                           |
       |                      |  |                              |  ||    |
       |                      | ||  || ||                       |  ||    |
       |                      | ||  || ||               |       |  ||    |        |
      ||                      | ||  || ||               |       | |||   ||        ||             |              |
      ||   |                |||||||||||||               |   | | ||||||  ||        ||    |   |    ||   |         |
______________________________________________________________________________________________________________________
       9          8           7           6          5           4           3          2           1           0  ppm
```

## Peak table

Integrals normalised so that the five 1-proton signals (7.00, 6.80, 6.71, 6.42, 6.18) average to 1.00 H. J values from Lorentzian deconvolution of each multiplet (±0.1 Hz).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 8.992 | 9.03–8.96 | s | – | 0.80 | sharp impurity singlet |
| 7.001 | 7.030–6.974 | d | 2.0 | 1.03 | ArH (meta-type) |
| 6.799 | 6.832–6.764 | dd | 8.1, 1.8 | 1.01 | ArH |
| 6.710 | 6.742–6.678 | d | 8.1 | 0.95 | ArH |
| 6.421 | 6.456–6.384 | dt | 15.9, 1.6 | 0.96 | =CH–Ar (*trans*) |
| 6.184 | 6.232–6.138 | dt | 15.9, 5.4 | 1.05 | =CH–CH₂ |
| 4.078 | 4.108–4.048 | td | 5.4, 1.7 | 2.05 | CH₂–O |
| 3.783 | 3.802–3.762 | s | – | 2.91 | OCH₃ |
| 3.343 | 3.356–3.330 | s | – | 0.58 | impurity (methanol) |
| 2.507 | 2.526–2.488 | m | ≈1.8 (quintet-like) | 0.27 | impurity |

Not integrated into the table: residual HDO at 4.765 (presaturated, 0.24 H apparent), DSS reference at 0.005 (0.02 H), trace at 1.240 (0.04 H).

The 1:1:1 + 1:1 + 2 + 3 pattern (J = 8.1/1.8/2.0 ring, 15.9 Hz *trans* alkene, OCH₃) is coniferyl-alcohol-like (guaiacyl ring + ArCH=CH–CH₂O). One caveat worth flagging: the 4.08 CH₂ is *formally* expected as a dd (5.4, 1.6); the fit gives a clean symmetric 1:1:2:2:1:1 (spacings 1.67/3.74 Hz), which is an exact triplet-of-doublets — equally well described as two coincident dd's 5.4 Hz apart. I've reported it as observed (td).

```json
{"peaks": [{"shift": 8.992, "range": [8.96, 9.03], "mult": "s", "J": [], "integral": 0.8}, {"shift": 7.001, "range": [6.974, 7.03], "mult": "d", "J": [2.0], "integral": 1.03}, {"shift": 6.799, "range": [6.764, 6.832], "mult": "dd", "J": [8.1, 1.8], "integral": 1.01}, {"shift": 6.71, "range": [6.678, 6.742], "mult": "d", "J": [8.1], "integral": 0.95}, {"shift": 6.421, "range": [6.384, 6.456], "mult": "dt", "J": [15.9, 1.6], "integral": 0.96}, {"shift": 6.184, "range": [6.138, 6.232], "mult": "dt", "J": [15.9, 5.4], "integral": 1.05}, {"shift": 4.078, "range": [4.048, 4.108], "mult": "td", "J": [5.4, 1.7], "integral": 2.05}, {"shift": 3.783, "range": [3.762, 3.802], "mult": "s", "J": [], "integral": 2.91}, {"shift": 3.343, "range": [3.33, 3.356], "mult": "s", "J": [], "integral": 0.58}, {"shift": 2.507, "range": [2.488, 2.526], "mult": "m", "J": [1.8], "integral": 0.27}]}
```