## Processing

**Acquisition:** Bruker, 499.84 MHz ¹H, `zgpr` (water presaturation), SW = 14.01 ppm (7002.8 Hz), TD = 32768 (16384 complex), NS = 4, D₂O.

**Pipeline**
1. **Digital-filter removal** (DSPFVS 12 / DECIM 24 group delay) → 16312 complex points.
2. **Apodization** exponential, LB = 0.5 Hz (lines are ~1.9 Hz, so negligible broadening).
3. **Zero-fill** to 64 k, **FT**, reverse.
4. **Phasing** — instead of a blind autophase, I fit a complex Lorentzian (amplitude + phase) to 7 isolated lines spread across the spectrum and regressed phase vs. frequency: φ(x) = −33.87° + 53.33°·x, residuals < 1°. Applied p0 = +33.9°, p1 = −53.3°.
5. **Baseline** — binned-median, signal-masked 12th-order polynomial (removes the presat/broad roll). QC: baseline mean within ±1.5 σ over all signal-free windows; largest negative lobe beside any peak is ≤ 0.25 % of peak height (clean absorption phase).
6. **Referencing** — the sharp line at the right edge is **DSS** (confirmed: its CH₂ multiplets appear at the predicted 2.91 / 1.76 / 0.60 ppm with the right 2H:9H area ratio, 0.003 vs 0.014). Axis shifted +0.137 ppm to put DSS at 0.000 → residual HDO lands at 4.79 ppm ✓.

**Spectrum:** `spectrum.png` (full spectrum + 4 zoomed, shaded integration regions), plus `full.png` and `zooms.png`.

Noise σ = 663; S/N of the tallest line ≈ 45 000.

## Peaks

Shifts/J from Lorentzian deconvolution; integrals are numerical sums over the shaded windows (fit areas agree to < 2 %). Normalized to the 6.709 singlet = 2.00 H (this also makes 3.814 = 6 H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | FWHM |
|---|---|---|---|---|---|
| 7.193 | 7.122–7.262 | d | 15.9 | 0.85 | 1.9 Hz |
| 6.709 | 6.652–6.767 | s | – | 2.00 | 2.0 Hz |
| 6.301 | 6.242–6.362 | d | 15.9 | 0.92 | 1.7 Hz |
| 3.814 | 3.762–3.867 | s | – | 5.84 | 1.9 Hz |
| 0.000 | −0.068–0.062 | s | – | 0.03 | 1.6 Hz (DSS internal std., 9H — reference, not analyte) |

**Notes / things deliberately *not* listed as peaks**
- ¹³C satellites (≈0.55 % each): 3.957/3.666 around the 3.814 singlet, ¹J(CH) = **145 Hz** → an O–CH₃/O–CH₂ carbon; 6.868/6.548 around 6.709, ¹J(CH) = **160 Hz** → sp² CH.
- Weak ±16–17 Hz sidebands (~1 %) flanking the two strongest lines (spinning/modulation artifacts), and a broad residual-HDO hump at 4.79 ppm.
- Interpretation: a major species with a 2H sp²-CH singlet (6.709) and a 6H methyl-ester-type singlet (3.814) → 1:3, plus ~45 mol % of a minor *trans*-disubstituted alkene (clean AB doublets, J = 15.9 Hz, no further couplings) whose methyls, if any, sit under 3.814.

```json
{"peaks": [{"shift": 7.193, "range": [7.122, 7.262], "mult": "d", "J": [15.9], "integral": 0.85}, {"shift": 6.709, "range": [6.652, 6.767], "mult": "s", "J": [], "integral": 2.0}, {"shift": 6.301, "range": [6.242, 6.362], "mult": "d", "J": [15.9], "integral": 0.92}, {"shift": 3.814, "range": [3.762, 3.867], "mult": "s", "J": [], "integral": 5.84}, {"shift": 0.0, "range": [-0.068, 0.062], "mult": "s", "J": [], "integral": 0.03}]}
```