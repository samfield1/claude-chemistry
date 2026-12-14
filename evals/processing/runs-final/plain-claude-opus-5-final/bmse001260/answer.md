## Processing

**Acquisition (from `acqus`):** 500 MHz (SFO1 = 499.8424 MHz), DMSO‑d6, `zgcppr` (CW presaturation at O1 = **4.750 ppm**, γB₁ ≈ 50 Hz), TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), NS = 8, GRPDLY = 67.98.

Pipeline actually applied:

1. **Digital filter** – dropped the first 68 points of the FID (group delay 67.98); the residual fractional delay was left to the first‑order phase.
2. **Apodisation / FT** – exponential LB = 0.5 Hz, zero‑fill to 64 k, complex FT, spectrum reversed.
3. **Phasing** – PH0 = **+85.6°**, PH1 = **+169.4°**. Fitted by making the isolated multiplets (2.51, 3.37, 4.70, 5.61) symmetric, cross‑checked by minimum‑negative‑lobe optimisation (residual negative energy 3 × 10⁻⁴).
4. **Baseline** – sharp peaks masked (801‑pt median high‑pass, 5σ, dilated), remaining points interpolated and smoothed (147 Hz window), subtracted. This also removes a broad rolling hump (~0.2 % of the tallest line) that sits under 6–8.6 ppm. Baseline offset in blank regions is now < 0.01 % of the tallest peak; σ(noise) ≈ 8.6 × 10³ → S/N ≈ 47 000.
5. **Referencing** – axis as acquired (O1/BF1). DMSO‑d5 comes out at 2.508 and HDO at 3.369, i.e. the axis is only 0.008 ppm (4 Hz) off the DMSO = 2.500 convention; no shift applied.

Plot saved as **`spectrum.png`** (full spectrum with the integral regions shaded + two zooms). Text rendering:

```
FULL SPECTRUM (log intensity, 11 → 0 ppm)
                      # #
                      # ##                                   #
                      ####                ##      #         ##     #
                      ####                ##      #         ##     ##
      #              #####                ##      #         ##     ##
      #            # #####                ##      #         ##     ##
      #            # ######               ##     ###        ##    ####                  #
+------------------------------------------------------------------------------------------+
11     10      9       8       7       6      5       4       3       2       1       0
     10.22       8.1-8.2  7.8-7.9      5.61      4.70      3.37(HDO) 2.51(DMSO)

AROMATIC 8.38 → 7.76 ppm (linear)                 4.6 → 5.7 ppm (linear)
                                     #                                 #
                                    ##                                 #
                               #  ####                              ## #                 #
                             #### ####                              ####         ##       ##
                            ##########                              #####        ## #     ##
                           ############                           ########      ######   ####
+------------------------------------------------+               +----------------------------+
 8.35  8.3  8.25 8.2  8.15 8.1 8.05 8.0 7.95 7.9 7.85 7.8         5.7  5.6 ...  4.8  4.7
```

## Peak table

Integrals are normalised to the clean 1:2:1 triplet at 5.613 ppm = 1.00 H.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---------|-------------|-------|--------|----------|
| 1 | 10.222 | 10.195–10.250 | s | – | 0.01 |
| 2 | 8.616 | 8.598–8.636 | s | – | 0.01 |
| 3 | 8.314 | 8.260–8.370 | m | – | 0.08 |
| 4 | 8.239 | 8.222–8.260 | m | – | 0.03 |
| 5 | **8.154** | 8.105–8.222 | m (≥3 overlapping H; resolved lines 8.128/8.133/8.143/8.159/8.166/8.172/8.177/8.184) | ≈7.8, ≈3.2 | **4.55** |
| 6 | 7.992 | 7.955–8.105 | m | – | 0.06 |
| 7 | **7.907** | 7.852–7.955 | m (outer pair 7.9146/7.8965 + inner lines) | ≈9.0 | **2.70** |
| 8 | **7.820** | 7.785–7.852 | d (broad, unresolved ~1 Hz fine structure) | 8.3 | **1.33** |
| 9 | **5.613** | 5.550–5.680 | t | 5.6 | **1.00** |
| 10 | **4.698** | 4.645–4.760 | d | 5.2 | **0.45**\* |
| 11 | 3.369 | 3.280–3.480 | br s (HDO) | – | 0.95 |
| 12 | 2.508 | 2.455–2.570 | quint (DMSO‑d5) | 1.6 | 0.42 |

\* **Important:** the presaturation was applied at 4.750 ppm, only ~26 Hz from this doublet — it is partially saturated (note the unequal line heights, 54.6 vs 64.9, the low‑field line being closer to the irradiation). Its true integral is **≈2 H**; do not quantify it.

Other notes
- Peaks 1–4, 6 and a few traces (7.74, 7.68, 4.55, 2.64, 2.37, 1.18, 0.07 ppm, each ≤0.01) are impurities and ¹³C satellites (satellites account for ~1.1 % of the main aromatic area).
- Chemically: 5.613 (t, 5.6 Hz) ↔ 4.698 (d, 5.2 Hz) is a classic DMSO **–CH₂–OH** pair (OH 1 H, CH₂ 2 H); the aromatic envelope (7.79–8.22) then integrates to **≈8.6–9 H**, all crowded into 0.4 ppm, i.e. a hydroxymethyl‑substituted polycyclic aromatic. The 8.1–8.2 and 7.85–7.95 clusters are strongly overlapped/second‑order, so only apparent splittings are quoted there.
- Add −0.008 ppm to every shift if you want DMSO‑d5 referenced exactly to 2.500.

```json
{"peaks": [{"shift": 10.222, "range": [10.195, 10.250], "mult": "s", "J": [], "integral": 0.01}, {"shift": 8.616, "range": [8.598, 8.636], "mult": "s", "J": [], "integral": 0.01}, {"shift": 8.314, "range": [8.260, 8.370], "mult": "m", "J": [], "integral": 0.08}, {"shift": 8.239, "range": [8.222, 8.260], "mult": "m", "J": [], "integral": 0.03}, {"shift": 8.154, "range": [8.105, 8.222], "mult": "m", "J": [7.8, 3.2], "integral": 4.55}, {"shift": 7.992, "range": [7.955, 8.105], "mult": "m", "J": [], "integral": 0.06}, {"shift": 7.907, "range": [7.852, 7.955], "mult": "m", "J": [9.0], "integral": 2.70}, {"shift": 7.820, "range": [7.785, 7.852], "mult": "d", "J": [8.3], "integral": 1.33}, {"shift": 5.613, "range": [5.550, 5.680], "mult": "t", "J": [5.6], "integral": 1.00}, {"shift": 4.698, "range": [4.645, 4.760], "mult": "d", "J": [5.2], "integral": 0.45}, {"shift": 3.369, "range": [3.280, 3.480], "mult": "br s", "J": [], "integral": 0.95}, {"shift": 2.508, "range": [2.455, 2.570], "mult": "quint", "J": [1.6], "integral": 0.42}]}
```