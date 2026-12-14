## Processing

**Acquisition (from `acqus`):** 500 MHz (SFO1 = 499.8423 MHz), CDCl₃, 303 K, `zg`, TD = 19478 (9739 complex), SW = 12.99 ppm (6493.5 Hz), AQ = 1.49 s, NS = 16, GRPDLY = 67.986 (digitally filtered).

**Pipeline**
1. Read FID, truncate to TD/2, remove the Bruker digital filter with the **non‑truncated** group delay (`truncate=False`) — this leaves only a small residual first‑order phase instead of ~350°.
2. Apodise: exponential, LB = 0.5 Hz (digital resolution 0.67 Hz, natural FWHM ≈ 1.3 Hz → mild).
3. Zero‑fill to 64 k, first point ×0.5, FT, reverse.
4. **Phase:** automatic optimisation of PH0/PH1 (minimise negative lobes of a median‑detrended spectrum) → **PH0 = −84.9°, PH1 = +65.3°**. Residual negative lobes < 1 % of peak height. (nmrglue's ACME gave −74/+52, visibly worse.)
5. **Baseline:** iterative order‑9 polynomial with signal rejection (2σ). Residual offsets in signal‑free windows < 400 (noise σ = 2.3 × 10³); a broad instrumental hump under 6.3–8.3 ppm is dealt with by local linear baselines at integration time.
6. **Reference:** TMS line set to 0.000 ppm (CDCl₃ then falls at 7.254 ppm — 0.006 ppm from the 7.26 convention, i.e. consistent).
7. Peak picking on the 0.5 Hz spectrum; multiplets confirmed on a resolution‑enhanced copy (Lorentz→Gauss, LB = −1.5 Hz / GB, 128 k ZF) which resolves the ~1.3 Hz meta couplings; integrals from trapezoidal integration with a local linear baseline drawn across each cluster.

**Spectrum:** `spectrum.png` (top: full 9 → −0.5 ppm; bottom: 8.63 → 7.32 ppm aromatic zoom with the shaded integration ranges and integral traces). S/N ≈ 7000; only aromatic signals plus TMS, residual CHCl₃ (7.254), H₂O (1.56) and a trace at 1.25. The weak lines at 7.60–7.67, 7.94–8.07, 8.23–8.32 and 8.68–8.78 (1–2 %) are ¹³C satellites (±~80 Hz, ¹J_CH ≈ 160 Hz) / trace impurity, not reported as peaks.

## Peak table

Integrals normalised so that 1 H = mean of the six resolved one‑proton multiplets (spread ±15 % is partial saturation: d1 = 2 s, AQ = 1.5 s → 3.5 s recycle, too short for these aromatics).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | ≈ H |
|---|---|---|---|---|---|
| 8.575 | 8.556–8.594 | d | 8.6 | 0.85 | 1 |
| 8.498 | 8.479–8.517 | d | 7.7 | 0.89 | 1 |
| 7.840 | 7.826–7.858 | d | 6.9 | 1.03 | 1 |
| 7.800 | 7.776–7.826 | m (overlap, ≥2 multiplets; incl. a d, J ≈ 7.6) | – | 3.09 | 3 |
| 7.705 | 7.680–7.729 | dd (looks like t) | 8.6, 6.9 | 1.12 | 1 |
| 7.412 | 7.389–7.435 | td | 7.4, 1.3 | 1.01 | 1 |
| 7.366 | 7.343–7.389 | td | 7.4, 1.3 | 1.10 | 1 |
| 7.254 | 7.238–7.270 | s | – | 0.17 | residual CHCl₃ |
| 1.561 | 1.505–1.620 | s (br) | – | 0.22 | H₂O |
| 1.248 | 1.225–1.275 | s | – | 0.08 | trace impurity |
| 0.000 | −0.070–0.110 | s | – | 4.13 | TMS reference |

Total aromatic ≈ **9 H**. Coupling network read off the line positions (Hz, ±0.05): a three‑spin chain 8.575 (d, 8.63) – 7.705 (dd, 8.62/6.89) – 7.840 (d, 6.91); a four‑spin chain 8.498 (d, 7.68) – 7.412 (td, 7.45/7.38/1.3) – 7.366 (td, 7.43/7.39/1.4) – d (J ≈ 7.6, buried at ~7.80); plus ~2 H more inside 7.78–7.83. Note the 7.78–7.83 envelope is genuinely overlapped (valleys only drop to ~9 % of peak height), so its sub‑integrals are not separable without a 2D/deconvolution‑based assignment.

```json
{"peaks": [{"shift": 8.5749, "range": [8.556, 8.594], "mult": "d", "J": [8.6], "integral": 0.85}, {"shift": 8.4977, "range": [8.479, 8.517], "mult": "d", "J": [7.7], "integral": 0.89}, {"shift": 7.8402, "range": [7.826, 7.858], "mult": "d", "J": [6.9], "integral": 1.03}, {"shift": 7.800, "range": [7.776, 7.826], "mult": "m", "J": [], "integral": 3.09}, {"shift": 7.7046, "range": [7.680, 7.729], "mult": "dd", "J": [8.6, 6.9], "integral": 1.12}, {"shift": 7.4120, "range": [7.389, 7.435], "mult": "td", "J": [7.4, 1.3], "integral": 1.01}, {"shift": 7.3659, "range": [7.343, 7.389], "mult": "td", "J": [7.4, 1.3], "integral": 1.10}, {"shift": 7.254, "range": [7.238, 7.270], "mult": "s", "J": [], "integral": 0.17}, {"shift": 1.561, "range": [1.505, 1.620], "mult": "s", "J": [], "integral": 0.22}, {"shift": 1.248, "range": [1.225, 1.275], "mult": "s", "J": [], "integral": 0.08}, {"shift": 0.000, "range": [-0.070, 0.110], "mult": "s", "J": [], "integral": 4.13}]}
```