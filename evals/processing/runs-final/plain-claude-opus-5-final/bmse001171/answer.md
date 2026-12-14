## Processing

| step | what I did |
|---|---|
| read | Bruker `fid`+`acqus`: TD 32768 (16 384 complex), SW 8012.8 Hz, SFO1 499.8424 MHz, NS 8, CDCl₃, `zgcppr`, GRPDLY 67.98 |
| digital filter | removed Bruker group delay (`remove_digital_filter`) |
| window / FT | exponential LB = 0.5 Hz (compromise: kills the sinc wiggles of the very sharp 1.2 Hz singlets, keeps 3 Hz multiplet structure), zero-fill → 64 k, complex FT (0.122 Hz/pt) |
| phase | coarse automatic search (entropy + negative-area), then refined by measuring the *local* phase of 6 isolated lines (7.27 → 0.00 ppm) and fitting it linearly vs. frequency → **p0 = −82.4°, p1 = −185°**; residual phase of every peak now < 2° |
| baseline | cubic smoothing spline through medians of 17 signal-free windows; residual baseline ≤ ±1×10⁴ vs. noise σ ≈ 3.5×10³ (dynamic range of the spectrum 1.3×10⁵) |
| referencing | TMS (0.0325 ppm raw, identified by its ²⁹Si satellites at ±3.3 Hz, 4.7 %) set to **0.000 ppm**; residual CHCl₃ then falls at 7.274 (so absolute δ is good to ~0.015 ppm) |
| peaks / J | maxima > 100σ, then least-squares fits of Lorentzian multiplet models (centre, linewidth, J's) — rms residuals 1–7 % |
| integrals | straight summation over the ranges below, normalised so the three CH₃ singlets = 9 H. ¹³C satellites (±63 Hz, 1.1 %) are excluded from all ranges |

**Figures written to the work dir:** `spectrum_full.png` (full spectrum + ×7 vertical zoom, integral regions shaded) and `spectrum_zooms.png` (9 expansions). The spectrum is a saturated/aliphatic compound: three sharp CH₃ singlets (2.27, 0.93, 0.69), one O–CH triplet-of-triplets at 3.63, a 21.7 H envelope at 1.14–1.96, no olefinic/aromatic signals (only solvent CHCl₃).

## Peak table

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.274 | 7.245 – 7.305 | s | – | 0.16 *(residual CHCl₃)* |
| 3.629 | 3.572 – 3.688 | tt | 11.0, 4.7 | 0.98 |
| 2.826 | 2.800 – 2.855 | s (w½ 2.1 Hz) | – | 0.81 |
| 2.656 | 2.598 – 2.705 | ddd | 14.9, 11.4, 2.6 | 1.06 |
| 2.266 | 2.220 – 2.312 | s | – | 2.91 |
| ~1.80 | 1.632 – 1.960 | m (unresolved) | – | 8.10 |
| ~1.40 | 1.135 – 1.632 | m (unresolved) | – | 13.56 |
| 0.987 | 0.943 – 1.032 | td | 14.3, 3.6 | 1.38 |
| 0.927 | 0.900 – 0.943 | s | – | 3.01 |
| 0.694 | 0.655 – 0.740 | s | – | 3.08 |
| 0.000 | −0.035 – 0.060 | s | – | 0.36 *(TMS ref.)* |

Notes / caveats
- Integral accuracy ≈ ±3 % (methyl singlets reproduce each other to 8.30/8.58/8.79 ×10⁹ = 3.0 H each). Compound total ≈ 35 H.
- 2.826 measures 0.81 H and is slightly broader than the methyls → most likely an exchangeable OH; 0.987 measures 1.38 H because the td sits on the edge of the 1.14–1.63 envelope (it is almost certainly a 1 H ddd ≈ td, J ≈ 14.3, 14.3, 3.6).
- The 1.14–1.96 region is one continuous envelope with a single baseline-level valley at 1.63, which is where I split it; individual J's there are not extractable.
- Small lines at 2.392/2.139, 1.054/0.801 and 0.850/0.600 ppm are ¹³C satellites (¹J_CH ≈ 126–127 Hz) of the three methyl singlets, not separate resonances.

```json
{"peaks": [{"shift": 7.274, "range": [7.245, 7.305], "mult": "s", "J": [], "integral": 0.16}, {"shift": 3.629, "range": [3.572, 3.688], "mult": "tt", "J": [11.0, 4.7], "integral": 0.98}, {"shift": 2.826, "range": [2.8, 2.855], "mult": "s", "J": [], "integral": 0.81}, {"shift": 2.656, "range": [2.598, 2.705], "mult": "ddd", "J": [14.9, 11.4, 2.6], "integral": 1.06}, {"shift": 2.266, "range": [2.22, 2.312], "mult": "s", "J": [], "integral": 2.91}, {"shift": 1.8, "range": [1.632, 1.96], "mult": "m", "J": [], "integral": 8.1}, {"shift": 1.4, "range": [1.135, 1.632], "mult": "m", "J": [], "integral": 13.56}, {"shift": 0.987, "range": [0.943, 1.032], "mult": "td", "J": [14.3, 3.6], "integral": 1.38}, {"shift": 0.927, "range": [0.9, 0.943], "mult": "s", "J": [], "integral": 3.01}, {"shift": 0.694, "range": [0.655, 0.74], "mult": "s", "J": [], "integral": 3.08}, {"shift": 0.0, "range": [-0.035, 0.06], "mult": "s", "J": [], "integral": 0.36}]}
```