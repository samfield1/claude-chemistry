## Processing

**Read:** Bruker `fid`, TD = 32768 (16384 complex), SW = 4807.69 Hz (12.015 ppm), SFO1 = 400.13188 MHz, O1 = 1880.6 Hz (carrier = 4.70 ppm), D₂O, 306 K, `zg`, NS = 1, DIGMOD = digital (DECIM 32 / DSPFVS 12).

| step | what I did |
|---|---|
| digital filter | `remove_digital_filter` (74-pt group delay removed) → 16310 pts |
| apodization | exponential, LB = 0.5 Hz (FID decays into noise by ~1.5 s, so no truncation/sinc wiggles) |
| zero-fill | to 128 k → 0.037 Hz/pt |
| FT | complex FT + reverse |
| phase | PH0 = −21.1°, PH1 = −48.3°. Entropy-minimisation was unstable (the HOD line is ~10⁵× the analyte lines), so I measured the complex phase at the tops of three well-separated lines (7.4875, 4.7011, 2.3382) → perfectly linear in ppm (−4.0 °/ppm); residual phase at those lines after correction < 0.6° |
| baseline | robust (iteratively reweighted) 7th-order polynomial fitted to signal-free points, peaks + water region (4.2–5.4) masked. Residual noise σ = 118 (peak heights 5×10³–5×10⁵) |
| reference | carrier-based; HOD lands at 4.701 ppm, consistent with 306 K — no extra shift applied |

Figures written to the work dir: **`spectrum.png`** (full spectrum + region zooms + single-line zooms) and **`integrals.png`** (shaded integration regions with values).

## What the spectrum looks like

Four strong lines — **all singlets**, linewidths 1.7–2.0 Hz (0.5 Hz of that is the LB), no resolved splittings anywhere — in a clean **1 : 2 : 2 : 3** ratio (8 H): 7.4875, 4.5806, 4.1783, 2.3382. Plus a huge residual HOD line at 4.701 ppm (≈69 H-equivalents, wings from 4.3–5.3 ppm; excluded from the table).

Small lines, assigned before integrating:
- **¹³C satellites** (0.3–0.8 % of the parent, spacing = ¹J_CH): 3.9952 + 4.3595(buried, seen at 4.397) → ¹J = 145 Hz for the 4.18 CH₂; 4.7618(under water) + 4.3994 → 4.58 CH₂; **2.4986 + 2.1744**, ¹J = 127 Hz → the 2.34 CH₃. Not analyte peaks.
- **A genuine minor component (~10 %)**: 7.3370, 4.6598, 4.1383, 2.3059, 2.1932 (10–29 % of 1 H — far too intense for satellites). Reported, flagged.

Integrals are from Lorentzian + local-baseline fits (areas = A, analytically exact for 2 Hz lines) cross-checked against trapezoidal integration of the shaded regions; the two agree to <3 % except for 4.6598, which sits on the HOD wing (±0.05 uncertainty). Normalised to the aromatic H = 1.00.

## Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|---|
| 1 | 7.4875 | 7.468 – 7.507 | s | – | 1.00 | 1 H, aromatic/heteroaromatic CH (line 1.9 Hz, slightly broad → unresolved long-range J < 0.5 Hz) |
| 2 | 7.3370 | 7.318 – 7.357 | s | – | 0.11 | minor component |
| 3 | 4.6598 | 4.647 – 4.672 | s | – | 0.22 | minor component (on HOD wing, ±0.05) |
| 4 | 4.5806 | 4.561 – 4.600 | s | – | 1.97 | 2 H, O–CH₂ |
| 5 | 4.1783 | 4.159 – 4.198 | s | – | 1.92 | 2 H, X–CH₂ |
| 6 | 4.1383 | 4.120 – 4.157 | s | – | 0.17 | minor component |
| 7 | 2.3382 | 2.3205 – 2.3580 | s | – | 2.89 | 3 H, CH₃ (¹J_CH 127 Hz) |
| 8 | 2.3059 | 2.2905 – 2.3195 | s | – | 0.25 | minor component (shoulder of #7) |
| 9 | 2.1932 | 2.174 – 2.213 | s | – | 0.29 | minor component |
| 10 | −0.1214 | −0.141 – −0.102 | s | – | 0.03 | trace (silicone/reference-type impurity) |

Excluded: HOD 4.701 ppm (solvent, ≈69 H) and the ¹³C satellites at 2.4986 / 2.1744 / 3.9952 / 4.397.

So the analyte is an 8-H, all-singlet compound: 1 aromatic H, two isolated CH₂ groups (4.58, 4.18) and one CH₃ (2.34) — i.e. a fully substituted heteroaromatic ring bearing two CH₂–X groups and a methyl (pyridoxine/pyridoxamine-like pattern). No J values can be quoted because nothing is split.

```json
{"peaks": [{"shift": 7.4875, "range": [7.468, 7.507], "mult": "s", "J": [], "integral": 1.00}, {"shift": 7.3370, "range": [7.318, 7.357], "mult": "s", "J": [], "integral": 0.11}, {"shift": 4.6598, "range": [4.647, 4.672], "mult": "s", "J": [], "integral": 0.22}, {"shift": 4.5806, "range": [4.561, 4.600], "mult": "s", "J": [], "integral": 1.97}, {"shift": 4.1783, "range": [4.159, 4.198], "mult": "s", "J": [], "integral": 1.92}, {"shift": 4.1383, "range": [4.120, 4.157], "mult": "s", "J": [], "integral": 0.17}, {"shift": 2.3382, "range": [2.3205, 2.3580], "mult": "s", "J": [], "integral": 2.89}, {"shift": 2.3059, "range": [2.2905, 2.3195], "mult": "s", "J": [], "integral": 0.25}, {"shift": 2.1932, "range": [2.174, 2.213], "mult": "s", "J": [], "integral": 0.29}, {"shift": -0.1214, "range": [-0.141, -0.102], "mult": "s", "J": [], "integral": 0.03}]}
```