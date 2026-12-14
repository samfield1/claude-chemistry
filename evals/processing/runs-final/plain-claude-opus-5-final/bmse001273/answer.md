## Processing

**Acquisition** (from `acqus`): Bruker Avance III, `zgcppr` (1D with presaturation), 499.8424 MHz, SW = 8012.8 Hz (16.03 ppm), TD = 32768 (16384 complex), NS = 32, solvent DMSO, 298 K, presat carrier O1 = 2374.1 Hz → **4.75 ppm**. No `pdata`/`procs` existed, so everything was derived from the raw FID.

**Pipeline**
1. Digital‑filter (group delay, GRPDLY = 67.98) removal → 0.3 Hz exponential apodisation → zero‑fill to 64 k → FT.
2. **Phase**: zero‑ *and* first‑order. I did *not* trust the generic autophase routines here — ACME and minimum‑negative‑area both landed ~20–30° off, which left a tell‑tale dispersive signature (a negative dip on the low‑ppm side of *every* line and a long positive tail on the high‑ppm side, ±5–8σ out to ±40 Hz). Instead I minimised the antisymmetric component of 9 isolated multiplets and fitted the resulting phase vs. frequency: **PHC0 = −107.8°, PHC1 = −164.8°** (linear, residual ±4°). This removed the wings completely and raised apparent S/N ~2×.
3. **Baseline**: 8σ signal mask → windowed medians → smoothed interpolation, subtracted. Residual offset < 0.3σ in every signal‑free window (checked at 6.4, 4.8, 3.8, 3.0, 0.0 ppm).
4. **Referencing**: DMSO‑*d*₆ residual quintet (J = 1.9 Hz) set to 2.500 ppm (−0.0095 ppm vs. the nominal BF1 axis); this puts H₂O at 3.342 ppm ✓.
5. Noise 1σ = 3.1 × 10⁵; strongest line (H₂O) S/N ≈ 6350. Linewidths 1.5–3 Hz, digital resolution 0.12 Hz/pt.

**Figures written to the work dir:** `spectrum.png` (full spectrum + ×9 expansion, integrated regions shaded/labelled) and `zooms.png` (13 multiplet zooms).

**Integral calibration**: one proton = 7.138 × 10⁹ (least‑squares over 11 unambiguous multiplets = 24 H). Analyte total = **39 H**. Sanity check: the small lines at 0.925 and 1.181 ppm are ±63 Hz about the 1.054 singlet = its ¹³C satellites (1.1 %), so they're excluded.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | nH |
|---|---|---|---|---|---|
| 5.964 | 6.008–5.911 | d | 9.7 | 1.03 | 1 |
| 5.778 | 5.828–5.724 | dd | 9.4, 6.1 | 1.04 | 1 |
| 5.500 | 5.543–5.454 | br s (LW ≈ 7 Hz) | – | 1.02 | 1 |
| 5.190 | 5.198–5.160 | d | 3.3 | 0.84* | 1 |
| 5.206 | 5.251–5.198 | m (br, ≈2.7) | – | 0.91* | 1 |
| 4.460 | 4.515–4.406 | m (6 lines, ≈3.7 spacing) | – | 0.86* | 1 |
| 4.092 | 4.139–4.039 | d | 3.2 | 1.03 | 1 |
| 3.318 | 3.329–3.304 | s | – | 0.85† | 1 |
| **3.342** | 3.409–3.329 | br s — **H₂O** | – | 5.03 | – |
| 2.623 | 2.672–2.580 | dd | 17.3, 4.5 | 1.04 | 1 |
| **2.500** | 2.575–2.471 | quint — **DMSO‑*d*₆** | 1.9 | 1.94 | – |
| 2.25–2.44 | 2.440–2.249 | m | – | 4.15 | 4 |
| 1.970 | 2.018–1.921 | m | – | 0.98 | 1 |
| 1.476 | 1.538–1.414 | m | – | 1.94 | 2 |
| 1.70 | 1.858–1.538 | m | – | 4.95 | 5 |
| 1.28 | 1.361–1.199 | m | – | 2.88 | 3 |
| 1.054 | 1.114–1.046 | 2 × s (Δν 1.7 Hz) | – | 5.80 | 6 |
| 1.019 | 1.046–0.999 | d | 7.3 | 3.22 | 3 |
| 0.829 | 0.904–0.800 | d | 7.0 | 3.02 | 3 |
| 0.765 | 0.800–0.722 | t | 7.5 | 2.95 | 3 |

\* These three are the resonances closest to the 4.75 ppm presaturation carrier and are partially saturated — that is why they integrate 0.84–0.91 instead of 1.00. Don't read anything structural into the deficit.
† Sits on the foot of the H₂O line; 0.85 H as integrated, 0.64 H after linear background subtraction — call it 1 H, unreliable.

Note the coupling network is self‑consistent: 5.964 (d, 9.7) ↔ 5.778 (dd, 9.4, 6.1); the 2.623 dd has a 17.3 Hz geminal partner inside the 2.25–2.44 envelope. Five methyls are present (t 7.5, d 7.0, d 7.3, and a gem‑dimethyl pair as two singlets 1.7 Hz apart).

```json
{"peaks": [{"shift": 5.964, "range": [5.911, 6.008], "mult": "d", "J": [9.7], "integral": 1.03}, {"shift": 5.778, "range": [5.724, 5.828], "mult": "dd", "J": [9.4, 6.1], "integral": 1.04}, {"shift": 5.5, "range": [5.454, 5.543], "mult": "br s", "J": [], "integral": 1.02}, {"shift": 5.19, "range": [5.16, 5.198], "mult": "d", "J": [3.3], "integral": 0.84}, {"shift": 5.206, "range": [5.198, 5.251], "mult": "m", "J": [], "integral": 0.91}, {"shift": 4.46, "range": [4.406, 4.515], "mult": "m", "J": [], "integral": 0.86}, {"shift": 4.092, "range": [4.039, 4.139], "mult": "d", "J": [3.2], "integral": 1.03}, {"shift": 3.318, "range": [3.304, 3.329], "mult": "s", "J": [], "integral": 0.85}, {"shift": 3.342, "range": [3.329, 3.409], "mult": "br s", "J": [], "integral": 5.03}, {"shift": 2.623, "range": [2.58, 2.672], "mult": "dd", "J": [17.3, 4.5], "integral": 1.04}, {"shift": 2.5, "range": [2.471, 2.575], "mult": "quint", "J": [1.9], "integral": 1.94}, {"shift": 2.345, "range": [2.249, 2.44], "mult": "m", "J": [], "integral": 4.15}, {"shift": 1.97, "range": [1.921, 2.018], "mult": "m", "J": [], "integral": 0.98}, {"shift": 1.476, "range": [1.414, 1.538], "mult": "m", "J": [], "integral": 1.94}, {"shift": 1.7, "range": [1.538, 1.858], "mult": "m", "J": [], "integral": 4.95}, {"shift": 1.28, "range": [1.199, 1.361], "mult": "m", "J": [], "integral": 2.88}, {"shift": 1.054, "range": [1.046, 1.114], "mult": "2s", "J": [], "integral": 5.8}, {"shift": 1.019, "range": [0.999, 1.046], "mult": "d", "J": [7.3], "integral": 3.22}, {"shift": 0.829, "range": [0.8, 0.904], "mult": "d", "J": [7.0], "integral": 3.02}, {"shift": 0.765, "range": [0.722, 0.8], "mult": "t", "J": [7.5], "integral": 2.95}]}
```