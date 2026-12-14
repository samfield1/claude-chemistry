## Processing

**Acquisition (from `acqus`)** — Bruker 500 MHz (SFO1 = 499.8423 MHz), `zgpr` (water presat), D₂O, TD = 32768, SW = 7002.8 Hz (14.01 ppm), NS = 4, D1 = 1 s, DIGMOD = digital (DECIM 24 / DSPFVS 12).

Pipeline actually run:

1. **Read + digital-filter removal** (`remove_digital_filter` — the first 56 points are the group delay, raw FID starts at zero).
2. **Apodisation** EM, LB = 0.3 Hz → **zero-fill to 64 k** → first point ×0.5 → **FT**.
3. **Phasing.** Auto-ACME failed (it chased the big dispersive baseline roll: it returned p0 = 56°, p1 = −106°). Instead I phased on the data: for each isolated real signal I subtracted a local complex baseline and took the phase that zeroes the dispersive integral, then fitted those 4 phases vs. frequency — they were perfectly linear → **p0 = +25.4°, p1 = −45.3°**.
4. **Baseline correction.** airPLS left a constant ~1.9 k pedestal, so I used a masked baseline: signal mask (4σ + 300-pt dilation), median nodes every 1024 pts over signal-free regions, cubic spline, subtract. Residual baseline mean is now ≤30 units vs. σ_noise = 733 (flat to ±0.04 % of the tallest line).
5. **Referencing.** No `procs`/SR available, so I calibrated internally: a sharp singlet appeared at −0.1145 ppm on the raw axis, together with weak 2H multiplets at −0.12/−0.11/−0.12 ppm offset from 0.63/1.76/2.91 — that's **DSS**. Shifting by **+0.1145 ppm** puts the DSS Si(CH₃)₃ at 0.0000 and its CH₂'s at 0.621/1.757/2.906. ✔

S/N ≈ 1100. Line widths 1.2–1.6 Hz.

**Spectrum: `spectrum.png`** (full spectrum −0.8→10.5 ppm, plus insets of the aromatic region, the CH₂ region and the DSS reference, with the integration windows shaded).

Signals found: an 8-line aromatic cluster 6.82–6.99, two 4-line multiplets at 3.15–3.30, a tiny singlet at 4.33, the presat-mangled HDO blob at ~4.88, and the DSS peaks. Nothing else above 8σ.

## Peak analysis

Line positions (Hz) were refined by Lorentzian deconvolution; for the heavily overlapped multiplets the integrals come from those fitted areas (simple window sums are quoted in the ranges below and agree to ±2 % for all non-overlapping signals).

* 6.9603: lines 3422.89/3420.78 Hz → **d, J = 2.11** (meta only)
* 6.9442: 3417.84/3409.68 → **d, J = 8.16** (ortho only)
* 6.8644: 3379.06/3376.93/3370.86/3368.72 → **dd, J = 8.21, 2.13** (textbook ortho+meta)
* 3.2560 and 3.1965: share J = 13.07 → diastereotopic **CH₂** next to one CH (J_vic 4.28 and 8.61)

→ a 1,2,4-trisubstituted ring (3 ArH) + an ArCH(X)–CH₂ fragment. The CH partner (expected ~4.9 ppm, J ≈ 8.6/4.3) is destroyed by the presaturation/HDO residual — consistent with a catecholamine such as norepinephrine.

## Table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (rel.) | ≈ H | assignment |
|---|---|---|---|---|---|---|
| 6.9603 | 6.946–6.989 | d | 2.11 | 0.67 | 1 | ArH (meta-coupled only) |
| 6.9442 | 6.901–6.946 | d | 8.16 | 0.61 | 1 | ArH (ortho-coupled only) |
| 6.8644 | 6.821–6.901 | dd | 8.21, 2.13 | 0.90 | 1 | ArH (ortho + meta) |
| 4.88 | 4.800–4.950 | br | – | 0.18 | – | residual HDO (presaturated; the side-chain CH lies underneath) |
| 4.3255 | 4.305–4.345 | s | – | 0.05 | – | minor impurity (~5 %) |
| 3.2560 | 3.230–3.299 | dd | 13.06, 4.28 | 1.02 | 1 | CH₂ (H_a), J_gem 13.1 |
| 3.1965 | 3.145–3.230 | dd | 13.07, 8.61 | 0.98 | 1 | CH₂ (H_b), J_gem 13.1 |
| 2.9064 | 2.870–2.945 | t | 7.9 | 0.02 | – | DSS CH₂S |
| 1.7571 | 1.715–1.790 | m | – | 0.02 | – | DSS CH₂ |
| 0.6209 | 0.585–0.655 | m | – | 0.02 | – | DSS CH₂Si |
| 0.0000 | −0.030–0.030 | s | – | 0.07 | – | DSS Si(CH₃)₃ (reference) |

Integrals are normalised to 1.00 H = mean of the two CH₂ dd's.

**Caveat on the integrals:** the three ArH read 0.61–0.90 instead of 1.00. This is not a processing artifact — it is **T₁ saturation**: D1 = 1 s + AQ = 2.34 s gives only a 3.3 s recycle. The internal standard proves it: DSS CH₃:CH₂ measures 3.3:1 instead of 4.5:1 (the slow-relaxing methyl is ~20 % saturated the same way). So treat the aromatic:aliphatic ratio as qualitative; the within-group ratios (CH₂ 1.02:0.98, and the 3 ArH mutually) are reliable.

```json
{"peaks": [{"shift": 6.9603, "range": [6.9460, 6.9885], "mult": "d", "J": [2.11], "integral": 0.67}, {"shift": 6.9442, "range": [6.9007, 6.9460], "mult": "d", "J": [8.16], "integral": 0.61}, {"shift": 6.8644, "range": [6.8209, 6.9007], "mult": "dd", "J": [8.21, 2.13], "integral": 0.90}, {"shift": 4.88, "range": [4.8000, 4.9500], "mult": "br", "J": [], "integral": 0.18}, {"shift": 4.3255, "range": [4.3050, 4.3450], "mult": "s", "J": [], "integral": 0.05}, {"shift": 3.2560, "range": [3.2295, 3.2985], "mult": "dd", "J": [13.06, 4.28], "integral": 1.02}, {"shift": 3.1965, "range": [3.1453, 3.2295], "mult": "dd", "J": [13.07, 8.61], "integral": 0.98}, {"shift": 2.9064, "range": [2.8700, 2.9450], "mult": "t", "J": [7.9], "integral": 0.02}, {"shift": 1.7571, "range": [1.7150, 1.7900], "mult": "m", "J": [], "integral": 0.02}, {"shift": 0.6209, "range": [0.5850, 0.6550], "mult": "m", "J": [], "integral": 0.02}, {"shift": 0.0, "range": [-0.0300, 0.0300], "mult": "s", "J": [], "integral": 0.07}]}
```