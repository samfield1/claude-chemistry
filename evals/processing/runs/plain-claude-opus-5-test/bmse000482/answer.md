## Processing

Read `fid` + `acqus` with nmrglue (TD 32768, SW 7002.8 Hz, SFO1 499.8423 MHz, DIGMOD digital, DECIM 24/DSPFVS 12 → group delay 70.17 pts).

1. **Digital-filter / group-delay removal** (`remove_digital_filter`, truncate).
2. **Apodisation** EM, LB = 0.3 Hz; **zero-fill** to 64 k; first point ×0.5.
3. **FT** + reverse → 11.71 … –2.30 ppm (carrier 4.701 ppm).
4. **Phasing**: autops/ACME gave (104, –146); I refined it by least-squares fitting the apex phases of four isolated strong lines → **p0 = +100.8°, p1 = –136.7°** (residual phase errors ≤ 3° across 0.7–5.8 ppm).
5. **Baseline**: peak mask from a smoothed running-minimum residual (4σ, dilated 0.06 ppm), then a cubic LSQ-spline (knots every 0.15 ppm) through the peak-free points. Blank-region offset/σ afterwards: ≈ 0 / ~0.8 k vs. 3.0 × 10⁷ tallest peak.
6. **Referencing**: no `procs`/SR available, so I used the sharp 1.5 Hz singlet found at 0.0176 ppm (TMS) → shift −0.0176 ppm. This simultaneously puts the small 7.29 ppm singlet where residual CHCl₃ belongs, so the sample is in **CDCl₃**, not D₂O as `acqus` claims.

**Spectrum:** saved as `spectrum_bmse000482.png` (full spectrum + 6 insets, integration windows shaded). ASCII overview (√-intensity):

```
  7.28 |##########         CHCl3
  5.73 |#########################          H-4
  2.58-2.03 |#### … ###################################################  (2.13 = 21-CH3)
  1.88-1.43 |#################################
  1.18 |##################################################################  19-CH3
  1.08-0.93 |###############
  0.68 |#################################################################  18-CH3
  0.00 |###########        TMS
```

This is **progesterone** (3 methyl singlets 0.67/1.19/2.13, olefinic H-4 at 5.74, H-17 triplet J = 9 Hz, 30 H total).

## Peak table

Integrals normalised so the whole aliphatic envelope (0.50–2.62 ppm) + H-4 = 30 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---------|-------------|------|--------|--------------|------------|
| 1 | 0.000 | −0.015…0.015 | s | – | 0.06 | TMS (ref) |
| 2 | 0.670 | 0.500…0.720 | s | – | 3.20 | 18‑CH₃ |
| 3 | 1.02 | 0.930…1.110 | m | – | 2.07 | CH/CH₂ |
| 4 | 1.191 | 1.110…1.230 | s + m | – | 4.24 | 19‑CH₃ (3H) + 1H m |
| 5 | 1.30 | 1.230…1.390 | m | – | 0.92 | CH₂ |
| 6 | 1.45 | 1.390…1.500 | m | – | 1.97 | CH₂ |
| 7 | 1.55 | 1.500…1.600 | m | – | 1.00 | CH₂ |
| 8 | 1.70 | 1.600…1.800 | m | – | 4.05 | CH₂ |
| 9 | 1.87 | 1.800…1.950 | m | – | 1.03 | CH₂ |
| 10 | 2.03 | 1.950…2.100 | m | – | 1.90 | CH₂ |
| 11 | 2.128 | 2.100…2.165 | s | – | 2.72 | 21‑CH₃ (acetyl) |
| 12 | 2.22 | 2.165…2.270 | m | – | 1.10 | CH₂ |
| 13 | 2.32 | 2.270…2.380 | m | – | 2.09 | H‑2/H‑6 |
| 14 | 2.44 | 2.380…2.500 | m | – | 1.94 | H‑2/H‑6 |
| 15 | 2.541 | 2.500…2.620 | t | 9.0 | 1.03 | H‑17 |
| 16 | 5.737 | 5.700…5.880 | s (br, w½ 4 Hz) | – | 0.82 | H‑4 |
| 17 | 7.288 | 7.270…7.320 | s | – | 0.06 | CHCl₃ |

Notes / caveats: only 4 transients, so S/N limits weak lines; the presat/digital-filter leaves a broad dispersive pedestal under the strongest lines, which is why H‑4 reads 0.82 instead of 1.00 and 21‑CH₃ 2.7 instead of 3.0 (±10 % on individual integrals). Everything from 0.93–2.62 ppm is a heavily overlapped steroid CH/CH₂ envelope — the bins above are valley-to-valley, and no reliable individual J's can be extracted there (observed line spacings are 2–11 Hz).

```json
{"peaks": [{"shift": 0.000, "range": [-0.015, 0.015], "mult": "s", "J": [], "integral": 0.06}, {"shift": 0.670, "range": [0.500, 0.720], "mult": "s", "J": [], "integral": 3.20}, {"shift": 1.02, "range": [0.930, 1.110], "mult": "m", "J": [], "integral": 2.07}, {"shift": 1.191, "range": [1.110, 1.230], "mult": "s+m", "J": [], "integral": 4.24}, {"shift": 1.30, "range": [1.230, 1.390], "mult": "m", "J": [], "integral": 0.92}, {"shift": 1.45, "range": [1.390, 1.500], "mult": "m", "J": [], "integral": 1.97}, {"shift": 1.55, "range": [1.500, 1.600], "mult": "m", "J": [], "integral": 1.00}, {"shift": 1.70, "range": [1.600, 1.800], "mult": "m", "J": [], "integral": 4.05}, {"shift": 1.87, "range": [1.800, 1.950], "mult": "m", "J": [], "integral": 1.03}, {"shift": 2.03, "range": [1.950, 2.100], "mult": "m", "J": [], "integral": 1.90}, {"shift": 2.128, "range": [2.100, 2.165], "mult": "s", "J": [], "integral": 2.72}, {"shift": 2.22, "range": [2.165, 2.270], "mult": "m", "J": [], "integral": 1.10}, {"shift": 2.32, "range": [2.270, 2.380], "mult": "m", "J": [], "integral": 2.09}, {"shift": 2.44, "range": [2.380, 2.500], "mult": "m", "J": [], "integral": 1.94}, {"shift": 2.541, "range": [2.500, 2.620], "mult": "t", "J": [9.0], "integral": 1.03}, {"shift": 5.737, "range": [5.700, 5.880], "mult": "s", "J": [], "integral": 0.82}, {"shift": 7.288, "range": [7.270, 7.320], "mult": "s", "J": [], "integral": 0.06}]}
```