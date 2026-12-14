## Processing

| step | what I did |
|---|---|
| read | `TD` = 19478 → 9739 complex points, SW = 6493.5 Hz, SFO1 = 499.8423 MHz, CD3OD, 16 scans, `zgcppr` |
| digital filter | Bruker group delay `GRPDLY` = 67.986 removed exactly (linear phase in the frequency domain, no point truncation) |
| window / zero‑fill | 0.5 Hz exponential (LB), first point ×0.5, zero‑filled 9739 → 65536 |
| FT | complex FT, reversed to Bruker convention |
| phase | ph0/ph1 from complex‑Lorentzian fits of 5 isolated lines (0.03, 0.74, 0.96, 3.33, 3.98 ppm); result ph0 = −144.3° (at 0 ppm), slope −8.34 °/ppm (≈ −108° over the 13 ppm sweep); residuals of the linear fit ≤ 1°, most negative point = −0.5 % of the tallest peak |
| baseline | signal‑free points found from local roughness (4.16–4.89, 2.52–3.28, 0.18–0.57, 5.0–11.1 ppm …), weighted Whittaker smoother (λ = 1e7, ~0.1 ppm stiffness) fitted through them and subtracted → blank regions flat to <1×10⁻⁵ of full scale (below noise) |
| referencing | sharp reference singlet set to 0.000 ppm; check: residual CD3OD lands at 3.304 (lit. 3.31), HOD 4.91 ✓ |

Figure written to **`spectrum.png`** (full spectrum + 4.2–3.2, 2.55–2.1 and 2.15–0.55 ppm expansions, integral regions shaded). Text preview (intensity ^0.33 compressed so the small multiplets are visible):

```
|                                                                                                    |
|                                                                           |    |                   |
|                                                                           |    |                   |
|                                                                           |    |                   |
|                                                                           |    |                   |
|                                                                         | |    |                   |
|                                                                         | |    |                   |
|                                                                         | |    |                   |
|                                                                         | |    |                   |
|                                                                         | |    |               |   |
|      |                                                 |  |   |         |||    |               |   |
|      |              |                               | ||  |  |||        |||    |               |   |
|      |              |                               ||||  || |||  |     |||    |               |   |
|      |         |    |                     |  |      ||||  ||||||| |     |||    |               |   |
|      |         |    |                     || |     |||||  ||||||||||    |||    |               |   |
|      |         ||   |                    ||||||    |||||  |||||||||||||||||    |               |   |
|      |        |||   |                    ||||||    |||||  |||||||||||||||||    |               |   |
|      |        |||   |                    ||||||    |||||  |||||||||||||||||    |               |   |
|      ||       |||   |                    ||||||    |||||||||||||||||||||||| ||||  |            |   |
|     |||       |||  ||                    ||||||   ||||||||||||||||||||||||||||||| |            |   |
|   ||||| ||  ||||| |||                  |||||||| ||||||||||||||||||||||||||||||||| |         ||||| ||
||||||||| || |||||| |||  |||||||||      ||||||||| ||||||||||||||||||||||||||||||||| | ||||||||||||| ||
+      +          +          +          +           +          +          +          +           +   +
      4.0        3.5        3.0        2.5         2.0        1.5        1.0        0.5         0.0
```

Nothing above 5.1 ppm except HOD (the blip at 11.1 ppm is the digital‑filter edge).

## Peaks, multiplets and integrals

Integration regions were set at the baseline minima between multiplets (contiguous, so no intensity is lost). Scale: the sum of all sample signals = 37.0 H — this is self‑consistent, since the four isolated one‑proton multiplets then read 0.99–1.02 H and the three methyls 2.8–3.2 H.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | comment |
|---|---|---|---|---|---|
| 4.91 | 4.70–5.05 | br s | – | 0.08 | HOD (solvent) |
| 3.954 | 3.90–4.02 | m (narrow, W½ = 6.2 Hz) | – | 1.02 | CH–OH (equatorial H) |
| 3.520 | 3.44–3.60 | tt | 11.0, 4.6 | 1.01 | CH–OH (axial H) |
| 3.304 | 3.26–3.36 | quint | 1.6 | 0.70 | residual CD3OD (solvent) |
| 2.339 | 2.262–2.400 | ddd | 15.3, 10.2, 5.1 | 1.02 | CH2–COOH (Ha) |
| 2.201 | 2.140–2.262 | ddd | 15.2, 9.6, 6.9 | 0.99 | CH2–COOH (Hb) |
| 1.84 | 1.698–2.140 | m (envelope) | – | 7.17 | |
| 1.61 | 1.549–1.698 | m (envelope) | – | 3.18 | |
| 1.41 | 1.226–1.549 | m (envelope) | – | 10.81 | |
| 1.13 | 1.037–1.226 | m (envelope) | – | 2.06 | |
| 1.003 | 0.987–1.037 | d | 6.4 | 3.18 | CH3–CH |
| 0.967 | 0.940–0.987 | m (dd‑like, 10.8, 3.4) | 10.8, 3.4 | 0.81 | CH on methyl shoulder |
| 0.928 | 0.860–0.940 | s | – | 2.82 | CH3 (quaternary) |
| 0.707 | 0.630–0.860 | s | – | 2.92 | CH3 (quaternary) |
| 0.000 | −0.04–0.04 | s | – | 0.48 | chemical‑shift reference (TMS‑type) |

Notes
- Multiplicities/J come from the resolved line lists: e.g. 2.339 is 7 lines evenly spaced 5.1 Hz with a double‑intensity centre line (classic ddd 15.3/10.2/5.1, span 30.5 Hz); 3.520 shows ±15.6, ±11.1, ±4.6, 0 Hz → tt 11.0/4.6; the methyl doublet splitting is 6.4 Hz.
- ¹³C satellites (¹J_CH ≈ 126 Hz, 0.5 % each) are visible beside the strong methyls (0.581/0.833, 0.871/0.884 ppm) and are included inside the corresponding integration ranges.
- Pattern (3 CH3 incl. one doublet, two CH–O at 3.95/3.52, a diastereotopic CH2–CO2H at 2.34/2.20, 37 C–H protons total) is that of a dihydroxy‑cholanoic acid, i.e. deoxycholic acid in CD3OD.
- Regions 1.04–2.14 ppm are strongly overlapped; they are reported as envelopes rather than as fake multiplets.

```json
{"peaks": [{"shift": 4.91, "range": [4.70, 5.05], "mult": "br s", "J": [], "integral": 0.08}, {"shift": 3.954, "range": [3.90, 4.02], "mult": "m", "J": [], "integral": 1.02}, {"shift": 3.520, "range": [3.44, 3.60], "mult": "tt", "J": [11.0, 4.6], "integral": 1.01}, {"shift": 3.304, "range": [3.26, 3.36], "mult": "quint", "J": [1.6], "integral": 0.70}, {"shift": 2.339, "range": [2.262, 2.400], "mult": "ddd", "J": [15.3, 10.2, 5.1], "integral": 1.02}, {"shift": 2.201, "range": [2.140, 2.262], "mult": "ddd", "J": [15.2, 9.6, 6.9], "integral": 0.99}, {"shift": 1.84, "range": [1.698, 2.140], "mult": "m", "J": [], "integral": 7.17}, {"shift": 1.61, "range": [1.549, 1.698], "mult": "m", "J": [], "integral": 3.18}, {"shift": 1.41, "range": [1.226, 1.549], "mult": "m", "J": [], "integral": 10.81}, {"shift": 1.13, "range": [1.037, 1.226], "mult": "m", "J": [], "integral": 2.06}, {"shift": 1.003, "range": [0.987, 1.037], "mult": "d", "J": [6.4], "integral": 3.18}, {"shift": 0.967, "range": [0.940, 0.987], "mult": "m", "J": [10.8, 3.4], "integral": 0.81}, {"shift": 0.928, "range": [0.860, 0.940], "mult": "s", "J": [], "integral": 2.82}, {"shift": 0.707, "range": [0.630, 0.860], "mult": "s", "J": [], "integral": 2.92}, {"shift": 0.000, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.48}]}
```