**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210326/spectrum.png`
(processed document: same folder, `processed.mnova`)

Processing done in MestReNova: Advised Processing (apodization/FT/zero-fill), automatic phase (ph0 0.5, ph1 3.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, DMSO-d6.

**Referencing check:** a sharp singlet with S/N 366 sits at 0.000 ppm after solvent referencing — that is TMS, and it agrees with the DMSO line to within 0.007 ppm. The axis was shifted +0.007 ppm to put TMS exactly at 0; residual DMSO then reads 2.507. No further correction needed.

**Integrals** are Mnova's relative values scaled so the 0.60 ppm methyl singlet = 3.00 H. On that scale almost every line lands within 0.1 H of an integer, which is a good sign the baseline is right.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) | note |
|---|---|---|---|---|---|
| 7.21 | 7.27–7.13 | br s | – | 1.0 | broad hump; Mnova's "t, 4.6" is a GSD artifact |
| 4.39 | 4.46–4.32 | br d | ~4.4 | 0.7 | exchangeable OH |
| 4.17 | 4.24–4.10 | br d | ~4.2 | 0.9 | exchangeable OH |
| 3.62 | 3.67–3.57 | m (narrow, W½ ≈ 9 Hz) | – | 1.0 | equatorial CH–O |
| 3.34 | 3.37–3.32 | d | 4.6 | 2.0 | sits on the water shoulder — integral unreliable |
| 3.18 | 3.23–3.11 | tt | 10.7, 4.3 | 1.0 | axial CH–O |
| 2.16 | 2.27–2.09 | m | – | 2.0 | |
| 2.00 | 2.05–1.95 | ddd | 14.1, 10.0, 6.3 | 1.0 | |
| 1.91 | 1.95–1.86 | dt | 12.6, 3.4 | 1.0 | |
| 1.72 | 1.86–1.60 | m | – | 6.0 | |
| 1.39 | 1.52–1.28 | m | – | 7.0 | |
| 1.11 | 1.28–0.92 | m | – | 8.1 | contains a CH3 doublet (~0.90) |
| 0.87 | 0.92–0.78 | m | – | 7.0 | two overlapping CH3 + CH |
| 0.60 | 0.65–0.53 | s | – | 3.0 | reference for the scaling |

Removed from the compound list (not sample signals):
- 2.507, "m", 0.6 H — residual DMSO-d6 (CHD2 quintet, J ≈ 1.9 Hz).
- 3.41, 3.45–3.37, 6.4 H — HDO. A narrow 0.08 ppm window carrying 6 H is water, not a CH; the adjacent 3.34 d is on its flank, so treat both that integral and the 3.34 one as soft.

Compound protons excluding water and DMSO sum to ≈ 42 H.

**What the fingerprint says** (inference, not verified against a reference spectrum): an angular methyl singlet at 0.60, two further methyls near 0.85–0.90 (one a doublet), two exchangeable OH doublets at 4.39/4.17, one axial CH–O as a tt (J = 10.7, 4.3) at 3.18 and one narrow equatorial CH–O at 3.62, with ~25 H of unresolved ring envelope between 0.9 and 2.3 — that is a 3,7-dihydroxy C24 bile acid (chenodeoxycholic acid pattern) in DMSO-d6. The absence of a line near 3.78 argues against a 12-hydroxy isomer (deoxycholic/cholic). The 7.21 ppm 1 H hump does not fit that structure; it is most likely an impurity or a broad exchangeable resonance. The COOH is not observed, as expected in a wet DMSO sample. Give me the intended structure and I can rescale the integrals to its H count and assign the envelope.

```json
{"peaks": [{"shift": 7.21, "range": [7.13, 7.27], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 4.39, "range": [4.32, 4.46], "mult": "br d", "J": [4.4], "integral": 0.7}, {"shift": 4.17, "range": [4.10, 4.24], "mult": "br d", "J": [4.2], "integral": 0.9}, {"shift": 3.62, "range": [3.57, 3.67], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.34, "range": [3.32, 3.37], "mult": "d", "J": [4.6], "integral": 2.0}, {"shift": 3.18, "range": [3.11, 3.23], "mult": "tt", "J": [10.7, 4.3], "integral": 1.0}, {"shift": 2.16, "range": [2.09, 2.27], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.00, "range": [1.95, 2.05], "mult": "ddd", "J": [14.1, 10.0, 6.3], "integral": 1.0}, {"shift": 1.91, "range": [1.86, 1.95], "mult": "dt", "J": [12.6, 3.4], "integral": 1.0}, {"shift": 1.72, "range": [1.60, 1.86], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.39, "range": [1.28, 1.52], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.11, "range": [0.92, 1.28], "mult": "m", "J": [], "integral": 8.1}, {"shift": 0.87, "range": [0.78, 0.92], "mult": "m", "J": [], "integral": 7.0}, {"shift": 0.60, "range": [0.53, 0.65], "mult": "s", "J": [], "integral": 3.0}]}
```