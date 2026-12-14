## Processing

**Acquisition (from `acqus`):** 400.13 MHz ¹H, `zg`, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), O1 = 1880.6 Hz (carrier = 4.70 ppm), solvent D₂O, NS = 1, T = 306 K. Sample is **nicotine** (the acqus header path is `/nmr/nicotine/1`), present as the pyrrolidinium monocation (N‑CH₃ at 2.62 instead of ~2.2).

**Pipeline**
1. Read FID; DC offset removed (mean of last 10 %).
2. Bruker digital‑filter group delay (DECIM 32 / DSPFVS 12 → GRPDLY = 72.125 pts) removed by left‑shift; residual 0.125‑pt phase absorbed into the first‑order phase.
3. Apodisation: exponential, LB = 1.0 Hz; zero‑fill to 64 k; FFT.
4. **Phase:** p0/p1 determined by fitting the optimum zero‑order phase independently for 8 well‑resolved multiplets (minimising dispersive/negative lineshape) and regressing against frequency → **p0 = −35.5°, p1 = −36.1°** (residuals < 1.3°, so the phase model is excellent).
5. **Water:** the HDO line at 4.70 ppm is ~100× the solute (no suppression, NS = 1). It was fitted with a multi‑Lorentzian model and subtracted so that the H2′ multiplet sitting on its foot at 4.29 ppm became usable.
6. **Baseline:** masked (peaks + water), block‑median downsampled, penalised‑least‑squares (Whittaker, 2nd‑deriv) baseline, interpolated back and subtracted. Blank‑region means are now 0 ± 1 (noise σ ≈ 76).
7. Peak picking on the Savitzky–Golay–smoothed real spectrum (>10σ), then each multiplet was fitted with a first‑order Lorentzian multiplet model (δ, J's, linewidth, amplitude) → J values below are fit values, residual RMS 1–3 % of peak height. Linewidths 1.8–2.9 Hz.

**Spectrum:** `/tmp/chem-eval-hofshgn8/spectrum.png` — top panel = full spectrum (9.0 → 0.8 ppm, vertically scaled, integrated regions shaded with relative integrals); bottom = expansions of all 10 multiplets with the fitted multiplicities/J's.

## Peak table

Integrals normalised so that the mean of the seven isolated 1‑proton multiplets = 1.00.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.537 | 8.526–8.600 | d | 2.3 | 0.96 (1H) | py H2 |
| 8.509 | 8.455–8.526 | dd | 5.0, 1.5 | 1.00 (1H) | py H6 |
| 7.923 | 7.855–8.005 | ddd | 8.1, 2.4, 1.5 | 1.01 (1H) | py H4 |
| 7.471 | 7.415–7.565 | dd | 8.0, 5.0 | 0.99 (1H) | py H5 |
| 4.291 | 4.200–4.380 | dd | 10.1, 7.7 | 0.98 (1H) | H2′ (CH) |
| 3.677 | 3.575–3.785 | ddd | 11.7, 7.3, 5.4 | 1.06 (1H) | H5′a |
| 3.186 | 3.060–3.320 | ddd | 11.6, 8.9, 8.1 | 0.99 (1H) | H5′b |
| 2.619 | 2.545–2.700 | s | – | 3.12 (3H) | N–CH₃ |
| 2.476 | 2.395–2.545 | m | – | 1.28 (1H) | H3′a |
| 2.199 | 2.075–2.325 | m | – | 3.12 (3H) | H3′b + H4′₂ |

Notes / caveats:
- Total = 14.5 vs. 14 H expected; the excess sits entirely in the crowded 2.07–2.70 window (measured 7.5 H for 3 + 4 H), where the N‑CH₃ wings and the contiguous multiplets make the interpolated baseline and the region borders the limiting error (~8 %). All isolated resonances integrate to 1.00 ± 0.05.
- The 2.40–2.55 and 2.08–2.33 envelopes are second‑order/overlapping (a 4‑J first‑order fit does not converge, RMS > 11 %), so they are reported as `m`; their 1 H : 3 H split is the chemically sensible division of the 4 H total.
- Small additional couplings are visible but unresolved and were included in the fits: H2 ~0.5, H6 ~0.3, H5 ~0.9, H2′ ~0.9 Hz.
- Residual HDO at 4.70 ppm (removed, not tabulated). Referencing assumes the carrier (O1) = HDO at 4.70 ppm; no `sr`/reference compound is in the dataset, so all shifts carry a common ±0.02–0.05 ppm offset uncertainty (J values are unaffected).

```json
{"peaks": [{"shift": 8.537, "range": [8.526, 8.6], "mult": "d", "J": [2.3], "integral": 0.96}, {"shift": 8.509, "range": [8.455, 8.526], "mult": "dd", "J": [5.0, 1.5], "integral": 1.0}, {"shift": 7.923, "range": [7.855, 8.005], "mult": "ddd", "J": [8.1, 2.4, 1.5], "integral": 1.01}, {"shift": 7.471, "range": [7.415, 7.565], "mult": "dd", "J": [8.0, 5.0], "integral": 0.99}, {"shift": 4.291, "range": [4.2, 4.38], "mult": "dd", "J": [10.1, 7.7], "integral": 0.98}, {"shift": 3.677, "range": [3.575, 3.785], "mult": "ddd", "J": [11.7, 7.3, 5.4], "integral": 1.06}, {"shift": 3.186, "range": [3.06, 3.32], "mult": "ddd", "J": [11.6, 8.9, 8.1], "integral": 0.99}, {"shift": 2.619, "range": [2.545, 2.7], "mult": "s", "J": [], "integral": 3.12}, {"shift": 2.476, "range": [2.395, 2.545], "mult": "m", "J": [], "integral": 1.28}, {"shift": 2.199, "range": [2.075, 2.325], "mult": "m", "J": [], "integral": 3.12}]}
```