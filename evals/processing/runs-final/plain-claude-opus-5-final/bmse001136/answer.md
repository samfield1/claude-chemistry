## Processing

| step | setting |
|---|---|
| raw data | Bruker 1D, TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8424 MHz, DMSO‑d6, `zgcppr`, NS = 8 |
| DSP filter | `GRPDLY` = 67.98 removed (group‑delay correction) |
| window | exponential, LB = 0.3 Hz |
| zero fill | to 64 K (→ 0.122 Hz/pt) |
| FT | complex FT + reverse (Bruker convention) |
| phase | p0 = −23.5°, p1 = −210.0°. Determined from the complex integral phase of 8 isolated lines (9.57, 9.21, 7.40, 6.385, 6.117, 3.38, 2.51, 0.00 ppm); φ vs δ is linear with residuals < 1.5°, and the corrected lines are symmetric (TMS wings +0.085/+0.121 at ±0.006 ppm vs −0.07/+0.47 before) |
| baseline | signal‑masked (4σ, dilated) wide median/smoothing baseline, subtracted; residual offsets ≤ 1σ_noise in all signal‑free windows |
| referencing | TMS at 0.000 ppm (found at 0.003; DMSO‑d5 at 2.508 ✓) — no SR shift needed |
| S/N | ~17800:1 on the tallest line |

Spectrum (full plot + 7 multiplet zooms, integral regions shaded) saved as **`spectrum.png`** in the work dir. It shows: two broad exchangeable singlets at 9.57/9.21, an AA′BB′ pair at 7.40/6.755 (J = 8.2), a strongly‑coupled AB at 6.93/6.82 (J = 16.3, trans‑CH=CH), a 2H meta‑doublet at 6.385 and a 1H triplet at 6.117 — i.e. **trans‑resveratrol (3,5,4′‑trihydroxystilbene)**; plus H₂O (3.38), DMSO‑d5 (2.508, quintet) and TMS (0.00).

## Peaks, multiplicities, J and integrals

Integrals normalised so the 6 CH multiplets = 9 H. Multiplicities/J from constrained Lorentzian multiplet fits (rms residual 1–2 % of peak height).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 9.568 | 9.45–9.70 | br s | – | 0.81* | 3,5‑OH (2 H) |
| 9.213 | 9.13–9.30 | s | – | 1.77* | 4′‑OH (1 H) |
| 7.398 | 7.33–7.46 | d | 8.2 | 2.01 | H‑2′,6′ |
| 6.930 | 6.88–7.00 | d (AB) | 16.3 | 1.01 | =CH (ring B side) |
| 6.821 | 6.78–6.88 | d (AB) | 16.3 | 1.06 | =CH (ring A side) |
| 6.755 | 6.70–6.78 | d | 8.2 | 1.89 | H‑3′,5′ |
| 6.385 | 6.33–6.44 | d | 2.1 | 2.05 | H‑2,6 |
| 6.117 | 6.06–6.17 | t | 2.0 | 0.99 | H‑4 |

\*The two OH resonances integrate low (0.81 for 2 H, 1.77 for 1 H) because of chemical exchange with residual water plus saturation transfer from the presaturation pulse (`zgcppr`); their intensities are not quantitative. The 6.93/6.82 pair is a true AB system (Δν = 54.7 Hz, J = 16.3 Hz), so its outer lines are weak and the quoted shifts are the AB‑corrected δ values. Non‑analyte signals (not in the table): 3.38 (H₂O), 2.508 (DMSO‑d5, quintet, J ≈ 1.8), 0.003 (TMS).

```json
{"peaks": [{"shift": 9.568, "range": [9.45, 9.70], "mult": "br s", "J": [], "integral": 0.81},
           {"shift": 9.213, "range": [9.13, 9.30], "mult": "s", "J": [], "integral": 1.77},
           {"shift": 7.398, "range": [7.33, 7.46], "mult": "d", "J": [8.2], "integral": 2.01},
           {"shift": 6.930, "range": [6.88, 7.00], "mult": "d", "J": [16.3], "integral": 1.01},
           {"shift": 6.821, "range": [6.78, 6.88], "mult": "d", "J": [16.3], "integral": 1.06},
           {"shift": 6.755, "range": [6.70, 6.78], "mult": "d", "J": [8.2], "integral": 1.89},
           {"shift": 6.385, "range": [6.33, 6.44], "mult": "d", "J": [2.1], "integral": 2.05},
           {"shift": 6.117, "range": [6.06, 6.17], "mult": "t", "J": [2.0], "integral": 0.99}]}
```