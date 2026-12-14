## Processing

| step | setting |
|---|---|
| raw data | Bruker `fid`, TD = 65536 (32768 complex), SW = 7183.9 Hz (11.97 ppm), SFO1 = 600.1335 MHz, DMSO‑*d*₆, NS = 8, `zg` |
| digital filter | group‑delay removed (DECIM 24 / DSPFVS 12) |
| window | exponential, lb = 0.3 Hz |
| zero‑fill / FT | → 64 k complex points, complex FT |
| phase | PH0 = –0.9°, PH1 = –70.7° (fitted from complex‑Lorentzian fits of 9 isolated lines; ACME‑autophase was ~25° off at the low‑field end, so I used the line‑fit values) |
| baseline | iterative masked 9th‑order polynomial (σ_noise ≈ 1.1 × 10⁴), plus a local linear baseline from the flanks of every integration window |
| referencing | default carrier referencing; residual DMSO falls exactly at 2.501 ppm (√) |

Spectrum written to **`spectrum_1H.png`** (full spectrum + 4 zoom panels with the integral regions shaded) and **`spectrum_zoom_aliphatic.png`**. Quick look (linear, solvent peaks clipped):

```
    █                               █                                     █       ██
    █           █                   █       █                             █    █  ██           █
    █           █            ██     █       █      █           █   ██     █    █  ██           ██
    █           █            ██     █     █ █      █           █   ██     ██   █  ██  █        ██
    █           █            ███    ██ █  █ █      █           █   ██     ██   █  ███ ██    █  ███████
──────────────────────────────────────────────────────────────────────────────────────────────────────
       10        9         8         7         6         5         4         3         2         1   ppm
```

Line positions were refined by parabolic interpolation; *J* from line spacings; integrals = sum over the shaded region after local linear baseline, normalised to the mean of four clean, fully isolated 1H signals (10.37, 9.16, 7.81, 5.66 → RSD 2 %).

## Peak table

| δ (ppm) | region (ppm) | mult. | *J* (Hz) | integral (H) |
|---|---|---|---|---|
| 10.370 | 10.320–10.420 | s (br, OH) | – | 1.00 |
| 9.158 | 9.110–9.210 | s (br, OH) | – | 0.99 |
| 7.808 | 7.750–7.870 | d | 8.8 | 1.03 |
| 7.105 | 7.058–7.155 | s | – | 1.18 ⁽¹⁾ |
| 6.565 | 6.520–6.615 | dd | 8.7, 2.2 | 1.03 |
| 6.356 | 6.338–6.385 | d | 2.2 | 0.94 |
| 6.321 | 6.295–6.338 | s | – | 0.90 |
| 5.658 | 5.600–5.710 | s (br, OH) | – | 0.98 |
| 4.459 | 4.410–4.510 | d | 11.7 | 1.07 |
| 4.008 | 3.962–4.058 | d | 11.7 | 1.06 |
| 2.849 | 2.796–2.896 | AB (2 × d) ⁽²⁾ | 18.0 | 2.13 |
| 3.324 | 3.19–3.48 | s (br) – **H₂O** | – | 9.2 |
| 2.501 | 2.44–2.56 | quint – **DMSO‑*d*₅** | 1.6 | 8.8 |
| 2.101 | 2.060–2.145 | AB/d – impurity | 19.0 | 0.18 |
| 1.232 | 1.205–1.258 | s – impurity | – | 1.22 |
| 1.141 | 1.118–1.165 | s – impurity | – | 0.40 |
| 0.80 | 0.59–1.02 | m – impurity (aliphatic) | – | 0.31 |

⁽¹⁾ sharp singlet sitting on a small broad shoulder at 7.07–7.09, which inflates the integral by ~15 %; it is a 1H.
⁽²⁾ strongly coupled geminal AB quartet (lines 2.8850 / 2.8553 / 2.8442 / 2.8139): *J* = 18.0 Hz, true shifts δ_A 2.864 / δ_B 2.835 (Δν = 16.9 Hz). Reported as one 2H region because the A/B split integrals (0.92 / 1.15) are only baseline‑limited artefacts of the division.
A weak extra singlet at 2.481 (h ≈ 2 × 10⁶) is buried in the DMSO wing and cannot be integrated reliably; DMSO ¹³C satellites appear at 2.385/2.615.

**Consistency check:** the 11 compound signals sum to 12.3 H → 12 H, i.e. 3 × OH (10.37, 9.16, 5.66), 5 × aromatic/olefinic CH (7.81, 7.11, 6.57, 6.36, 6.32), an O–CH₂ AB pair (4.46/4.01, J = 11.7 Hz) and a benzylic CH₂ AB (2.86/2.84, J = 18.0 Hz) — exactly the pattern of **brazilein (C₁₆H₁₂O₅)**, matching the dataset name.

```json
{"peaks": [{"shift": 10.370, "range": [10.320, 10.420], "mult": "s", "J": [], "integral": 1.00}, {"shift": 9.158, "range": [9.110, 9.210], "mult": "s", "J": [], "integral": 0.99}, {"shift": 7.808, "range": [7.750, 7.870], "mult": "d", "J": [8.8], "integral": 1.03}, {"shift": 7.105, "range": [7.058, 7.155], "mult": "s", "J": [], "integral": 1.18}, {"shift": 6.565, "range": [6.520, 6.615], "mult": "dd", "J": [8.7, 2.2], "integral": 1.03}, {"shift": 6.356, "range": [6.338, 6.385], "mult": "d", "J": [2.2], "integral": 0.94}, {"shift": 6.321, "range": [6.295, 6.338], "mult": "s", "J": [], "integral": 0.90}, {"shift": 5.658, "range": [5.600, 5.710], "mult": "s", "J": [], "integral": 0.98}, {"shift": 4.459, "range": [4.410, 4.510], "mult": "d", "J": [11.7], "integral": 1.07}, {"shift": 4.008, "range": [3.962, 4.058], "mult": "d", "J": [11.7], "integral": 1.06}, {"shift": 2.849, "range": [2.796, 2.896], "mult": "AB (2d)", "J": [18.0], "integral": 2.13}, {"shift": 3.324, "range": [3.19, 3.48], "mult": "s (H2O)", "J": [], "integral": 9.2}, {"shift": 2.501, "range": [2.44, 2.56], "mult": "quint (DMSO)", "J": [1.6], "integral": 8.8}, {"shift": 2.101, "range": [2.060, 2.145], "mult": "d (impurity)", "J": [19.0], "integral": 0.18}, {"shift": 1.232, "range": [1.205, 1.258], "mult": "s (impurity)", "J": [], "integral": 1.22}, {"shift": 1.141, "range": [1.118, 1.165], "mult": "s (impurity)", "J": [], "integral": 0.40}, {"shift": 0.80, "range": [0.59, 1.02], "mult": "m (impurity)", "J": [], "integral": 0.31}]}
```