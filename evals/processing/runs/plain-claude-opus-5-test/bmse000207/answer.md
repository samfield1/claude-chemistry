## Processing

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` — TD 32768 (16384 complex), SW 4807.7 Hz, SFO1 400.1319 MHz, D₂O, 306 K, `zg`, NS 1 |
| digital filter | DSPFVS 12 / DECIM 32 → GRPDLY = 72.125 pts; left‑shifted the FID by 72 pts (the residual 0.125 pt shows up as the −45° first‑order phase below) |
| window / FT | 0.3 Hz exponential, zero‑fill to 64 k, complex FT, reverse |
| phase | automatic (entropy + negative‑area penalty, water region excluded): **p0 = −32.9°, p1 = −42.0°** (≈ the expected −45° from the fractional group delay) |
| baseline | airPLS (λ = 10⁸) on the real spectrum; residual noise σ ≈ 4×10² (peaks up to 4×10⁵) |
| referencing | sharp internal silane singlet (DSS) found at −0.173 ppm on the carrier‑based axis → whole axis shifted **+0.173 ppm** so DSS = 0.00. HDO then sits at 4.87 ppm |
| picking / integration | `find_peaks` (h > 4σ) for line positions, J from line spacings; integrals = trapezoidal area over the marked regions, normalised to the 7.71 doublet = 1.00 |

**Spectrum: `spectrum.png`** (full spectrum with integrated regions shaded, plus zooms on each multiplet with the cumulative integral traces in red).

## Peak table

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.707 | 7.685 – 7.760 | d | 7.9 | 1.00 | indole H4 |
| 7.574 | 7.540 – 7.610 | d | 8.2 | 1.00 | indole H7 |
| 7.32 | 7.255 – 7.380 | m (s at 7.331 + t at 7.316, overlapped) | 7.1 (t) | 2.02 | H2 + H6 |
| 7.229 | 7.185 – 7.255 | t (app. ddd) | 7.1, ~1 | 0.97 | H5 |
| 3.698 | 3.660 – 3.745 | q | 7.0 | ~0.03 | ethanol CH₂ (trace; sits on the water sinc wiggles, integral only approximate) |
| 3.332 | 3.300 – 3.372 | t | 7.0 | 1.95 | –CH₂–N |
| 3.177 | 3.140 – 3.215 | t | 7.1 | 1.96 | Ar–CH₂– |
| 1.230 | 1.195 – 1.275 | t | 7.0 | 0.04 | ethanol CH₃ (trace) |
| 0.000 | −0.030 – 0.030 | s | – | 0.04 | DSS reference (9H, ref = 0.00) |

Notes
- HDO at 4.87 ppm (off‑scale, 1.9×10⁶) was not integrated; the sinc wiggles it leaves between ~3.6–4.1 and 5.3–5.8 ppm are the only significant baseline defect left.
- Integrals of the analyte sum to 8.9 ≈ **9 H**: 5 aromatic (1:1:2:1) + 2 × CH₂ (2H each). The pattern — 3‑substituted indole (d 7.9, d 8.2, s, two app. triplets 7.1 Hz, with clear second‑order "roofing" between H5/H6) plus an isolated ArCH₂–CH₂N spin pair (two triplets, J = 7.0 Hz) — is that of **tryptamine** in D₂O (exchangeable NH/NH₂ invisible). Small lines at the exact centres of the 7.71 and 7.57 doublets (~7 %) are second‑order combination lines of the strongly coupled ring, not separate species.

```json
{"peaks": [{"shift": 7.707, "range": [7.685, 7.760], "mult": "d", "J": [7.9], "integral": 1.00}, {"shift": 7.574, "range": [7.540, 7.610], "mult": "d", "J": [8.2], "integral": 1.00}, {"shift": 7.32, "range": [7.255, 7.380], "mult": "m", "J": [7.1], "integral": 2.02}, {"shift": 7.229, "range": [7.185, 7.255], "mult": "t", "J": [7.1], "integral": 0.97}, {"shift": 3.698, "range": [3.660, 3.745], "mult": "q", "J": [7.0], "integral": 0.03}, {"shift": 3.332, "range": [3.300, 3.372], "mult": "t", "J": [7.0], "integral": 1.95}, {"shift": 3.177, "range": [3.140, 3.215], "mult": "t", "J": [7.1], "integral": 1.96}, {"shift": 1.230, "range": [1.195, 1.275], "mult": "t", "J": [7.0], "integral": 0.04}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.04}]}
```