## Processing

**Acquisition (from `acqus`)** — 500 MHz (SFO1 = 499.84235 MHz), `zgpr` (water presat), D₂O, 300 K, TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), AQ = 2.34 s, D1 = 1 s, NS = 4, DSPFVS 12 / DECIM 24.

**Pipeline**
1. **Digital filter** – group delay = 70.167 pts. Rather than chopping the leading points (which rolls the baseline), I FT'd the full FID and removed the delay as a frequency‑domain phase ramp (−360 × 70.167° of first‑order phase).
2. **Apodisation / FT** – exponential LB = 0.3 Hz, zero‑fill 16 k → 64 k complex, FT, reverse (Bruker sense).
3. **Phasing** – residual phase obtained from locally‑baselined complex region integrals of 8 isolated multiplets, fitted linearly vs frequency → **PH0 = +70.5°, PH1 = −50.4°** (residuals ≤ 5° across the whole sweep; ACME auto‑phase gave the same answer to ~3°).
4. **Baseline** – cubic spline (knots ≈ 0.35 ppm) fitted only through signal‑free points. Residual baseline is < 0.1 % of the tallest peak in every peak‑free window (noise σ ≈ 1.6 × 10³ vs tallest peak 7.7 × 10⁶).
5. **Referencing** – a 1.28 Hz‑wide singlet (sharpest line in the spectrum = internal DSS/TSP) set to **0.000 ppm**. (The presat carrier/water then sits at 4.635 ppm; if you prefer carrier‑referencing with water = 4.70, add +0.066 ppm to every shift below.)
6. Multiplicities/J were read off a resolution‑enhanced duplicate (Lorentz→Gauss, LB = −1.5 Hz, GB = 0.3, ZF 128 k, 0.053 Hz/pt).

**Spectrum:** `./spectrum_1H.png` — full spectrum plus expansions (8.0–8.25, 7.0–7.7, 2.95–4.0, 7.09–7.33, 1.45–1.80, DSS region) with the shaded integral regions and integral values.

Linewidth (DSS) 1.28 Hz; the lines at 8.08 and 1.60 are genuinely broad (18.6 and 11.2 Hz FWHM) and show no resolvable fine structure even with resolution enhancement.

## Peak table

Integrals normalised to the 7.044 doublet = 1.00 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 8.080 | 7.984–8.234 | br s | – | 1.07 |
| 7.617 | 7.574–7.659 | d (fine d ≈ 1.0 unresolved) | 8.0 | 1.05 |
| 7.351 | 7.314–7.389 | d (fine d ≈ 1.0 unresolved) | 8.2 | 1.01 |
| 7.238 | 7.230–7.254 | s (minor impurity) | – | 0.20 |
| 7.206 | 7.182–7.230 | ddd (apparent t) | 8.1, 7.0, 1.1 | 1.10 |
| 7.128 | 7.106–7.182 | ddd (apparent t) | 7.9, 7.0, 1.0 | 1.16 |
| 7.044 | 7.016–7.074 | d | 2.4 | 1.00 |
| 3.897 | 3.859–3.936 | t | 6.4 | 2.70 |
| 3.026 | 2.989–3.064 | t | 6.4 | 2.80 |
| 1.605 | 1.474–1.704 | br m (shoulder at 1.665) | – | 1.29 |
| 0.000 | −0.086–0.054 | s (DSS reference) | – | 0.14 |

**Notes**
- **Quantitation caveat:** recycle time is only AQ + D1 = 3.34 s, so the slowly relaxing aromatic CH's are partly saturated. The two side‑chain triplets must be 2 H each (they are mutually coupled, J = 6.4 Hz), yet they integrate to 2.7–2.8 against the aromatics — i.e. the aromatic/CH₂ ratio is ~25 % low. Normalising instead to CH₂ = 2.00 H makes each aromatic CH ≈ 0.74. For true quantitation re-run with D1 ≥ 5·T₁.
- Structurally the pattern is a **3‑substituted indole** (2 ortho doublets + 2 apparent triplets from the contiguous benzo ring, plus the narrow H‑2 doublet at 7.044) carrying an isolated **–CH₂CH₂–X** (3.897/3.026, J = 6.4 Hz; X = O/N‑type). The two broad 1 H‑sized humps at 8.080 and 1.605 have no J structure (exchange‑broadened / second component).
- Trace signals below the table (each < 0.1 H): 7.83, 6.93 (¹³C satellite of H‑2, ¹J ≈ 193 Hz), 6.36, 4.10 (t, 6.3), 3.22, 2.85 (m), 2.40, 2.04, 1.320 (s), 0.93.

```json
{"peaks": [{"shift": 8.080, "range": [7.984, 8.234], "mult": "br s", "J": [], "integral": 1.07}, {"shift": 7.617, "range": [7.574, 7.659], "mult": "d", "J": [8.0], "integral": 1.05}, {"shift": 7.351, "range": [7.314, 7.389], "mult": "d", "J": [8.2], "integral": 1.01}, {"shift": 7.238, "range": [7.230, 7.254], "mult": "s", "J": [], "integral": 0.20}, {"shift": 7.206, "range": [7.182, 7.230], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.10}, {"shift": 7.128, "range": [7.106, 7.182], "mult": "ddd", "J": [7.9, 7.0, 1.0], "integral": 1.16}, {"shift": 7.044, "range": [7.016, 7.074], "mult": "d", "J": [2.4], "integral": 1.00}, {"shift": 3.897, "range": [3.859, 3.936], "mult": "t", "J": [6.4], "integral": 2.70}, {"shift": 3.026, "range": [2.989, 3.064], "mult": "t", "J": [6.4], "integral": 2.80}, {"shift": 1.605, "range": [1.474, 1.704], "mult": "m", "J": [], "integral": 1.29}, {"shift": 0.000, "range": [-0.086, 0.054], "mult": "s", "J": [], "integral": 0.14}]}
```