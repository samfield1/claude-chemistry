## 1. Processing (nmrglue)

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 (16384 cplx), SW 4807.7 Hz (12.02 ppm), SFO1 400.1319 MHz, O1 1880.6 Hz, D2O, 306 K, `zg`, NS 32, d1 = 5 s, AQ = 3.41 s |
| digital filter | `remove_digital_filter` (DECIM 32 / DSPFVS 12 group delay = 74 pts) |
| window / FT | EM, lb = 0.3 Hz → zero‑fill to 128 k → FT → reverse |
| phase | p0 = −28.7°, p1 = −35.3° (determined by complex Lorentzian fits on the DSS singlet and the 2.14 singlet, then checked on every multiplet; residual dispersive content <2 %) |
| reference | the 9H silyl singlet of **DSS** set to 0.000 ppm (+0.1031 ppm vs. the carrier scale). HDO then falls at 4.80 ppm |
| baseline | peak regions + the HDO region (4.3–5.3 ppm) masked, 2nd‑derivative‑penalised (Whittaker, λ=10⁶) smoother fitted to the remaining points and subtracted. Blank‑region offsets after correction: < ±30 units (noise σ ≈ 830) |
| integration | trapezoidal over the ranges below, on the baseline‑corrected real spectrum; cross‑checked by full lineshape deconvolution (agreement 1–2 %) |

Plot written to **`spectrum.png`** (full spectrum + 8 expansions with the integrated regions shaded). Text preview (√‑intensity, HDO blanked):

```
                                                                                   |                                   7.30 7.05 6.80          2.14            DSS
                                                                                   |                            |     
                                                                                   |                            |     
            |  |                                                                   |                            |     
            |  |   |                                                               |                            |     
            |  |  ||                                                    |          |         ||   ||      ||    |     
|           | ||| ||      |        |                  |||     |||       |         ||   ||    ||   ||      ||    |     
+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+-------
8.2       7.5       6.7       6.0       5.3       4.6       3.8       3.1       2.4       1.6       0.9       0.2
```

## 2. Peak table (δ in ppm, DSS = 0; J from a joint 3‑multiplet deconvolution, shared J's)

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (CH₃ = 3.00) |
|---|---|---|---|---|
| 7.298 | 7.37–7.23 | d | 8.60 | 0.93 (1 H) |
| 7.050 | 7.12–6.98 | d | 2.41 | 0.67 (1 H, see note) |
| 6.797 | 6.87–6.72 | dd | 8.60, 2.41 | 1.00 (1 H) |
| 2.136 | 2.21–2.06 | s | – | 3.00 (3 H, CH₃) |
| 2.909 | 2.99–2.83 | m (app. t, ~8) | – | 0.34 → 2 H of DSS |
| 1.758 | 1.84–1.68 | m (app. quint) | – | 0.27 → 2 H of DSS |
| 0.627 | 0.71–0.55 | m (app. t, ~8) | – | 0.31 → 2 H of DSS |
| 0.000 | 0.08–−0.08 | s | – | 1.27 → 9 H of DSS |

Fitted line positions: 7.3086/7.2871 · 7.0526/7.0466 · 6.8106/6.8045/6.7890/6.7830 · 2.1358. Linewidth (FWHM) ≈ 2.3 Hz.

**Notes**

* The analyte is the 7.298 / 7.050 / 6.797 / 2.136 set: J = 8.60 (ortho), 2.41 (meta), 0 (para) → a **1,2,4‑trisubstituted ring (3 × 1 H) plus an isolated CH₃ singlet (3 H)**. The four lower‑field DSS signals (9:2:2:2) are the internal reference, not the analyte.
* The 7.050 d integrates ~30 % low (0.67 instead of 1.00). This is not baseline/phase (deconvolution gives the same 0.71 ratio): it is the only ring proton with **no ortho neighbour** → longest T₁, and the experiment is a plain `zg` with only d1 + AQ = 8.4 s recycle, so it is partly saturated. Treat it as 1 H.
* Residual **HDO at 4.80 ppm** is off scale (≈2 × 10⁵ × the analyte lines) and was excluded from baseline fitting and integration.
* Trace unassigned signals at 3.5–3.7 ppm (≈0.3 H total, <1 % of the CH₃ height) and the rising foot of HDO at 4.2–4.4 ppm are not tabulated.

## 3. JSON

```json
{"peaks": [{"shift": 7.298, "range": [7.23, 7.37], "mult": "d", "J": [8.60], "integral": 0.93}, {"shift": 7.050, "range": [6.98, 7.12], "mult": "d", "J": [2.41], "integral": 0.67}, {"shift": 6.797, "range": [6.72, 6.87], "mult": "dd", "J": [8.60, 2.41], "integral": 1.00}, {"shift": 2.136, "range": [2.06, 2.21], "mult": "s", "J": [], "integral": 3.00}, {"shift": 2.909, "range": [2.83, 2.99], "mult": "m", "J": [], "integral": 0.34}, {"shift": 1.758, "range": [1.68, 1.84], "mult": "m", "J": [], "integral": 0.27}, {"shift": 0.627, "range": [0.55, 0.71], "mult": "m", "J": [], "integral": 0.31}, {"shift": 0.000, "range": [-0.08, 0.08], "mult": "s", "J": [], "integral": 1.27}]}
```