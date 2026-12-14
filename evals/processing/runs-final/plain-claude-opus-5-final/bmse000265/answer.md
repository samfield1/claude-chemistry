## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 complex), SW = 4807.69 Hz (12.02 ppm), SFO1 = 400.131881 MHz, O1 = 1880.6 Hz, D₂O, 306 K, NS = 1, `zg` |
| digital filter | removed DSP group delay (DECIM 32 / DSPFVS 12 → 74 pts); FID max now at t = 0 |
| window | exponential, LB = 0.3 Hz (AQ = 3.39 s, FID decayed to <1 % → no truncation wiggles; harder apodization only degraded the 2.8 Hz splittings) |
| zero-fill / FT | 16384 → 65536 pts, complex FT, reverse |
| phase | PH0 = −30.2°, PH1 = −23.4° — obtained by fitting pure-absorption Lorentzians to the three multiplets and extrapolating the (linear) phase vs. frequency; residual phase at each multiplet after correction < 0.3° |
| baseline | peak regions (+ the HDO region) masked, 1024-node running-median baseline through the signal-free points, interpolated and smoothed, subtracted. Residual baseline mean ≈ 0 ± 1 (noise σ = 136) across 0–10 ppm |
| axis | ppm from O1/BF1 (no usable internal standard, see note); HDO falls at 4.702 ppm, as expected for D₂O at 306 K |
| quality | FWHM ≈ 1.5 Hz, S/N ≈ 1000 on the aromatic lines |

Plot saved as **`spectrum.png`** (full spectrum with integrated regions shaded + zooms of each multiplet).

What's in it: a huge HDO singlet at 4.70 ppm (single scan, no solvent suppression — ~18× one proton), **three aromatic 1H multiplets and nothing else** (no aliphatic signals above 3σ anywhere from −1 to 4.5 ppm), plus a trace sharp singlet at −0.126 ppm (0.05 H, impurity/trace reference — far too small to be the 9H DSS standard, so I did *not* calibrate to it).

## Peak table

Integrals normalized to the 7.447 multiplet = 1.00 H.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 7.595 | 7.552 – 7.638 | dd | 8.99, 2.84 | 1.03 |
| 2 | 7.447 | 7.405 – 7.490 | d | 2.85 | 1.00 |
| 3 | 6.532 | 6.440 – 6.620 | d | 9.00 | 1.01 |
| – | 4.702 | 4.30 – 5.10 | s (br) | – | ~18 (HDO, solvent — not part of the solute) |

Line positions (parabolic interpolation): 7.6095/7.6024/7.5871/7.5799; 7.4503/7.4432; 7.5435/6.5210 ppm → the 9.0 Hz coupling links the 7.595 and 6.532 protons (ortho), the 2.85 Hz coupling links 7.595 and 7.447 (meta). Integrals are 1:1:1 within ±3 % (range-dependence ≤ 2 %), i.e. a clean three-spin AMX aromatic system — the classic 1,2,4-trisubstituted benzene / 2,5-disubstituted pyridine pattern, with the ortho-only doublet strongly shielded (6.53 ppm, next to a donor substituent).

```json
{"peaks": [{"shift": 7.595, "range": [7.552, 7.638], "mult": "dd", "J": [8.99, 2.84], "integral": 1.03}, {"shift": 7.447, "range": [7.405, 7.490], "mult": "d", "J": [2.85], "integral": 1.00}, {"shift": 6.532, "range": [6.440, 6.620], "mult": "d", "J": [9.00], "integral": 1.01}, {"shift": 4.702, "range": [4.30, 5.10], "mult": "s", "J": [], "integral": 17.95}]}
```