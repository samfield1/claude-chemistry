## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 500 MHz (BF1 499.84), SW 7002.8 Hz (14.01 ppm), TD 32768, `zgpr` (1 s CW presat on HOD), D2O, NS 4, AQ 2.34 s |
| digital filter | DSPFVS 12 / DECIM 24 → group delay 70.17 pts; removed by integer circular shift (70 pts). *Note:* nmrglue's fractional (`truncate=False`) removal injected a ~58° phase **step at the carrier** – that's an artefact, so I avoided it |
| window / FT | exponential, LB = 0.5 Hz; zero-fill to 128 k; complex FT; reverse |
| phase | fitted complex Lorentzians to 7 isolated multiplets → line phases are perfectly linear in δ: φ(δ) = 5.55 − 3.951·δ (°), residuals < 1°. Applied that ramp (≈ p0 −23°, p1 −55° across the sweep). Residual p1 ≈ the expected 0.17-pt group delay |
| baseline | flat-region interpolation + smoothing (no signal clipping); residual offset < 0.5 % of noise |
| referencing | DSS methyl singlet set to 0.000 ppm (checks out: HOD lands at 4.80, DSS CH2's at 0.63/1.76/2.91) |

**Spectrum:** `spectrum.png` (full spectrum + 4 zoom panels, integrated regions shaded).

## Peaks

Multiplicities/J's from constrained Lorentzian multiplet fits (rms residual 1–5 % of peak height); integrals from trapezoidal area over the shaded ranges, normalised so the 7 signals sum to 8 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (Σ = 8 H) | nominal H |
|---|---|---|---|---|---|---|
| 1 | 7.741 | 7.695–7.790 | d | 7.95 | 0.99 | 1 |
| 2 | 7.496 | 7.435–7.555 | d | 8.16 | 0.73 | 1 |
| 3 | 7.246 / 7.236 | 7.190–7.280 | m = overlapped s + t | 7.53 (t) | 1.66 | 2 |
| 4 | 7.157 | 7.115–7.190 | t | 7.49 | 1.05 | 1 |
| 5 | 4.331 | 4.255–4.410 | dd | 7.66, 4.26 | 0.90 | 1 |
| 6 | 3.252 | 3.165–3.325 | dd | 14.88, 4.28 | 1.34 | 1 |
| 7 | 3.061 | 2.965–3.145 | dd | 14.88, 7.67 | 1.34 | 1 |

Notes:
- **Region 3** deconvolutes into a singlet at 7.246 (≈0.6 H) on top of a triplet at 7.236 (J 7.53, ≈1.1 H) — they overlap, so I report them as one 2 H region.
- Peaks 6/7 are the two halves of a geminal AB pair (J 14.9 Hz); their 0.73:1.00 inner/outer line asymmetry is the expected ABX roofing (J/Δν = 0.16), and their J's (4.3, 7.7) match the 4.26/7.66 of the 4.331 dd — i.e. an X–CH(α)–CH2(β) spin system with 5 indole-type aromatic H: the spectrum is that of **tryptophan** (low-pH form, α at 4.33).
- **Integrals are only semi-quantitative**: TR = D1 + AQ = 3.3 s with 1 s presaturation, so slowly relaxing protons are partly saturated (hence 0.73 for H-7 and 0.90 for the α-H, which also sits only 235 Hz from the presat frequency). Peak areas from lineshape fitting give the same ratios, so this is a relaxation/saturation effect, not a phasing/baseline one.
- Excluded from the table: residual HOD 4.80 (presaturated), DSS reference 0.000 (9 H), 0.63/1.76/2.91 (DSS CH2's, ≈0.03 H each), trace impurity 7.32 (≈0.04 H).

```json
{"peaks": [{"shift": 7.741, "range": [7.695, 7.790], "mult": "d", "J": [7.95], "integral": 0.99}, {"shift": 7.496, "range": [7.435, 7.555], "mult": "d", "J": [8.16], "integral": 0.73}, {"shift": 7.241, "range": [7.190, 7.280], "mult": "m", "J": [7.53], "integral": 1.66}, {"shift": 7.157, "range": [7.115, 7.190], "mult": "t", "J": [7.49], "integral": 1.05}, {"shift": 4.331, "range": [4.255, 4.410], "mult": "dd", "J": [7.66, 4.26], "integral": 0.90}, {"shift": 3.252, "range": [3.165, 3.325], "mult": "dd", "J": [14.88, 4.28], "integral": 1.34}, {"shift": 3.061, "range": [2.965, 3.145], "mult": "dd", "J": [14.88, 7.67], "integral": 1.34}]}
```