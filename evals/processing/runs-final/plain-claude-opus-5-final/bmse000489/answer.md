## Processing

**Acquisition** (from `acqus`): 499.84 MHz ¹H, D₂O, `zgpr` (water presat at 4.70 ppm), TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), NS = 4, 300 K.

**Steps applied**
1. **Digital-filter / group delay**: removed with the *exact* (non-truncated) group delay, 70.167 pts. Using the default truncated value left a ~60–360° residual first-order phase that made the spectrum impossible to phase properly — this was the main gotcha.
2. **Apodisation / FT**: 0.3 Hz exponential, zero-fill to 64 k (0.107 Hz/pt), FT, reverse.
3. **Baseline (pass 1, complex)**: the raw spectrum sits on a huge smooth artefact from the presaturation/filter (up to ~8 % of the tallest line, 20–200× noise, rising at both edges). A Whittaker-smoothed complex baseline was fitted through automatically detected signal-free points and subtracted **before** phasing — otherwise every autophase routine is dominated by the hump.
4. **Phasing**: PH0 = +62.6°, PH1 = −116.6°. Determined from the three phase-anchors that are genuinely isolated (the 7.27 singlet, the 0 ppm reference, and the integrated 0.5–2.6 ppm block), iterated to convergence; residual phase error on the isolated lines is < 4°.
5. **Baseline (pass 2)**: re-fit on the phased real part. Residual baseline in the signal-free gaps is now ≲ ±0.5 % of the tallest peak.
6. **Referencing**: internal DSS/TMS singlet (fitted at 0.0419 ppm raw, FWHM 1.6 Hz) set to 0.000 ppm. Water then falls at 4.66 ppm = the presaturation frequency ✓.
7. S/N (tallest line) ≈ 22 800; linewidths 2.5–2.8 Hz for the sharp methyl singlets.

**Spectrum:** `spectrum.png` — full view, an expansion of the 0.6–2.6 ppm envelope with the integration regions shaded and labelled, plus zooms on the methyl region and the 2.0–2.45 ppm region.

A couple of things worth knowing before you read the table:
- There is **no** signal at all between 2.55 and 7.2 ppm (nothing above ~12σ), and nothing below 0 except the reference. So no O–CH or N–CH protons.
- The pattern — two sharp 3H **singlets** at 0.676 and 1.006, a pair of **methyl doublets 2.2 Hz apart** at 0.865/0.861 (J = 6.6, i.e. an isopropyl), a third methyl doublet at 0.904, a dense CH₂ envelope 1.0–1.9 and CH₂–C=O multiplets at 2.0–2.4 — is textbook **cholestane-type steroid skeleton** (18-/19-CH₃ singlets, 26-/27-CH₃ isopropyl, 21-CH₃ doublet) with a 3-keto group. Take that as an observation, not an assignment.
- Below 1.0 ppm the multiplets are resolved; **between ~1.0 and 2.5 ppm it is a continuum**, so the rows there are integration *bins* bounded by valleys, not individual spin systems. Multiplicity = "m" and no J is extractable there.

## Peak table

Integrals normalised to the clean, isolated 0.676 singlet = 3.00 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---------|-------------|------|--------|--------------|
| 1 | 7.266 | 7.253 – 7.281 | s | – | 0.15 |
| 2 | **0.676** | 0.645 – 0.693 | s | – | **3.00** |
| 3 | 0.724 | 0.693 – 0.768 | m | – | 1.32 |
| 4 | **0.865 + 0.861** | 0.843 – 0.886 | d + d (overlapping, Δδ = 2.2 Hz) | 6.62, 6.58 | **6.26** |
| 5 | **0.904** | 0.886 – 0.935 | d (+ overlapping m) | 6.54 | 4.60 |
| 6 | 0.974 | 0.935 – 1.000 | m | – | 1.57 |
| 7 | **1.006** | 1.000 – 1.025 | s (on a broad m) | – | 4.23 |
| 8 | 1.044 | 1.025 – 1.068 | m | – | 1.73 |
| 9 | 1.127 | 1.068 – 1.202 | m | – | 7.06 |
| 10 | 1.252 | 1.202 – 1.299 | m | – | 2.02 |
| 11 | 1.362 | 1.299 – 1.476 | m | – | 10.35 |
| 12 | 1.549 | 1.476 – 1.665 | m | – | 6.18 |
| 13 | 1.706 | 1.665 – 1.778 | m | – | 1.80 |
| 14 | 1.830 | 1.778 – 1.965 | m | – | 1.35 |
| 15 | 2.037 | 1.965 – 2.145 | m | – | 3.35 |
| 16 | 2.235 | 2.227 – 2.256 | s (FWHM 2.7 Hz) | – | 0.13 |
| 17 | 2.291 | 2.256 – 2.339 | m | – | 1.71 |
| 18 | 2.391 | 2.339 – 2.535 | m | – | 1.39 |
| | 0.000 | −0.06 – 0.06 | s | – | *(DSS/TMS ref, 9H, excluded)* |
| | 4.66 | – | br | – | *(presaturated HOD, excluded)* |

Total analyte integral ≈ 58 H.

**Caveats on the numbers:** rows 4, 5 and 7 are inflated because the resolved methyl multiplets sit on the foot of the 1.0–1.9 ppm envelope (row 4 should be exactly 6 H for two methyl doublets, and the 1.006 singlet exactly 3 H — the excess ≈ 1.2 H in each is underlying CH/CH₂). Varying the baseline stiffness over four orders of magnitude changes the 0.5–2.6 ppm total by ±3 %, so treat the crowded-region integrals as ±5–10 %. Rows 1 and 16 are sharp, low-level singlets that are most likely trace impurities rather than part of the main compound.

```json
{"peaks": [
  {"shift": 7.266, "range": [7.253, 7.281], "mult": "s", "J": [], "integral": 0.15},
  {"shift": 0.676, "range": [0.645, 0.693], "mult": "s", "J": [], "integral": 3.00},
  {"shift": 0.724, "range": [0.693, 0.768], "mult": "m", "J": [], "integral": 1.32},
  {"shift": 0.863, "range": [0.843, 0.886], "mult": "d+d", "J": [6.62, 6.58], "integral": 6.26},
  {"shift": 0.904, "range": [0.886, 0.935], "mult": "d", "J": [6.54], "integral": 4.60},
  {"shift": 0.974, "range": [0.935, 1.000], "mult": "m", "J": [], "integral": 1.57},
  {"shift": 1.006, "range": [1.000, 1.025], "mult": "s", "J": [], "integral": 4.23},
  {"shift": 1.044, "range": [1.025, 1.068], "mult": "m", "J": [], "integral": 1.73},
  {"shift": 1.127, "range": [1.068, 1.202], "mult": "m", "J": [], "integral": 7.06},
  {"shift": 1.252, "range": [1.202, 1.299], "mult": "m", "J": [], "integral": 2.02},
  {"shift": 1.362, "range": [1.299, 1.476], "mult": "m", "J": [], "integral": 10.35},
  {"shift": 1.549, "range": [1.476, 1.665], "mult": "m", "J": [], "integral": 6.18},
  {"shift": 1.706, "range": [1.665, 1.778], "mult": "m", "J": [], "integral": 1.80},
  {"shift": 1.830, "range": [1.778, 1.965], "mult": "m", "J": [], "integral": 1.35},
  {"shift": 2.037, "range": [1.965, 2.145], "mult": "m", "J": [], "integral": 3.35},
  {"shift": 2.235, "range": [2.227, 2.256], "mult": "s", "J": [], "integral": 0.13},
  {"shift": 2.291, "range": [2.256, 2.339], "mult": "m", "J": [], "integral": 1.71},
  {"shift": 2.391, "range": [2.339, 2.535], "mult": "m", "J": [], "integral": 1.39}
]}
```