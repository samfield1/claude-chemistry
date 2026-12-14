## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: ¹H, **600.20 MHz** (BF1 600.2), D₂O, `zgpr` (water presat), TD = 65536, SW = 9.847 ppm / 5910.17 Hz, NS = 1, AQ = 5.54 s, TE 298 K |
| digital filter | removed (GRPDLY = 67.986, non‑truncated fractional shift) |
| window / FT | 0.3 Hz exponential (LB), zero‑fill to 64 k, FT, spectrum reversed |
| phase | p0/p1 from complex‑Lorentzian fits of 6 resolved multiplets → φ(ν) = 138.5° − 0.01369·ν(Hz) (≈ p0 59°, p1 +81°); residual scatter ±3°, no negative lobes left |
| baseline | signal mask + node/median baseline, smoothed. Blank regions flat to <0.01 % of the tallest peak; noise = 0.029 % of tallest peak |
| referencing | carrier O1 = 2822 Hz = 4.702 ppm sits on the presaturated HDO line → shifts quoted vs **HDO = 4.70 ppm** |

Plot written to **`spectrum_1H.png`** (full spectrum + 2.90–4.80 expansion with integral regions shaded). Text preview of the expansion:

```
   4.80                                      δ (ppm)                                  2.90
                                                                          ^  ^^^      ^
                                                                          |  |||      |
                               ^                                          |  |||      |^
                              ||                                          |  |||      ||
                              ||                                          |  |||      ||       ^
        ^                     ||                                    ^    ^|  |||      |||     ^|         ^^
        |                     ||                                   ||   |||  |||^^    |||     |||        ||
        |^                    ||                                   ||   |||  |||||    |||     |||        ||
   ^^^^^|||^^^^^^^^^^^^^^^^^^^||^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||^^^|||||||||||^||||||^^^|||||^^^|^^||||^^^
   +---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+------
   4.8      4.6      4.4      4.3      4.1      3.9      3.7      3.6      3.4      3.2      3.0
        HDO            (13C sat)                      H6a   H6b OMe×4   H5  OMe H3   H4        H2
                     H1 (d)
```

All signal lies between 2.95 and 4.73 ppm; nothing in the aromatic/aliphatic regions.

## Peak table

Integrals normalised so that the five sharp singlets = 3.00 H each (they agree internally to ±2 %, the best internal standard here). Values for H‑5 and H‑3 come from lineshape deconvolution because they sit on the wings of the giant OCH₃ singlets.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 4.700 | 4.66–4.74 | s (br, distorted) | – | *not integrated* | residual HDO (presaturated) |
| 4.302 | 4.283–4.322 | d | 7.9 | 1.01 | H‑1 (β, ¹J_CH ≈ 160 Hz from satellites at 4.44/4.17) |
| 3.658 | 3.636–3.680 | dd | 11.2, 2.1 | 1.03 | H‑6a |
| 3.555 | 3.534–3.578 | dd | 11.4, 5.4 | 0.90 | H‑6b |
| 3.546 | 3.540–3.553 | s | – | 3.00 | OCH₃ |
| 3.491 | 3.485–3.497 | s | – | 2.98 | OCH₃ |
| 3.470 | 3.464–3.477 | s | – | 2.98 | OCH₃ |
| 3.458 | 3.452–3.464 | s | – | 3.07 | OCH₃ |
| 3.437 | 3.416–3.458 | ddd | 9.9, 5.3, 2.1 | 1.28 | H‑5 |
| 3.327 | 3.320–3.334 | s | – | 2.96 | OCH₃ |
| 3.314 | 3.294–3.336 | t (dd) | 9.2 | 1.25 | H‑3 |
| 3.169 | 3.147–3.191 | t | 9.6 | 1.14 | H‑4 |
| 2.988 | 2.966–3.010 | dd | 9.4, 7.9 | 1.00 | H‑2 |

**Notes / caveats**

- Σ ≈ 22.6 H → the pattern is unambiguously **5 × OCH₃ (3 H) + 7 × CH (1 H) = 22 H**. Single‑scan data with presaturation and severe overlap in 3.42–3.56 ppm; integral accuracy ≈ ±10 % (H‑5 and H‑3 read ~20 % high because they lie under the Lorentzian wings of the 95 %-intensity OCH₃ lines — treat both as 1 H).
- Linewidths 1.1–1.8 Hz; J values reproducible to ±0.1 Hz from line spacings.
- The J network (J₁,₂ 7.9; J₂,₃ 9.4; J₃,₄ 9.2; J₄,₅ 9.9; J₅,₆b 5.4; J₅,₆a 2.1; J₆a,₆b 11.3) is an all‑*trans*-diaxial β‑gluco pyranose: data are fully consistent with **methyl 2,3,4,6-tetra-O-methyl-β-D-glucopyranoside**.
- Weak lines at 3.609/3.588/3.576/3.374/3.347/3.205 (0.3–0.7 %) are the ¹³C satellites of the OCH₃ singlets (¹J_CH ≈ 141 Hz); 4.441/4.428 and 4.171/4.158 are the H‑1 satellites. Trace unassigned impurities (<1 % total) near 3.06, 2.85–2.90 and 3.78–3.85.

```json
{"peaks": [{"shift": 4.302, "range": [4.283, 4.322], "mult": "d", "J": [7.9], "integral": 1.01}, {"shift": 3.658, "range": [3.636, 3.680], "mult": "dd", "J": [11.2, 2.1], "integral": 1.03}, {"shift": 3.555, "range": [3.534, 3.578], "mult": "dd", "J": [11.4, 5.4], "integral": 0.90}, {"shift": 3.546, "range": [3.540, 3.553], "mult": "s", "J": [], "integral": 3.00}, {"shift": 3.491, "range": [3.485, 3.497], "mult": "s", "J": [], "integral": 2.98}, {"shift": 3.470, "range": [3.464, 3.477], "mult": "s", "J": [], "integral": 2.98}, {"shift": 3.458, "range": [3.452, 3.464], "mult": "s", "J": [], "integral": 3.07}, {"shift": 3.437, "range": [3.416, 3.458], "mult": "ddd", "J": [9.9, 5.3, 2.1], "integral": 1.28}, {"shift": 3.327, "range": [3.320, 3.334], "mult": "s", "J": [], "integral": 2.96}, {"shift": 3.314, "range": [3.294, 3.336], "mult": "t", "J": [9.2], "integral": 1.25}, {"shift": 3.169, "range": [3.147, 3.191], "mult": "t", "J": [9.6], "integral": 1.14}, {"shift": 2.988, "range": [2.966, 3.010], "mult": "dd", "J": [9.4, 7.9], "integral": 1.00}]}
```