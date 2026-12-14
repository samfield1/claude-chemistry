Processed with Mnova (Advised Processing → autophase → Whittaker baseline → solvent/TMS reference, then GSD peak picking and automatic multiplet analysis).

**Referencing decision:** I kept the first (TMS-based) axis. TMS sits at 0.000 ppm with S/N ≈ 10⁸⁴⁸‑level intensity, which is unambiguous; the "satellite" line the tool flagged at 7.55 lies inside a crowded aromatic multiplet and re-referencing on it moved TMS to −0.16 ppm, which is not credible. So shifts below are on the TMS scale.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185349/spectrum.png)

Peak table (integrals rounded to whole H, total 10 aromatic/olefinic H; lines at 7.27 (CHCl₃), 1.88 (H₂O/acetone-region impurity), 6.97 and 0.00 (TMS) excluded as non-compound):

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.24 | 8.31–8.21 | dd | 7.9, 1.8 | 1 |
| 7.94 | 8.01–7.89 | m (2 overlapping d) | ~8 | 2 |
| 7.70 | 7.76–7.67 | ddd | 8.6, 7.1, 1.7 | 1 |
| 7.55 | 7.63–7.49 | m | – | 4 |
| 7.42 | 7.47–7.39 | ddd | 8.1, 7.0, 1.1 | 1 |
| 6.84 | 6.87–6.82 | s | – | 1 |

Notes: the 7.55 envelope is the only region I could not resolve into individual multiplets — it carries ~4 H and overlaps the residual CHCl₃ line at 7.26 only marginally. The 7.70/7.42 ddd pair plus the 8.24 dd is a classic ortho‑disubstituted/fused aromatic ABCD set.

```json
{"peaks": [{"shift": 8.24, "range": [8.31, 8.21], "mult": "dd", "J": [7.9, 1.8], "integral": 1.0}, {"shift": 7.94, "range": [8.01, 7.89], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.70, "range": [7.76, 7.67], "mult": "ddd", "J": [8.6, 7.1, 1.7], "integral": 1.0}, {"shift": 7.55, "range": [7.63, 7.49], "mult": "m", "J": [], "integral": 4.0}, {"shift": 7.42, "range": [7.47, 7.39], "mult": "ddd", "J": [8.1, 7.0, 1.1], "integral": 1.0}, {"shift": 6.84, "range": [6.87, 6.82], "mult": "s", "J": [], "integral": 1.0}]}
```