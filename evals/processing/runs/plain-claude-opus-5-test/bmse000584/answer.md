## Processing (what I did)

**Acquisition** (from `acqus`): 499.84 MHz ¹H, `zgpr`, DMSO‑*d*₆, TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), AQ = 2.33 s, D1 = 1 s, NS = 4, DECIM/DSPFVS = 24/12.

| step | choice |
|---|---|
| digital filter | group delay = 70.167 pts → removed as a linear phase **after** FT (no points discarded) |
| window | exponential, LB = 0.3 Hz |
| zero fill | 16384 → 65536 (0.107 Hz/pt) |
| FT | complex FT + Bruker spectrum reversal |
| phase | PH0 = **−93.5°**, PH1 = **+8.7°** — ACME autophase alone left ~10° of PH0 error (visible as 1/Δ dispersive tails ±0.3 ppm around every line); I refined it by nulling the wing asymmetry of four isolated lines |
| baseline | signal‑masked penalized least squares (2nd‑difference, λ = 10⁸) → flat, zero‑mean baseline (σ_noise ≈ 0.7 kU) |
| referencing | residual DMSO‑*d*₅ set to 2.500 ppm (raw acqus axis put it at 2.4928, so +0.0072 ppm) |

Line width 1.3–1.6 Hz FWHM. Peaks picked at >8σ; **¹³C satellites** (0.55 % each, ±1J/2) were identified and excluded from the integral regions: 7.611/7.291 (¹J = 158.7 Hz), 7.041/6.721 (159.9 Hz), 7.684/7.361, 3.977/3.688 (144.6 Hz, OCH₃), 2.625/2.371 (DMSO).

**Spectrum:** `spectrum.png` (full spectrum + expansions) and `multiplets.png` (the four multiplets at full resolution).

```
OCH3                                                    DMSO
   |                                                      |
   |          OH    H6 H2        H5            H2O        |
---+----------|-----||----------|--------------|----------|---
 11  10   9   8   7   6   5   4   3   2   1   0  ppm
```

## Peak table

Integrals from region sums, normalized so the mean of the three aromatic CH = 1.00 (cross‑checked by Lorentzian deconvolution — areas agree to ≤2 %).

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 9.983 | 9.935–10.035 | br s (3.5 Hz wide) | – | 0.88 | exchangeable OH |
| 7.514 | 7.485–7.545 | dd | 8.2, 2.0 | 1.01 | aromatic H‑6 |
| 7.449 | 7.425–7.478 | d | 2.0 | 0.99 | aromatic H‑2 |
| 6.873 | 6.842–6.908 | d | 8.2 | 1.00 | aromatic H‑5 |
| 3.835 | 3.800–3.868 | s | – | 3.41 | OCH₃ (nominally 3 H) |
| 3.361 | 3.290–3.440 | s (br) | – | 0.41 | H₂O/HDO |
| 2.500 | 2.425–2.578 | s | – | 3.51 | DMSO‑*d*₅ (reference) |

Notes:
- **Quantitation caveat:** recycle time is only 2.33 + 1 s, so the data are not fully relaxed — the fast‑relaxing OCH₃ reads 3.41 instead of 3.00 and the exchangeable OH reads 0.88. The three aromatic CH areas are internally consistent to 2 %.
- Trace impurities not tabulated (each ≤0.02 H): 1.238 (0.021), 2.738, 2.630, 1.055.
- The pattern (1,2,4‑trisubstituted ring with J = 8.2/2.0, one OCH₃, one exchangeable OH) matches a vanilloid such as **vanillic acid**; a COOH near 12.4 ppm would fall outside the 14 ppm sweep (axis stops at 11.71 ppm), and the 9.98 line is 2.5× broader than the CH lines, i.e. exchangeable rather than an aldehyde CH.

```json
{"peaks": [{"shift": 9.983, "range": [9.935, 10.035], "mult": "br s", "J": [], "integral": 0.88}, {"shift": 7.514, "range": [7.485, 7.545], "mult": "dd", "J": [8.2, 2.0], "integral": 1.01}, {"shift": 7.449, "range": [7.425, 7.478], "mult": "d", "J": [2.0], "integral": 0.99}, {"shift": 6.873, "range": [6.842, 6.908], "mult": "d", "J": [8.2], "integral": 1.00}, {"shift": 3.835, "range": [3.800, 3.868], "mult": "s", "J": [], "integral": 3.41}, {"shift": 3.361, "range": [3.290, 3.440], "mult": "s", "J": [], "integral": 0.41}, {"shift": 2.500, "range": [2.425, 2.578], "mult": "s", "J": [], "integral": 3.51}]}
```