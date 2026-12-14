## Processing

**Acquisition** (from `acqus`): 499.84 MHz ¹H, SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), NS = 32, `zgcppr`, CDCl₃, 298 K.

**Pipeline**
1. **Group delay.** The data are digitally filtered (GRPDLY = 67.984). `nmrglue`'s `remove_digital_filter` only rolls by the *integer* part, leaving ≈0.98 pt of delay ⇒ ~353° of spurious first-order phase (this is why a naive ACME returned p1 ≈ −340°). I instead undid the **full** delay as a frequency-domain phase ramp `exp(2πi·GRPDLY·k/N)`.
2. 0.5 Hz exponential apodization, zero-fill to 64k, FT, reverse.
3. **Phasing.** Peak-top/complex-integral methods were corrupted by a large background, so I phased from three high-confidence isolated singlets (CHCl₃, the 2.22 singlet, TMS) after local background removal. Their phases are *exactly* linear in frequency (slopes −179.8 and −182.8 °/SW between successive pairs), giving p0 = −279.4°, p1 = +180.6°/SW. An independent method (line-shape antisymmetry of 11 multiplets) agrees within ~6°. Check: Re/|S| at peak apices = 1.000, 1.000, 0.98.
4. **Baseline.** The spectrum carries a big **broad, out-of-phase background** (early-FID distortion; |bg| up to ~3000σ) which produced deep false troughs beside strong peaks. Complex-domain smoothing was biased upward in crowded regions, so I phased first and then applied asymmetric least squares (p = 0.002, λ = 10⁶) to the real part. Validation: signal-free windows integrate to ≲0.1 H, and five independent isolated multiplets integrate to 2.19–2.44 ×10⁶ (±5%), fixing 1 H = 2.33 ×10⁶.
5. **Multiplicities** from fitting first-order stick patterns ⊗ Lorentzian, selecting the pattern by residual (e.g. 2.84: td rms 37 vs dd 59; 5.26: dd needs w = 5.9 Hz vs 2.1 Hz with a 0.5 Hz extra coupling).

**Spectrum:** `spectrum_final.png` (full spectrum + olefinic and aliphatic vertical zooms, integrated regions shaded).

## Peak table

Referenced to TMS = 0.00 (residual CHCl₃ then falls at 7.267 ✓). Integrals normalised so the five clean one-proton multiplets = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | nH |
|---|---|---|---|---|---|
| 7.269 | 7.22–7.34 | s | – | 0.62 | *residual CHCl₃ (solvent)* |
| 5.576 | 5.50–5.65 | dd | 15.2, 9.1 | 0.96 | 1 |
| 5.261 | 5.20–5.33 | dd | 15.2, 9.9 | 1.06 | 1 |
| 3.025 | 2.96–3.09 | ddd | 9.1, 7.4, 3.8 | 1.01 | 1 |
| 2.842 | 2.79–2.90 | td | 7.1, 4.7 | 1.00 | 1 |
| 2.628 | 2.555–2.70 | ddd | 12.9, 7.0, 6.3 | 1.00 | 1 |
| 2.248 | 2.23–2.312 | m | – | 1.16 | 1 (overlaps 2.22 s) |
| 2.219 | 2.16–2.23 | s | – | 3.10 | 3 |
| 2.109 | 2.053–2.16 | td | 10.3, 5.7 | 1.14 | 1 |
| 1.873 | 1.83–1.92 | ddd | 13.4, 6.3, 2.2 | 0.98 | 1 |
| 1.718 | 1.62–1.81 | m | – | 6.40 | 6 (heavily overlapped) |
| 1.542 | 1.48–1.605 | m | – | 1.91 | 2 |
| 1.439 | 1.425–1.475 | m | – | 1.04 | 1 |
| 1.404 | 1.385–1.425 | d | 6.0 | 3.86 | 3H CH₃ d + ~1H overlap |
| 1.211 | 1.11–1.31 | m | – | 3.26 | 3 (heavily overlapped) |
| 0.998 | 0.93–1.075 | d | 6.4 | 6.14 | 6 (2 × CH₃) |
| 0.876 | 0.835–0.93 | m | – | 0.38 | minor |
| 0.751 | 0.673–0.835 | m | – | 1.13 | 1 |

Total analyte intensity ≈ **35.5 H**.

**Notes / caveats**
- The 5.58 and 5.26 doublets of doublets share J ≈ 15.2 Hz → a mutually coupled **trans** CH=CH, each olefinic H further coupled to one CH (9.1 and 9.9 Hz).
- δ 0.6–1.8 is severely overlapped; those rows are integrated regions bounded at valleys, so individual values there are reliable only to ~±0.3 H and multiplicities are reported as `m`.
- Trace signals (each ≤0.13 H) at 7.3–7.5, 6.5–6.7, 5.95–6.15, 4.6–4.7, 3.3–3.8 are impurities and were not integrated into the table.
- `null` J means not applicable (singlet) or not extractable (overlapped `m`).

```json
{"peaks": [{"shift": 7.269, "range": [7.22, 7.34], "mult": "s", "J": null, "integral": 0.62}, {"shift": 5.576, "range": [5.5, 5.65], "mult": "dd", "J": [15.2, 9.1], "integral": 0.96}, {"shift": 5.261, "range": [5.2, 5.33], "mult": "dd", "J": [15.2, 9.9], "integral": 1.06}, {"shift": 3.025, "range": [2.96, 3.09], "mult": "ddd", "J": [9.1, 7.4, 3.8], "integral": 1.01}, {"shift": 2.842, "range": [2.79, 2.9], "mult": "td", "J": [7.1, 4.7], "integral": 1.0}, {"shift": 2.628, "range": [2.555, 2.7], "mult": "ddd", "J": [12.9, 7.0, 6.3], "integral": 1.0}, {"shift": 2.248, "range": [2.23, 2.312], "mult": "m", "J": null, "integral": 1.16}, {"shift": 2.219, "range": [2.16, 2.23], "mult": "s", "J": null, "integral": 3.1}, {"shift": 2.109, "range": [2.053, 2.16], "mult": "td", "J": [10.3, 5.7], "integral": 1.14}, {"shift": 1.873, "range": [1.83, 1.92], "mult": "ddd", "J": [13.4, 6.3, 2.2], "integral": 0.98}, {"shift": 1.718, "range": [1.62, 1.81], "mult": "m", "J": null, "integral": 6.4}, {"shift": 1.542, "range": [1.48, 1.605], "mult": "m", "J": null, "integral": 1.91}, {"shift": 1.439, "range": [1.425, 1.475], "mult": "m", "J": null, "integral": 1.04}, {"shift": 1.404, "range": [1.385, 1.425], "mult": "d", "J": [6.0], "integral": 3.86}, {"shift": 1.211, "range": [1.11, 1.31], "mult": "m", "J": null, "integral": 3.26}, {"shift": 0.998, "range": [0.93, 1.075], "mult": "d", "J": [6.4], "integral": 6.14}, {"shift": 0.876, "range": [0.835, 0.93], "mult": "m", "J": null, "integral": 0.38}, {"shift": 0.751, "range": [0.673, 0.835], "mult": "m", "J": null, "integral": 1.13}]}
```