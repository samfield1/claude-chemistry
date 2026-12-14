## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`/`acqus`: TD 32768 (16384 complex), SW 10.017 ppm (4006.4 Hz), SFO1 399.9538 MHz, NS = 1, `zg`, probe 5 mm BBO |
| digital filter | removed Bruker DSP group delay (DECIM 32 / DSPFVS 12) before FT |
| window | exponential, LB = 0.3 Hz |
| zero-fill | 16 k → 64 k complex points (digital resolution 0.061 Hz/pt) |
| FT | complex FT, reversed, ppm axis from SFO1/BF1 (centre 4.50 ppm) |
| phase | automatic (ACME) then refined by minimising lineshape antisymmetry of the 4 analyte singlets → PH0 = +119.3°, PH1 = −36.8° |
| baseline | peak-masked, iteratively-reweighted 5th-order polynomial; residual baseline ≈ ±0.2 kHz vs 4.3 M peak height (noise σ ≈ 0.37 k, S/N ≈ 11 700) |
| reference | TMS line set to 0.000 ppm (SR = −0.29 Hz) |

Spectrum (full + expansions, with integral traces): **`spectrum.png`** — it shows one aromatic singlet at 7.99, three N-CH₃ singlets at 3.87/3.39/3.20, residual DMSO at 2.51, water at 3.32 and TMS at 0.00. Note: the `SOLVENT` field says CDCl₃ but the data are clearly **DMSO-d₆** (2.51 quintet, H₂O 3.32, LOCKPPM 2.49); the pattern is **caffeine**.

Linewidths are 1.7–2.6 Hz FWHM for every analyte line, i.e. all are genuine singlets (no resolved couplings).

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.988 | 8.05–7.93 | s | – | 0.99 (1H) | H-8 (imidazole CH) |
| 3.865 | 3.94–3.79 | s | – | 3.00 (3H) | N7-CH₃ |
| 3.391 | 3.44–3.36 | s | – | 2.94 (3H) | N3-CH₃ |
| 3.324 | 3.36–3.27 | s (br) | – | 0.53 | H₂O (solvent) |
| 3.198 | 3.26–3.14 | s | – | 3.06 (3H) | N1-CH₃ |
| 2.508 | 2.55–2.47 | quint | 1.6 | 0.96 | DMSO-d₅ residual |
| 0.000 | 0.05–(−0.05) | s | – | 0.34 | TMS (reference) |

Integrals normalised to the mean of the three CH₃ singlets = 3.00 H each; the aromatic H integrates to 0.99 H → 1 : 3 : 3 : 3, exactly as expected for caffeine. Weak features at 3.69/4.04 and 3.02/3.37 are ¹³C satellites (¹J_CH ≈ 140 Hz) of the methyl singlets, not separate resonances.

```json
{"peaks": [{"shift": 7.988, "range": [7.93, 8.05], "mult": "s", "J": [], "integral": 0.99}, {"shift": 3.865, "range": [3.79, 3.94], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.391, "range": [3.36, 3.44], "mult": "s", "J": [], "integral": 2.94}, {"shift": 3.324, "range": [3.27, 3.36], "mult": "s", "J": [], "integral": 0.53}, {"shift": 3.198, "range": [3.14, 3.26], "mult": "s", "J": [], "integral": 3.06}, {"shift": 2.508, "range": [2.47, 2.55], "mult": "quint", "J": [1.6], "integral": 0.96}, {"shift": 0.0, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.34}]}
```