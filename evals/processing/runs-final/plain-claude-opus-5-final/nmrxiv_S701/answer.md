## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: 600.13 MHz ¹H, CDCl₃, `zg30`, TD = 65536 (32768 complex), SW = 12019.2 Hz (20.03 ppm), NS = 16, AQ = 2.7 s |
| digital filter | removed group delay (GRPDLY = 76) |
| window / FT | first point ×0.5, exponential 0.3 Hz, zero-fill to 128 k, complex FT, reverse |
| phase | p0 = −26.4°, p1 = −103.7° (entropy/ACME minimisation, verified on the isolated CHCl₃ line and the two sharp CH₃ singlets → residual phase 0.0 ± 0.4°) |
| baseline | signal-free points masked (5σ + 400-pt dilation, 81 % of the axis), 5th-order polynomial subtracted |
| reference | residual CHCl₃ set to 7.26 ppm (axis was off by −0.024 ppm) |
| FID quality | FID fully decayed (no truncation wiggles); CHCl₃ FWHM 0.83 Hz, S/N ≈ 1.7 × 10⁴ |

Figure saved as **`spectrum_final.png`** (full spectrum + aliphatic zoom with integral regions shaded). Text rendering:

```
FULL  (vertical clipped to 4 % of tallest line)
                                                                 ^^   ^ ^^^ ^ ^
                                                                 ||   | ||| | |
                                                                 ||   |^||| | |
              CHCl3                                              ||   ||||| | |
                                                                 ||   ||||| | |
              ^                                                  ||   |||||||||^
^^^^^^^^^^^^^^|^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^||||^^|||||||||||^^^^^^^
+---------+---------+---------+---------+---------+---------+---------+---------+---------
8.4       7.6       6.8       6.1       5.3       4.5       3.7       2.9       2.1    0.6 ppm

ALIPHATIC 2.25 → 0.85 ppm, ×15 vertical zoom
                     ^                           ^^^         ^^^     ^            ^^             ^^
                     |                           |||         |||     |^           ||             ||
                   ^|||^                        ||||        |||||    ||           ||             ||
                   |||||                       ^||||        |||||   ^||          |||             ||
                  ^|||||                      ^|||||       |||||||  |||   ^      ||||      ^    ^||       ^
^^^^^^^|||^^^^^^|||||||||^^^^^^^^^^^^^^^^^^^||||||||||^^^|||||||||^^||||^^||^^|||||||||^^|^|^^|||||||^^^^||^^^
+---------+---------+---------+---------+---------+---------+---------+---------+---------+---------+--------
2.2       2.1       2.0       1.9       1.7       1.6       1.5       1.4       1.2       1.1       1.0 ppm
```

The whole spectrum consists of the 0.9–2.1 ppm aliphatic envelope plus residual CHCl₃ — no olefinic, aromatic, O–CH or carbonyl-α resonances above 10σ.

## Peaks, integrals, multiplicity

Integrals normalised to the sharp CH₃ singlet at 0.98 ppm = 3H; the sum of all analyte signals is 18.0 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 1.95 | 2.046–1.876 | m | – (apparent spacings ≈ 8.6, 5.9, 2.5) | 2.07 → **2 H** |
| 1.60 | 1.724–1.504 | m | – (apparent ≈ 8.5, 7.2, 6.4) | 2.15 → **2 H** |
| 1.42 | 1.498–1.368 | m | – (apparent ≈ 10.1, 8.6) | 4.01 → **4 H** |
| 1.34 | 1.366–1.298 | m | – (envelope ≈ 14 Hz wide, unresolved) | 0.97 → **1 H** |
| 1.17 | 1.221–1.126 | s (2 coincident CH₃, FWHM 2.6 Hz) | – | 5.93 → **6 H** |
| 0.98 | 1.031–0.931 | s (CH₃, FWHM 1.7 Hz) | – | 3.00 → **3 H** |
| 2.12 | 2.134–2.101 | s | – | 0.07 (trace impurity) |
| 4.63 | 4.648–4.616 | s (br) | – | 0.01 (trace impurity) |
| 7.26 | 7.301–7.221 | s | – | 0.01 (residual CHCl₃, solvent) |

Notes:
- The four CH/CH₂ envelopes are genuinely overlapped second-order multiplets — individual lines are 2–3 Hz wide and the sub-peaks do not form a self-consistent first-order pattern, so no J can be quoted reliably; the figures in brackets are the largest apparent line spacings (typical ³J/²J of 8–13 Hz).
- The small lines at 0.90, 1.07/1.09 and 1.27 ppm are the ¹³C satellites (±62 Hz, ¹J_CH ≈ 125 Hz) of the two methyl singlets, not separate signals — they are excluded from the integrals.
- The 1.17 ppm singlet integrates to exactly 2× the 0.98 ppm methyl and is slightly broader (2.6 vs 1.7 Hz), consistent with two nearly isochronous (gem-dimethyl-type) methyls.
- Pattern overall: 3 × CH₃ singlets on quaternary carbons (9 H) + 9 aliphatic CH/CH₂ protons, all 1.3–2.05 ppm → a saturated, fully aliphatic (poly)cyclic skeleton, 18 H total.

```json
{"peaks": [{"shift": 1.95, "range": [1.876, 2.046], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.6, "range": [1.504, 1.724], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.42, "range": [1.368, 1.498], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.34, "range": [1.298, 1.366], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.17, "range": [1.126, 1.221], "mult": "s", "J": [], "integral": 6.0}, {"shift": 0.98, "range": [0.931, 1.031], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.12, "range": [2.101, 2.134], "mult": "s", "J": [], "integral": 0.07}, {"shift": 4.63, "range": [4.616, 4.648], "mult": "s", "J": [], "integral": 0.01}, {"shift": 7.26, "range": [7.221, 7.301], "mult": "s", "J": [], "integral": 0.01}]}
```