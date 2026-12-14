## Processing

| step | what I did |
|---|---|
| read | `fid` = 32768 pts (16384 complex), SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.842349 MHz, NS = 32, CD₃OD, 298 K |
| digital filter | Bruker group delay GRPDLY = 67.98 pts removed by a **full-precision** (fractional) frequency-domain circular shift, wrapped pre-echo points zeroed, DC offset removed |
| apodize / FT | exponential LB = 0.5 Hz, zero-fill 16 k → 64 k, FT (0.122 Hz/pt) |
| phase | fitted complex Lorentzians to 8 multiplets → line phase is strictly linear in frequency (residuals < 7°) ⇒ **PH0 = −285.2°, PH1 = +187.1°** (the big PH1 is the residual fractional group delay) |
| baseline | airPLS (λ = 5·10⁸) on the real part; blank region 7.8–9.0 ppm is flat, S/N ≈ 5.6·10⁴ |
| reference | TMS → 0.000 ppm; this self-consistently puts CD₃OD at 3.3063 and HOD at 4.905 ✔ |

Figure written to **`spectrum.png`** (full spectrum with shaded integral regions + 6 zoom panels). Quick text view:

```
                                                                                      #
                                                                                      #            <- 0.93
                                                                                      #
        # #                                                  #                  #     #
        # #                                           #      ##              #  #     #
        # #                     #                     #      ##             ## ##     #
        # #                     #                     #      ##             ## ##     #
        # #                     #             #      ##      ## #      #    ## ##   #####      #
    ##########                 ###            #   # ### #  ######      ##  ######## #####      #
--------------------------------------------------------------------------------------------------
    7             6            5            4             3            2             1            0   ppm
```

**Lineshape detail:** the two aromatic clusters are *not* first-order `dd`s. Their line spacings (J, D−J, J) **and** intensities (outer/inner = 0.61 and 0.27) match the exact 2-spin AB expression (D−J)/(D+J) to ~3 %; an equal-intensity `dd` model fits 13× (6.69) and 100× (6.51) worse. So each is a genuine **AB quartet = 2 H**, with true shifts recovered from the AB fit.

## Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| 1 | 6.6926 (AB: 6.7018 / 6.6834, Δν 9.2 Hz) | 6.640–6.740 | AB q (2 × d) | 2.3 | 1.78 → **2 H** |
| 2 | 6.5122 (AB: 6.5163 / 6.5081, Δν 4.1 Hz) | 6.465–6.562 | AB q (2 × d) | 2.9 | 1.64 → **2 H** |
| 3 | 2.7713 | 2.753–2.810 | t | 7.3 | 2.26 → **2 H** |
| 4 | 2.7337 | 2.690–2.753 | t | 7.8 | 2.12 → **2 H** |
| 5 | 1.6267 | 1.555–1.700 | m (overlapping quintets, J ≈ 7.4) | – | 4.19 → **4 H** |
| 6 | 1.3962 | 1.300–1.480 | m | – | 6.08 → **6 H** |
| 7 | 0.9331 | 0.870–1.000 | t | 7.2 | 5.80 → **6 H** |
| s | 4.9069 | 4.80–5.00 | br s (HOD) | – | 0.75 |
| s | 3.3077 | 3.25–3.36 | quint (CD₂HOD) | 1.6 | 1.59 |
| r | 0.0000 | −0.05–0.05 | s (TMS ref) | – | 0.10 |

Integral scale set by one least-squares factor against the nominal counts (total 24 H). Notes: the aromatic AB's read ~11 % low versus CH₃ — expected partial saturation (recycle = D1 + AQ = 4.0 s). ¹³C satellites (±62 Hz, 0.55 %) are visible on every main line (e.g. 1.055/0.806, 2.895/2.644) and were excluded; trace impurities at 3.90, 2.68, 2.58, 2.04/2.01 are each < 1 %.

Structurally the pattern (**two** near-degenerate meta/heteroaryl-coupled 2 H AB systems, **two** benzylic triplets, 6 H of CH₃) says the sample is not a single symmetric compound — it behaves like a ~1:1 pair of close homologues (chains differing by one CH₂, which is exactly what makes 1.63 : 1.39 : 0.93 come out 4 : 6 : 6).

```json
{"peaks": [{"shift": 6.6926, "range": [6.640, 6.740], "mult": "AB q", "J": [2.3], "integral": 2.0}, {"shift": 6.5122, "range": [6.465, 6.562], "mult": "AB q", "J": [2.9], "integral": 2.0}, {"shift": 2.7713, "range": [2.753, 2.810], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 2.7337, "range": [2.690, 2.753], "mult": "t", "J": [7.8], "integral": 2.0}, {"shift": 1.6267, "range": [1.555, 1.700], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.3962, "range": [1.300, 1.480], "mult": "m", "J": [], "integral": 6.0}, {"shift": 0.9331, "range": [0.870, 1.000], "mult": "t", "J": [7.2], "integral": 6.0}, {"shift": 4.9069, "range": [4.80, 5.00], "mult": "br s", "J": [], "integral": 0.75}, {"shift": 3.3077, "range": [3.25, 3.36], "mult": "quint", "J": [1.6], "integral": 1.59}, {"shift": 0.0, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.1}]}
```