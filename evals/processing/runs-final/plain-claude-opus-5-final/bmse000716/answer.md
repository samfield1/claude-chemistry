## Processing

From `acqus`: 499.84 MHz, SW = 6493.5 Hz (12.99 ppm), TD = 19478 (9739 complex pts, AQ = 1.49 s), D2O, `zgcppr` (water presaturation), NS = 16, GRPDLY = 67.986.

Pipeline:
1. **Group delay** – instead of nmrglue's integer truncation I removed the digital-filter delay *exactly*, as a fractional first-order phase of 360·GRPDLY° applied after FT. (The integer version left a messy residual ramp.)
2. **Apodisation / ZF / FT** – EM, LB = 0.3 Hz; zero-fill to 64 k (0.099 Hz/pt); complex FT.
3. **Phasing** – automatic entropy phasing was degenerate here (one giant multiplet envelope), so I fitted 5 isolated multiplets with complex Lorentzians + complex baseline, each with a free phase. The five phases were **exactly linear in frequency** (residuals < 0.5°) → **p0 = 54.9°, p1 = +150.2°**. Baseline afterwards is a flat DC offset (no roll) — a good phase diagnostic.
4. **Baseline** – block-median nodes (peak blocks rejected by local σ) + cubic spline. Residual offset in blank regions = 69 (noise σ = 4756), i.e. 0.00005 of full scale. Max S/N ≈ 28 000.
5. **Referencing** – no `procs`/SR available. The carrier (O1/BF1 = 4.70 ppm) scale puts a very sharp 1.3 Hz singlet at −0.202 ppm, with three 2H multiplets at 0.39/1.58/2.73 in a 9:2:2:2 area ratio → this is the **DSS internal standard**. Setting DSS-CH₃ = 0.000 ppm (+0.202 ppm shift) puts its CH₂'s at 0.593/1.779/2.931 (lit. 0.63/1.76/2.91) ✓. So the presaturation was *not* on O1, and the axis is referenced to DSS.

**Spectrum: `spectrum.png`** (full spectrum + ×100 aliphatic inset, aromatic region with shaded integration regions and integral curves, plus two expansions). ASCII preview:

```
AROMATIC 6.7-8.4                                                       F  H
                                                                    E  |  |
                                                  C                 |  |  ||
        A                                        ^|           D     |^ ||  |      I
        ||                                      |||         ^||   ^||||| ||        |
       ^||^            B                        |||   ^|   ^|||^  |||||| |||      ^|^
^^^^^^^||||^^^^^^^^^^^^|||^^^^^^^^^^^^^^^^^^^^^^|||^^^|||^^^|||||||||||||||||^^^^^^||||^^^
---------------------------+----------------------------------+------------------------
                          8.0                                7.5                   7.0
```

All lines were deconvoluted (Lorentzian, shared-J dd models). Every "doublet" is really a **dd with a ~1.3 Hz meta coupling** (4-line fits cut the residual by 5–15× and brought linewidths down to the intrinsic 1.5–2.0 Hz). Integrals are numerical sums between local minima, normalised so the aromatic envelope = 11 H.

## Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---------|-------------|------|--------|--------------|
| A | 8.271 | 8.206–8.339 | dd | 7.39, 1.33 | 0.82 |
| B | 7.693 | 7.642–7.752 | dd | 8.21, 1.34 | 1.05 |
| C | 7.394 | 7.349–7.442 | dd | 7.62, 1.28 | 1.06 |
| D | 7.307 | 7.276–7.349 | t (dd 7.9, 7.7) | 7.81 | 1.00 |
| E | 7.244 | 7.225–7.276 | dd | 7.96, 1.27 | 1.07 |
| F | 7.199 | 7.164–7.225 | t (app., 2H) | 7.74 | 2.01 |
| G | 7.127 | 7.079–7.164 | t (dd 8.1, 7.5) | 7.80 | 1.06 |
| H | 7.035 | 6.987–7.079 | d (br, dd 8.0, 1.1) | 7.96 | 1.97 |
| I | 6.837 | 6.782–6.892 | t | 7.33 | 0.97 |
| — | 3.700 | 3.672–3.727 | q (trace impurity) | 7.16 | 0.004 |
| — | 2.931 | 2.902–2.962 | t (DSS CH₂SO₃) | 7.9 | 0.012 |
| — | 1.779 | 1.735–1.827 | m (DSS CH₂) | – | 0.011 |
| — | 1.230 | 1.208–1.254 | t (trace impurity) | 7.07 | 0.006 |
| — | 0.593 | 0.557–0.630 | m (DSS SiCH₂) | – | 0.012 |
| — | 0.000 | −0.128–0.112 | s (DSS SiMe₃, ref) | – | 0.042 |

**Notes**
- Peak A integrates to 0.82 H rather than 1.00 (confirmed independently by deconvolution: 432 vs ~560 a.u.). With D1 = 2 s + AQ 1.5 s this is almost certainly incomplete T₁ relaxation, not a baseline artefact — treat it as 1 H.
- The small satellites at 8.240/7.911, 7.659/7.343, 6.471 etc. (0.55 % each, ±79 Hz) are **¹³C satellites** (¹J_CH ≈ 158 Hz), not real peaks — excluded.
- Water is presaturated (a hole at 4.90 ppm); the trace ethyl q/t pair (≈0.2 % ) is a solvent impurity.
- Structural read-out: 2H d + 2H app-t + 1H t (H, F, I) = a mono-substituted *N*-aryl ring; the remaining 6 H form **two d–t–d three-spin sets** (A/D/E and B/G/C) = a 1,8-disubstituted naphthalene. 11 aromatic H total, no aliphatics → consistent with **8-anilinonaphthalene-1-sulfonate (1,8-ANS)**.

```json
{"peaks": [{"shift": 8.271, "range": [8.206, 8.339], "mult": "dd", "J": [7.39, 1.33], "integral": 0.82}, {"shift": 7.693, "range": [7.642, 7.752], "mult": "dd", "J": [8.21, 1.34], "integral": 1.05}, {"shift": 7.394, "range": [7.349, 7.442], "mult": "dd", "J": [7.62, 1.28], "integral": 1.06}, {"shift": 7.307, "range": [7.276, 7.349], "mult": "t", "J": [7.81], "integral": 1.00}, {"shift": 7.244, "range": [7.225, 7.276], "mult": "dd", "J": [7.96, 1.27], "integral": 1.07}, {"shift": 7.199, "range": [7.164, 7.225], "mult": "t", "J": [7.74], "integral": 2.01}, {"shift": 7.127, "range": [7.079, 7.164], "mult": "t", "J": [7.80], "integral": 1.06}, {"shift": 7.035, "range": [6.987, 7.079], "mult": "d", "J": [7.96], "integral": 1.97}, {"shift": 6.837, "range": [6.782, 6.892], "mult": "t", "J": [7.33], "integral": 0.97}, {"shift": 3.700, "range": [3.672, 3.727], "mult": "q", "J": [7.16], "integral": 0.004}, {"shift": 2.931, "range": [2.902, 2.962], "mult": "t", "J": [7.9], "integral": 0.012}, {"shift": 1.779, "range": [1.735, 1.827], "mult": "m", "J": [], "integral": 0.011}, {"shift": 1.230, "range": [1.208, 1.254], "mult": "t", "J": [7.07], "integral": 0.006}, {"shift": 0.593, "range": [0.557, 0.630], "mult": "m", "J": [], "integral": 0.012}, {"shift": 0.000, "range": [-0.128, 0.112], "mult": "s", "J": [], "integral": 0.042}]}
```