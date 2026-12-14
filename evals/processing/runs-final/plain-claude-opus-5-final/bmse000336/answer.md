## Processing

**Acquisition (from `acqus`)** — Bruker 500 MHz (BF1 = 499.840 MHz, SFO1 = 499.8423), `zgpr` (water presaturation), D2O, 300 K, TD = 32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), AQ = 2.34 s, D1 = 1 s, NS = 4, DIGMOD digital filter (DECIM 24 / DSPFVS 12).

**Pipeline**
1. Read FID; **digital-filter group delay removed in the frequency domain** (`post_proc=True`) so no points are discarded.
2. Apodization: exponential, LB = 0.5 Hz; zero-fill to 64 k; FFT; reverse.
3. **Phase**: 2-parameter (p0/p1) optimization of an ACME-type objective (entropy + negative-area penalty) with the residual-water region masked → **p0 = +60.7°, p1 = −70.9°**. Checked on isolated lines (DSS CH₃, aromatic lines are symmetric absorption).
4. **Baseline**: 15th-percentile in 256-pt blocks → median+Gaussian smoothed → spline-interpolated and subtracted (removes the broad dispersive water pedestal), then a residual DC offset from signal-free points. Noise σ = 570 (δ 9.1–10.0 region); S/N ≈ 480 for the tallest line.
5. **Referencing**: internal DSS set to 0.000 ppm (shift of +0.1066 ppm vs the carrier-based axis; the DSS CH₂ pattern at 0.62/1.76/2.91 confirms the assignment and the offset).
6. Peak picking (find_peaks, h > 8σ) + **Lorentzian deconvolution** of each multiplet for line positions, widths (FWHM ≈ 1.2–1.3 Hz) and J; integrals by trapezoid over the shaded regions.

**Files written:** `spectrum_1H.png` (FID + full spectrum + zooms, integration regions shaded), `spectrum_processed.csv` (ppm, intensity).

## Peak table

Integrals normalized to the δ 6.907 doublet = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 6.907 | 6.887–6.927 | d | 2.5 | 1.00 | analyte CH (lines 6.9099/6.9050) |
| 6.806 | 6.786–6.826 | d | 2.5 | 1.61 | analyte CH (lines 6.8065/6.8015) |
| ~4.81 | 4.40–5.20 | br (distorted) | – | 3.75 | residual HDO, presaturated – not quantitative |
| 2.911 | 2.86–2.96 | t | 7.9 | 0.120 | DSS CH₂–SO₃⁻ (2H) |
| 1.758 | 1.70–1.82 | quint | 8.1 | 0.132 | DSS CH₂ (2H) |
| 0.621 | 0.57–0.68 | t | 8.5 | 0.129 | DSS CH₂–Si (2H) |
| 0.000 | −0.06–0.06 | s | – | 0.436 | DSS Si(CH₃)₃ (9H), reference |

**Notes / caveats**
- The three DSS CH₂ multiplets integrate to 0.120 : 0.132 : 0.129 (±5%) — a good internal check on the baseline/integration. The DSS CH₃ : CH₂ ratio comes out 3.43 instead of 4.5, i.e. the long-T₁ CH₃ is partly saturated (D1 = 1 s, AQ 2.34 s). So the experiment is **not quantitative**: the two aromatic doublets share the same 2.5 Hz coupling (2.50 and 2.48 Hz — mutually coupled), so they are almost certainly 1:1; the measured 1.61:1 reflects differential saturation/presat (NOE/exchange) transfer, not stoichiometry.
- Weak (1–2%) lines at 6.970/6.965, 7.079/7.075 and 6.737 are ¹³C satellites of the two doublets (¹J_CH ≈ 163 and 170 Hz) — not listed as independent peaks.
- Each aromatic multiplet also carries a weak broad component (FWHM ≈ 5 Hz, ~13–16% of the area, ~+2 Hz downfield) which is included in the integration ranges.
- Nothing else above 3σ anywhere in 0.1–4.4 or 5.2–10 ppm; any analyte signal underneath the presaturated water (4.4–5.2 ppm) would be destroyed.

```json
{"peaks": [{"shift": 6.907, "range": [6.887, 6.927], "mult": "d", "J": [2.5], "integral": 1.0}, {"shift": 6.806, "range": [6.786, 6.826], "mult": "d", "J": [2.5], "integral": 1.61}, {"shift": 4.81, "range": [4.4, 5.2], "mult": "br s", "J": [], "integral": 3.75}, {"shift": 2.911, "range": [2.86, 2.96], "mult": "t", "J": [7.9], "integral": 0.12}, {"shift": 1.758, "range": [1.7, 1.82], "mult": "quint", "J": [8.1], "integral": 0.132}, {"shift": 0.621, "range": [0.57, 0.68], "mult": "t", "J": [8.5], "integral": 0.129}, {"shift": 0.0, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.436}]}
```