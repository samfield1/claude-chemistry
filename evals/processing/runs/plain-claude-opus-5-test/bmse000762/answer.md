## Processing

**Acquisition (from `acqus`):** 500.13 MHz (BF1 499.84), SW 6493.5 Hz (12.99 ppm), TD 19478 (9739 complex), NS 16, `zgcppr` (cw presaturation), D2O, 297.9 K, GRPDLY 67.99.

**Pipeline**
1. Read FID, remove Bruker digital filter (group‑delay).
2. Apodise: EM 0.5 Hz × cosine window (the cosine kills FID‑end discontinuity without broadening much), zero‑fill to 64 k, FT.
3. **Phase:** `autops`/ACME failed here — it locked onto a false minimum (the 68‑point group delay leaves a ~0.85‑rotation *first‑order* phase, so the entropy surface is riddled with minima). I instead measured the apex phase of 6 isolated lines and least‑squares fitted a linear ramp → **PH0 = +67°, PH1 = +308°** (residuals ±2°, lineshapes then pure absorption, dispersive tails ≈1°).
4. **Baseline:** asymmetric least squares (λ = 3·10⁵, p = 0.002) + a second masked node‑median pass. This was needed: the raw spectrum has a broad distortion reaching −20 % of peak height around 7.6–7.7 ppm. Signal‑free windows now sit at 0 ± 1σ.
5. **Referencing:** the sample contains **DSS** — I found all four of its signals (9H singlet + 3 CH₂ multiplets at 0.62/1.76/2.90). Setting the Si(CH₃)₃ singlet to 0.000 required SR = **+0.149 ppm (+74 Hz)**; the three DSS CH₂ shifts then match literature exactly, and the presat hole/residual HDO lands at 4.85 ppm. S/N (TMS reference line) ≈ 2000:1; noise σ = 3.4·10³.

Figures written to `spectrum.png` (full + insets) and `zooms.png`. ASCII preview (intensity^0.35, so small peaks are visible):

```
                                                #                         FULL
                                                #
                                                #        <- 3.667 (s, huge)
                                                #    ##
                                                #    ##
        #                                       #    ##
       ### #                                    #    ##
       #######                               ##### ######                    #
      ##########                  ######    ###############   #   ##  #  ## ####
+---------+---------+---------+---------+---------+---------+---------+--------+
8.6       7.6       6.6       5.5       4.5       3.5       2.5       1.4    0.4   ppm
   aromatics          HDO(presat)   3.67/3.15/3.01        DSS 2.90/1.76/0.62/0.00
```

```
AROMATIC 7.83 -> 7.33 ppm                     ALIPHATIC 3.75 -> 2.95 ppm
                     ##                                #
            #        #####                             #
         # ###       #####                     #        #
        ######      ###### ##                  #        #              ##     #
       ########   ######## ##                  ##       #              ##     ##
     ########## ########## ##        #######   ###      #              ###   ###
 ############################   ##############  ##  ##########  ########### #####
7.77   7.69    7.60   7.53  7.39        3.81 3.67     3.52  3.29   3.15  3.01
 dd    m(2H)    minor peaks  d           sat   s       sat   sat     s     s
```

## Peak table

Integrals normalised to the clean **7.768 dd = 1.00** (≡1 H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | S/N | note |
|---|---|---|---|---|---|---|
| 7.933 | 7.915–7.955 | d | 8.8 | 0.007 | 106 | ¹³C satellite of 7.768 (¹J=165 Hz) |
| 7.861 | 7.850–7.872 | s | – | 0.040 | 678 | minor component |
| **7.768** | 7.746–7.792 | **dd** | **8.6, 2.3** | **1.000** | 14710 | 1,2,4‑type ring H |
| **7.694** | 7.666–7.723 | **m** | ~8.6, ~3.9 | **1.601** | 23092 | ≥2 overlapping multiplets (~2 H) |
| 7.599 | 7.583–7.620 | d | 8.3 | 0.233 | 2126 | minor |
| 7.565 | 7.555–7.575 | s | – | 0.120 | 2023 | minor |
| 7.526 | 7.496–7.554 | m | ~8.5 | 0.308 | 1940 | minor, two overlapping d |
| **7.391** | 7.370–7.412 | **d** | **8.2** | **0.739** | 13152 | |
| 7.316 | 7.304–7.328 | s | – | 0.061 | 848 | minor |
| 7.222 | 7.202–7.242 | d | 8.1 | 0.062 | 602 | minor |
| 4.85 | 4.55–5.12 | br s | – | 0.278 | 491 | residual HDO (presaturated) |
| 3.811 | 3.798–3.824 | d | – | 0.113 | 2763 | ¹³C satellite of 3.667 |
| **3.667** | 3.630–3.705 | **s** | – | **8.224** | 434280 | ¹J(CH) = 146 Hz |
| 3.519 | 3.506–3.532 | d | – | 0.050 | 1970 | ¹³C satellite of 3.667 |
| 3.287 | 3.275–3.300 | d | – | 0.044 | 988 | ¹³C satellite of 3.149 |
| **3.149** | 3.126–3.174 | **s** | – | **2.331** | 105020 | ¹J(CH) = 138 Hz |
| **3.006** | 2.982–3.030 | **s** | – | **2.323** | 104429 | ¹J(CH) = 142 Hz |
| 2.903 | 2.878–2.930 | t | 8.0 | 0.022 | 253 | DSS CH₂SO₃ (2H) |
| 2.864 | 2.852–2.877 | d | – | 0.012 | 551 | ¹³C satellite of 3.006 |
| 2.249 | 2.218–2.258 | m | – | 0.004 | 152 | trace |
| 1.757 | 1.712–1.802 | m | – | 0.011 | 120 | DSS CH₂ (2H) |
| 0.622 | 0.592–0.652 | m | ~8.4 | 0.012 | 152 | DSS CH₂ (2H) |
| 0.078 | 0.066–0.092 | s | – | 0.008 | 114 | trace |
| 0.000 | −0.022–0.022 | s | – | 0.050 | 2063 | DSS Si(CH₃)₃, 9 H (reference) |

**Reading the numbers**
- The sample is **not a single clean compound**. Calibrating on DSS (9 H), the aromatic set (7.77/7.69/7.39) and the two sharp methyl‑like singlets (3.149, 3.006 — exactly 1:1, each with ¹³C satellites at ¹J ≈ 138–142 Hz, i.e. sp³ C–H) fit a species with ~3–4 ArH and 2 × 3H; the giant singlet at 3.667 (¹J = 146 Hz) is ~3.5× either methyl and is a separate co‑solute/impurity. Several weaker aromatic multiplets (7.86, 7.60, 7.565, 7.53, 7.32, 7.22, each 5–30 % of the main lines) belong to further minor components.
- The 7.666–7.723 envelope cannot be decomposed reliably (≥4 lines, spacings 3.9/4.0/8.6 Hz, strong roofing with the 7.768 dd ⇒ second‑order AB character), so it is reported as **m**.
- **Caveat on quantitation:** D1 = 2 s + AQ 1.5 s (3.5 s recycle) with a 90° pulse, so integrals are semi‑quantitative between different sites (slow‑T1 singlets under‑integrate). The 7.6–7.7 baseline distortion leaves a ±4 % uncertainty on the two strongest aromatic multiplets.

```json
{"peaks": [{"shift": 7.933, "range": [7.915, 7.955], "mult": "d", "J": [8.8], "integral": 0.007}, {"shift": 7.861, "range": [7.85, 7.872], "mult": "s", "J": [], "integral": 0.04}, {"shift": 7.768, "range": [7.746, 7.792], "mult": "dd", "J": [8.6, 2.3], "integral": 1.0}, {"shift": 7.694, "range": [7.666, 7.723], "mult": "m", "J": [8.6, 3.9], "integral": 1.601}, {"shift": 7.599, "range": [7.583, 7.62], "mult": "d", "J": [8.3], "integral": 0.233}, {"shift": 7.565, "range": [7.555, 7.575], "mult": "s", "J": [], "integral": 0.12}, {"shift": 7.526, "range": [7.496, 7.554], "mult": "m", "J": [8.5], "integral": 0.308}, {"shift": 7.391, "range": [7.37, 7.412], "mult": "d", "J": [8.2], "integral": 0.739}, {"shift": 7.316, "range": [7.304, 7.328], "mult": "s", "J": [], "integral": 0.061}, {"shift": 7.222, "range": [7.202, 7.242], "mult": "d", "J": [8.1], "integral": 0.062}, {"shift": 4.85, "range": [4.55, 5.12], "mult": "br s", "J": [], "integral": 0.278}, {"shift": 3.811, "range": [3.798, 3.824], "mult": "d", "J": [], "integral": 0.113}, {"shift": 3.667, "range": [3.63, 3.705], "mult": "s", "J": [], "integral": 8.224}, {"shift": 3.519, "range": [3.506, 3.532], "mult": "d", "J": [], "integral": 0.05}, {"shift": 3.287, "range": [3.275, 3.3], "mult": "d", "J": [], "integral": 0.044}, {"shift": 3.149, "range": [3.126, 3.174], "mult": "s", "J": [], "integral": 2.331}, {"shift": 3.006, "range": [2.982, 3.03], "mult": "s", "J": [], "integral": 2.323}, {"shift": 2.903, "range": [2.878, 2.93], "mult": "t", "J": [8.0], "integral": 0.022}, {"shift": 2.864, "range": [2.852, 2.877], "mult": "d", "J": [], "integral": 0.012}, {"shift": 2.249, "range": [2.218, 2.258], "mult": "m", "J": [], "integral": 0.004}, {"shift": 1.757, "range": [1.712, 1.802], "mult": "m", "J": [], "integral": 0.011}, {"shift": 0.622, "range": [0.592, 0.652], "mult": "m", "J": [8.4], "integral": 0.012}, {"shift": 0.078, "range": [0.066, 0.092], "mult": "s", "J": [], "integral": 0.008}, {"shift": 0.0, "range": [-0.022, 0.022], "mult": "s", "J": [], "integral": 0.05}]}
```