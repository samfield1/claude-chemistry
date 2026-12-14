## Processing

| step | what I did |
|---|---|
| read | `ng.bruker.read` – TD 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), SFO1 = 400.1319 MHz, `zg`, NS = 1, DQD (DECIM 32 / DSPFVS 12) |
| digital filter | `remove_digital_filter` (group delay) – FID is fully decayed by ~1.7 s of the 3.39 s AQ, so no truncation |
| window / ZF / FT | EM, LB = 0.3 Hz → zero‑fill to 64 k → FT → `rev` (Bruker convention) |
| phase | ACME autophase failed (the 7.2 × 10⁶ HDO line dominates the criterion). Instead I fitted a local phase to every isolated line (minimum negative lobe + flat local baseline) and least‑squares fitted the result, which was nicely linear: **φ(ppm) = −69.2° + 3.87°·ppm** (p0 ≈ −51° at the carrier, p1 ≈ +46° across SW). Residual negative lobe next to the biggest peak is now −0.4 % |
| baseline | `proc_bl.baseline_corrector` (wd 30); baseline noise σ ≈ 340 (peak‑free 9–11 ppm) |
| referencing | carrier‑based (O1 = 1880.6 Hz = 4.700 ppm); no `SR` in acqus and no `pdata`, so this relies on BF1. HDO lands at 4.70 ppm, which is sensible. If you prefer to call the tiny −0.120 ppm line a Si reference, add +0.12 ppm to everything |

**Spectrum: `spectrum.png`** – top = full scale (HDO at 4.70 ppm, 7.2 M), middle = ×33 zoom with the integrated regions shaded, bottom row = the six multiplet insets.

Peak picking at >5σ over the whole 12 ppm window finds **nothing else** (max elsewhere = 2.5σ). The two weak lines at 2.511/2.185 ppm (±65 Hz, 0.25 % each) are the ¹³C satellites of the 2.349 singlet (¹J_CH ≈ 130 Hz → confirms it is a CH₃).

## Table (integrals normalised to the 6.434 ppm line = 1 H)

| # | δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 7.459 | 7.40 – 7.52 | s (br, FWHM 2.8 Hz vs 2.2 Hz for a true singlet → unresolved long‑range coupling ≈ 1 Hz) | – | 0.99 |
| 2 | 6.434 | 6.38 – 6.49 | d | 1.8 | 1.00 |
| 3 | 5.124 | 5.08 – 5.17 | d (A of AB) | 13.3 | 1.00 |
| 4 | 4.934 | 4.89 – 4.98 | d (B of AB) | 13.2 | 0.96 |
| 5 | 2.349 | 2.28 – 2.42 | s (3 H, CH₃) | – | 3.10 |
| 6 | −0.120 | −0.145 – −0.095 | s (trace impurity, 1.7 Hz wide) | – | 0.03 |
| – | 4.701 | 4.45 – 4.87 | solvent HDO (≈50 H equiv.) – not integrated | – | – |

Notes
- Lines 3/4 are one **AB quartet** (lines at 2056.76, 2043.47, 1980.69, 1967.49 Hz; inner/outer intensity 1.39 vs theory 1.42). ²J_AB = 13.2 Hz, Δν = 74.9 Hz → second‑order‑corrected shifts 5.122 / 4.935 ppm (vs. observed doublet centres 5.124 / 4.934). The 5.12 proton's lines are ~1.5 Hz broader than the 4.93 ones, i.e. it carries the extra ~1.8 Hz long‑range coupling seen on the 6.434 doublet.
- Total of the solute signals = 7 H (3 + 2 + 1 + 1).

```json
{"peaks": [{"shift": 7.459, "range": [7.40, 7.52], "mult": "s", "J": [], "integral": 0.99}, {"shift": 6.434, "range": [6.38, 6.49], "mult": "d", "J": [1.8], "integral": 1.00}, {"shift": 5.124, "range": [5.08, 5.17], "mult": "d", "J": [13.3], "integral": 1.00}, {"shift": 4.934, "range": [4.89, 4.98], "mult": "d", "J": [13.2], "integral": 0.96}, {"shift": 2.349, "range": [2.28, 2.42], "mult": "s", "J": [], "integral": 3.10}, {"shift": -0.120, "range": [-0.145, -0.095], "mult": "s", "J": [], "integral": 0.03}]}
```