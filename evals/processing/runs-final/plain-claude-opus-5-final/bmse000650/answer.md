## Processing

| step | what I did |
|---|---|
| read | `ng.bruker.read` → 9739 complex points used (TD 19478, rest zero-padding), SW = 6493.5 Hz (12.99 ppm), SFO1 = 499.8423 MHz, D₂O, 298 K, `zgcppr` (water presat), NS 16 |
| digital filter | GRPDLY = 67.986 removed **after** FT (exact fractional-shift correction) – the time-domain `truncate` route left a ~–480° residual linear phase, the post-FT route leaves almost none |
| window / ZF | EM, LB = 0.3 Hz; zero-fill to 64 k (0.099 Hz/pt) |
| FT + phase | automatic entropy-minimisation (ACME + negative-peak penalty): **p0 = +165.7°, p1 = +5.1°**. Checked against per-peak lineshape-symmetry fits (all isolated lines want 150–173°) → consistent, no extra p1 needed |
| baseline | smooth cubic spline through 21 verified signal-free anchor windows (the presat leaves a slow roll of ±5·10⁶). Residual offset in empty regions ≤ 1·10⁴ vs noise 8.3·10³, i.e. flat |
| reference | sharp 2.2 Hz line (DSS/internal std) set to 0.000 ppm (axis shift +0.139 ppm from the acqus carrier) |

Spectrum written to **`spectrum.png`** (full 10.5→–1 ppm trace + three expansions, integrated regions shaded). Text preview:

```
                                                                                        *    *
                                                                                        |    |
                                                                                        |    |
                                                                                      * |    |
                                                                                      | |    |*
                                                                                     *| |    ||
                                                                           **        || |    ||
      *   **                                                      **    ** ||        || |*   ||
      |   ||                                             *       *|| ** || ||        || ||   ||
      |*  ||                                         *   |    *  |||*|| ||*||        || ||   ||
      ||  ||         *                               | **|*   |**||||||*|||||        || ||   ||
      ||  ||         |*                              |*|||| **||||||||||||||| **     ||*||   ||
      ||  ||         ||                             *||||||*|||||||||||||||||*||   **|||||   ||
      ||  ||        *||                             ||||||||||||||||||||||||||||   |||||||   ||*
     *||  ||        |||                             ||||||||||||||||||||||||||||  *|||||||*  |||
   **||| *||      **|||                           **||||||||||||||||||||||||||||* |||||||||**|||**
***|||||*|||    **|||||             **         ***|||||||||||||||||||||||||||||||*||||||||||||||||***
||||||||||||****|||||||*************||*********||||||||||||||||||||||||||||||||||||||||||||||||||||||***
        +            +           +            +            +            +            +            +
       4.0          3.5         3.0          2.5          2.0          1.5          1.0          0.5
                                    delta (ppm), sqrt intensity scale
```
Nothing above 4.1 ppm or below –0.05 ppm (water presat is clean); region 2.35–3.39 ppm is empty.

## Peak table

Integrals normalised to the 0.689 singlet = 3.00 H. Lines are intrinsically broad (4.7 Hz for the methyl singlets, DSS 2.2 Hz) — the molecule aggregates — so only one J is actually resolvable; everything in 1.0–2.3 ppm is a continuous overlapping envelope, divided at local minima.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 4.036 | 4.012–4.075 | br s (W½ 7.0 Hz) | – | 1.02 | H-12 |
| 3.876 | 3.845–3.920 | br s (W½ 8.8 Hz) | – | 0.94 | H-7 |
| 3.457 | 3.400–3.520 | m (tt-like, W½ 22.6 Hz) | unresolved (~11, 4.5) | 1.06 | H-3 |
| 2.243 | 2.185–2.300 | m | – | 1.41 | CH₂ (C-23) |
| 2.083 | 2.005–2.185 | m | – | 3.24 | ring CH/CH₂ |
| 1.883 | 1.790–2.005 | m | – | 3.76 | ring CH/CH₂ |
| 1.733 | 1.675–1.790 | m | – | 4.67 | ring CH/CH₂ |
| 1.600 | 1.535–1.675 | m | – | 3.36 | ring CH/CH₂ |
| 1.495 | 1.435–1.535 | m | – | 2.08 | ring CH/CH₂ |
| 1.377 | 1.315–1.435 | m | – | 4.26 | ring CH/CH₂ |
| 1.259 | 1.190–1.315 | m | – | 1.09 | ring CH/CH₂ |
| 1.070 | 1.012–1.115 | m | – | 0.97 | ring CH |
| 0.982 | 0.950–1.012 | **d** | **5.6** | 3.81 ¹ | 21-CH₃ |
| 0.946 | 0.917–0.950 | m | – | 0.34 | ring CH |
| 0.886 | 0.845–0.917 | s | – | 3.16 | 19-CH₃ |
| 0.689 | 0.655–0.722 | s | – | 3.00 (ref) | 18-CH₃ |
| 0.000 | –0.04–0.04 | s | – | 0.06 | DSS internal ref (9H, dilute) |

¹ the doublet sits on the ring-CH envelope; a two-Lorentzian deconvolution (J = 5.60 Hz, lw 6.1 Hz, centre 0.9823) gives **3.0 H** for the pure doublet, the extra ~0.8 H in the window is overlap. Same fit gives 3.00/3.04 H for the two methyl singlets — good internal consistency.

Notes: total integral 0.65–4.08 ppm = **38.2 H** (expected 36 non-exchangeable H, the excess is broad wings/overlap) and the three CH–O protons come out 1.02 : 0.94 : 1.06 — this is **cholic acid / cholate** (18-CH₃ 0.69 s, 19-CH₃ 0.89 s, 21-CH₃ 0.98 d, H-3 3.46 m, H-7 3.88, H-12 4.04). Weak lines at 0.563/0.812 and 0.761/1.011 ppm are the ¹³C satellites of the two methyl singlets (±~62 Hz, ¹J_CH ≈ 125 Hz), ~0.5 % each — not listed as resonances.

```json
{"peaks": [{"shift": 4.036, "range": [4.012, 4.075], "mult": "br s", "J": [], "integral": 1.02}, {"shift": 3.876, "range": [3.845, 3.92], "mult": "br s", "J": [], "integral": 0.94}, {"shift": 3.457, "range": [3.4, 3.52], "mult": "m", "J": [], "integral": 1.06}, {"shift": 2.243, "range": [2.185, 2.3], "mult": "m", "J": [], "integral": 1.41}, {"shift": 2.083, "range": [2.005, 2.185], "mult": "m", "J": [], "integral": 3.24}, {"shift": 1.883, "range": [1.79, 2.005], "mult": "m", "J": [], "integral": 3.76}, {"shift": 1.733, "range": [1.675, 1.79], "mult": "m", "J": [], "integral": 4.67}, {"shift": 1.6, "range": [1.535, 1.675], "mult": "m", "J": [], "integral": 3.36}, {"shift": 1.495, "range": [1.435, 1.535], "mult": "m", "J": [], "integral": 2.08}, {"shift": 1.377, "range": [1.315, 1.435], "mult": "m", "J": [], "integral": 4.26}, {"shift": 1.259, "range": [1.19, 1.315], "mult": "m", "J": [], "integral": 1.09}, {"shift": 1.07, "range": [1.012, 1.115], "mult": "m", "J": [], "integral": 0.97}, {"shift": 0.982, "range": [0.95, 1.012], "mult": "d", "J": [5.6], "integral": 3.81}, {"shift": 0.946, "range": [0.917, 0.95], "mult": "m", "J": [], "integral": 0.34}, {"shift": 0.886, "range": [0.845, 0.917], "mult": "s", "J": [], "integral": 3.16}, {"shift": 0.689, "range": [0.655, 0.722], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.0, "range": [-0.04, 0.04], "mult": "s", "J": [], "integral": 0.06}]}
```