## Processing

**Acquisition (from `acqus`)**: 1H, 499.842 MHz (BF1 499.84), CDCl₃, 298 K, TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), O1 = 2349.25 Hz, NS = 32, GRPDLY = 67.984 (DQD digital filter).

Pipeline actually applied:

1. **FT** – exponential apodization LB = 0.2 Hz (natural linewidths are only 0.7–0.9 Hz, so minimal broadening), zero‑fill 16k → 64k (0.122 Hz/pt), complex FT, reverse.
2. **Phase** – the Bruker group delay was removed as a first‑order phase, ‑360 × 67.984 = ‑24474.3°; the residual phase was then fitted by weighted least squares on 9 isolated lines spread over the whole sweep → **p0 = +68.6°, p1(total) = ‑24291.2°** (residual p1 = +183.1°). Weighted RMS phase error over those lines = 6.6°; all multiplets come out symmetric and absorptive.
3. **Baseline** – airPLS (asymmetric penalized least squares, λ = 1e7) on the real spectrum; residual offset in signal‑free windows is at the noise level. (The raw spectrum had a ~1 %‑of‑max negative roll, so this matters for the integrals.)
4. **Referencing** – TMS → 0.000 ppm (shift ‑0.040 ppm). Check: residual CHCl₃ lands at **7.265 ppm** ✓. S/N ≈ 1.4 × 10⁵.

Plot written to **`spectrum.png`** (full spectrum + olefinic and aliphatic insets). Text preview (intensity^0.33 so small peaks are visible; the 2.555 line is the full‑height one):

```
                                                                           |                                      
                                                                           |                                      
                                                                           |                                      
                                                                           |                                      
                                                                           |                                      
                                                                           |                                      
                                                                           |                                 |    
                          |  |                                             |                                 |    
                      |   |  |                                             |                                 |    
           |    |    ||   |  |                                             |                                 |    
           |    |    ||   |  |                                             |                                 |    
           |    |    ||   |  |    ||                   |                   |                                 |    
           |    |    ||   |  |    ||                   |               |   |                                 |    
           |    |    ||   |  |    ||                   |               |  |||  ||      ||                    |    
           |    |    ||   |  ||   ||                   | | |           |  |||  ||      ||                    ||   
           |    |   |||   || ||   ||                   | | |           | ||||| ||      ||   ||    |          ||   
           || | ||| ||||| ||||||||||||                || | |  |        ||||||||||||| |||||||||||||||         |||  
         | |||||||||||||||||||||||||||||||||         |||||||||||||||||||||||||||||||||||||||||||||||||||    ||||  
  ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
  ----------------------------------------------------------------------------------------------------------------
  8            7            6             5            4             3            2             1            0  ppm
```

## Peaks, multiplicities, J and integrals

Peaks picked on the phased/baseline‑corrected spectrum; J values from multi‑Lorentzian deconvolution of each multiplet; integrals by trapezoidal integration of the listed window, **normalised to the 6.480 singlet = 1.00 H**.

| δ (ppm) | region (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.265 | 7.285–7.250 | s | – | 0.46 | residual CHCl₃ |
| 6.918 | 6.945–6.895 | d | 7.9 | 0.91 | |
| 6.583 | 6.600–6.565 | s (br, w½ 1.8 Hz) | – | 0.87 | |
| 6.480 | 6.500–6.460 | s (br, w½ 1.6 Hz) | – | 1.00 | reference integral |
| 6.17 | 6.205–6.140 | m (overlapped: dd 5.5/1.3 + d 0.9 + broad line) | 5.5, 4.1, 1.3, 0.9 | 3.31 | ≥2 protons overlapping |
| 5.937 | 5.955–5.920 | dd (lines 1:1.8:1.8:1 → 2 coincident H) | 4.35, 1.46 | 2.22 | |
| 5.559 | 5.575–5.540 | dd | 3.99, 0.95 | 1.05 | |
| 4.044 | 4.080–4.010 | d | 4.0 | 1.09 | |
| 3.870 | 3.885–3.855 | s | – | 0.06 | impurity |
| 3.730 | 3.745–3.715 | s | – | 0.06 | impurity |
| 2.846 | 2.890–2.800 | m | ≈4.8, 3.6, 2.9 | 1.20 | |
| 2.687 | 2.700–2.670 | s | – | 0.03 | impurity |
| 2.555 | 2.5515–2.5595 | s (sharp, w½ 1.1 Hz) | – | 3.28 | CH₃; deconvolved from the multiplet it sits on |
| 2.55 (2.50–2.61) | 2.610–2.495 | m | ≈4.3, 3.2 | 2.74 | region integral (6.02 H) **minus** the 3.28 H singlet |
| 2.230 | 2.280–2.185 | m | ≈4.5, 3.9, 2.8 | 1.31 | |
| 1.63 | 1.690–1.580 | s (broad, w½ 10.8 Hz) | – | 1.03 | H₂O |
| 1.26 | 1.310–1.210 | s (br) | – | 0.32 | impurity (alkane/grease) |
| 0.86 | 0.920–0.800 | m | – | 0.32 | impurity |
| 0.000 | 0.020–‑0.020 | s | – | 0.78 | TMS |

Notes / sanity checks:
- Excluding CHCl₃, H₂O, TMS and the small impurities, the analyte integrals sum to **19.0 H** — a good sign the normalisation and baseline are right.
- The 6.14–6.21 and 5.92–5.96 envelopes contain more than one proton (line intensities within the "dd" are not 1:1:1:1), so they are reported as overlapped multiplets; the quoted J's are the measured line spacings.
- The 2.5 ppm area is a sharp 3H singlet (w½ 1.1 Hz) superimposed on a ~2.7 H multiplet; I separated them by fitting a Lorentzian to the spike with a local baseline, so the two integrals add up to the 6.02 H of the whole window.

```json
{"peaks": [
  {"shift": 7.265, "range": [7.250, 7.285], "mult": "s", "J": [], "integral": 0.46},
  {"shift": 6.918, "range": [6.895, 6.945], "mult": "d", "J": [7.9], "integral": 0.91},
  {"shift": 6.583, "range": [6.565, 6.600], "mult": "s", "J": [], "integral": 0.87},
  {"shift": 6.480, "range": [6.460, 6.500], "mult": "s", "J": [], "integral": 1.00},
  {"shift": 6.172, "range": [6.140, 6.205], "mult": "m", "J": [5.5, 4.1, 1.3, 0.9], "integral": 3.31},
  {"shift": 5.937, "range": [5.920, 5.955], "mult": "dd", "J": [4.35, 1.46], "integral": 2.22},
  {"shift": 5.559, "range": [5.540, 5.575], "mult": "dd", "J": [3.99, 0.95], "integral": 1.05},
  {"shift": 4.044, "range": [4.010, 4.080], "mult": "d", "J": [4.0], "integral": 1.09},
  {"shift": 3.870, "range": [3.855, 3.885], "mult": "s", "J": [], "integral": 0.06},
  {"shift": 3.730, "range": [3.715, 3.745], "mult": "s", "J": [], "integral": 0.06},
  {"shift": 2.846, "range": [2.800, 2.890], "mult": "m", "J": [4.8, 3.6, 2.9], "integral": 1.20},
  {"shift": 2.687, "range": [2.670, 2.700], "mult": "s", "J": [], "integral": 0.03},
  {"shift": 2.555, "range": [2.5515, 2.5595], "mult": "s", "J": [], "integral": 3.28},
  {"shift": 2.550, "range": [2.495, 2.610], "mult": "m", "J": [4.3, 3.2], "integral": 2.74},
  {"shift": 2.230, "range": [2.185, 2.280], "mult": "m", "J": [4.5, 3.9, 2.8], "integral": 1.31},
  {"shift": 1.630, "range": [1.580, 1.690], "mult": "br s", "J": [], "integral": 1.03},
  {"shift": 1.260, "range": [1.210, 1.310], "mult": "s", "J": [], "integral": 0.32},
  {"shift": 0.860, "range": [0.800, 0.920], "mult": "m", "J": [], "integral": 0.32},
  {"shift": 0.000, "range": [-0.020, 0.020], "mult": "s", "J": [], "integral": 0.78}
]}
```