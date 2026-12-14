## Processing

**Acquisition (from `acqus`):** 500 MHz (SFO1 499.8423), D₂O, `zgpr` (water presaturation at O1 = 4.81 ppm), SW = 14.01 ppm (7002.8 Hz), TD = 32768 (16384 complex), NS = 4, AQ = 2.34 s, D1 = 1 s.

**Pipeline**
1. **Read + digital filter**: Bruker DECIM 24 / DSPFVS 12 → GRPDLY = 70.17 pts removed (`nmrglue.bruker.remove_digital_filter`), then DC offset correction from the last 10 % of the FID.
2. **Apodize / zero-fill / FT**: 0.3 Hz exponential (lines are 1.1 Hz wide, so almost no broadening), zero-fill to 128 k, first point × 0.5, complex FT.
3. **Phase**: ACME autophase was biased by the huge aromatic multiplet, so I fitted the phase from the lineshape symmetry of four anchors (DSS singlet, CH₂, CH, aromatic envelope). The required phase was **exactly linear in frequency** (slope ≈ −60°, i.e. the leftover fractional group delay of 0.17 pt): **p0 = +50.1°, p1 = −57.4°**. After correction all four anchors phase to 0.0 ± 0.2°.
4. **Baseline**: arPLS (asymmetric reweighted penalized least squares, λ = 1e11) on the real part — flat to ±0.1 % of the noise outside the peaks.
5. **Referencing**: internal **DSS → (CH₃)₃Si = 0.000 ppm** (SR = +0.108 ppm). Check: the other DSS signals land at 0.620 / 1.755 / 2.900 ppm (lit. 0.63/1.76/2.91) ✓. Noise σ = 7.4e2, DSS singlet FWHM = **1.07 Hz**.

**Spectrum:** `spectrum_bmse000307_1H.png` (full view −0.6→8.6 ppm + three zooms with the integral regions shaded).
It contains: a dense second-order 5H phenyl multiplet at 7.41–7.50, a clean 4-line dd at 5.018, the presaturation-notched HDO residual at ~4.6–4.8, two 4-line dd's at 3.315/3.233, and the four DSS reference signals (0.00, 0.62, 1.76, 2.90).

**Spin-system check:** the three multiplets at 5.018 / 3.315 / 3.233 are one **ABX** system (Ph–CH(X)–CH₂–). A 3-spin density-matrix simulation reproduces all 12 line positions to **0.005 Hz rms** and the characteristic ABX intensity skew (0.18/0.19/0.34/0.33 within each CH₂ quartet) with δ 5.018/3.315/3.233 and J = 13.13, 8.99, 3.81 Hz.

## Peak table

Integrals normalized to the two CH₂ protons = 1.00 each.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.46 (env. 7.41–7.50) | 7.26–7.53 | m (2nd-order) | – | 3.48 | 5 × ArH (mono-subst. phenyl) |
| 5.018 | 4.96–5.05 | dd | 9.0, 3.8 | 0.56 | CH (X of ABX) |
| 4.70 | 4.57–4.80 | br (presat-distorted) | – | 0.21 | residual HDO — artifact |
| 3.315 | 3.277–3.355 | dd | 13.1, 3.8 | 0.99 | CH₂ (A) |
| 3.233 | 3.185–3.277 | dd | 13.1, 9.0 | 1.01 | CH₂ (B) |
| 2.900 | 2.86–2.95 | t | 7.96 | 0.013 | DSS CH₂SO₃ (ref.) |
| 1.755 | 1.71–1.81 | m | – | 0.013 | DSS CH₂ (ref.) |
| 0.620 | 0.56–0.68 | m | – | 0.012 | DSS CH₂ (ref.) |
| 0.000 | −0.05–0.05 | s | – | 0.046 | DSS (CH₃)₃Si (ref.) |

**Notes / caveats**
- Integrals are *not* T1-corrected: the recycle time is only ~3.3 s (D1 1 s + AQ 2.3 s). That is why the 5H aromatic envelope reads 3.48 instead of 5.00 (0.70/H) and why the DSS Si(CH₃)₃ reads 0.046 for 9H while its own CH₂'s read 0.013 for 2H. Relative to each other, CH₂-a : CH₂-b = 0.99 : 1.01 (ideal 1:1), so the fast-relaxing protons integrate correctly.
- The CH at 5.018 (0.56 H) is additionally attenuated by presaturation spillover — it sits only ~105 Hz from the saturation frequency.
- The HDO row is given for completeness only; its "integral" is meaningless (presat hole + dispersive residual, with negative lobes).
- Trace impurities (≤0.01 H each, 10–15σ) at 3.09, 3.45 and 3.52 ppm were left out of the table.

```json
{"peaks": [{"shift": 7.46, "range": [7.26, 7.53], "mult": "m", "J": [], "integral": 3.48}, {"shift": 5.018, "range": [4.96, 5.05], "mult": "dd", "J": [9.0, 3.8], "integral": 0.56}, {"shift": 4.70, "range": [4.57, 4.80], "mult": "br", "J": [], "integral": 0.21}, {"shift": 3.315, "range": [3.277, 3.355], "mult": "dd", "J": [13.1, 3.8], "integral": 0.99}, {"shift": 3.233, "range": [3.185, 3.277], "mult": "dd", "J": [13.1, 9.0], "integral": 1.01}, {"shift": 2.900, "range": [2.86, 2.95], "mult": "t", "J": [7.96], "integral": 0.013}, {"shift": 1.755, "range": [1.71, 1.81], "mult": "m", "J": [], "integral": 0.013}, {"shift": 0.620, "range": [0.56, 0.68], "mult": "m", "J": [], "integral": 0.012}, {"shift": 0.000, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.046}]}
```