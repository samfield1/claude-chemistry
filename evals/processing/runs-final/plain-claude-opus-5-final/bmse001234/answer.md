## Processing

Read `fid` + `acqus` with nmrglue (TD 32768 → 16384 complex, SW 8012.8 Hz, SFO1 499.8424 MHz, `zgcppr`, DMSO‑*d*₆, 32 scans, GRPDLY 67.98).

1. **Digital‑filter / group‑delay removal** (`remove_digital_filter`)
2. **Apodisation** EM, lb = 0.3 Hz (final FWHM of an isolated singlet = **1.47 Hz**)
3. **Zero‑fill** to 64 k, first point ×0.5, **FT**, reverse
4. **Phase**: entropy‑minimisation autophase, converged to **p0 = +306.6°, p1 = −266.1°** (two independent minimisers agreed to <0.5°; residual dispersion on the isolated 6.67 ppm line < 1 %)
5. **Baseline**: signal regions masked, robust median anchors + smoothing interpolation (blank regions flat to ≤1×10⁻⁴ of max; total integral 27.9 H = 21 H solute + 5.3 H HDO + 1.6 H DMSO‑*d*₅ ✓)
6. **Referencing**: no `procs`/SR available, so calibrated on the DMSO‑*d*₆ quintet (found 2.5093 → set to 2.500; all shifts below shifted by −0.0093 ppm)

## Spectrum

Saved: **`spectrum_1H.png`** (full spectrum + 8 expansions). Text overview:

```
ppm  8.0                                                                                              0.0
                                                                |     |
                                                                |     |                   HDO 3.35
                                                                |     |                   OMe 3.78/3.73
                                                               ||     |
                                                               ||    ||
                                 |                             ||    ||
                   |            ||                             ||    ||
                   |  |         ||                             ||    ||
                   || |         ||                             ||    ||           |
                   || |         ||                          |  ||    ||          ||
                   || |         ||                         ||  ||    ||         |||
                   || |         ||                         ||  ||    ||  |  |   |||
                   || |         ||                         || ||| |  ||| ||||   ||||  (DMSO 2.50)
      |         ||||| |  |   ||||| |       | |      |    ||||||||||  |||||||||| |||||||    ||||  ||    |
    ______________________________________________________________________________________________________
                  7             6             5             4              3             2             1
```

## Peak table

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | → nH | note |
|---|---------|-------------|------|--------|----------|------|------|
| 1 | 6.917 | 6.908–6.936 | s | – | 1.10 | 1 | ArH |
| 2 | 6.884 | 6.871–6.908 | d | 8.4 | 0.97 | 1 | AB pair with #3 (Δν 15.6 Hz, J/Δν analysis gives δ 6.884/6.852) |
| 3 | 6.852 | 6.821–6.871 | d | 8.4 | 0.64 | 1 | " (integral low, see caveats) |
| 4 | 6.667 | 6.641–6.696 | s | – | 0.81 | 1 | ArH |
| 5 | 5.947 | 5.919–5.969 | AB (2 × d) | 0.9 | 1.95 | 2 | O‑CH₂‑O, diastereotopic (δA 5.950, δB 5.943) |
| 6 | 4.052 | 4.013–4.093 | d | 15.8 | 1.00 | 1 | one half of a benzylic AB (geminal) |
| 7 | 3.770 | 3.751–3.791 | s | – | 3.00 (ref) | 3 | OCH₃ (¹³C satellites ±72 Hz, ¹J = 144 Hz) |
| 8 | 3.720 | 3.697–3.745 | s | – | 2.87 | 3 | OCH₃ |
| 9 | 3.328 | 3.246–3.411 | m | – | 3.41 | 3 | complex, **HDO at 3.346 subtracted** (Lorentzian fit, 5.3 H) |
| 10 | 3.087 | 3.043–3.121 | ddd | 11.1, 5.1, 1.9 | 1.09 | 1 | 8‑line fit, res. 2.7 % |
| 11 | 2.900 | 2.847–2.945 | ddd | 15.8, 11.9, 5.1 | 1.08 | 1 | 7 lines seen (centre line degenerate, J₁≈J₂+J₃) |
| 12 | 2.522 | 2.406–2.636 | m | – | 2.69 | 3 | **DMSO‑*d*₅ quintet subtracted** (fit: 2.500, J = 1.7 Hz, 1.6 H) |

Solvent/exchange (excluded from the table/JSON): **HDO 3.346 ppm** (s, 5.3 H‑equiv) and **DMSO‑*d*₅ 2.500 ppm** (quintet, J = 1.7 Hz, 1.6 H‑equiv).

Σ(solute) = 20.6 ≈ **21 H** — i.e. 4 ArH + OCH₂O + 2 × OCH₃ + 9 aliphatic H. The pattern (2 isolated ArH singlets + one ortho AB J = 8.4, a diastereotopic OCH₂O, 2 OMe, an ArCH₂N‑type d J = 15.8) is that of a berbine/benzylisoquinoline‑type alkaloid (methylenedioxy + dimethoxy, e.g. canadine‑like).

**Caveats:** (i) there is a shallow broad negative lobe under 6.7–6.9 ppm that survives every baseline algorithm I tried; it depresses peaks 3 and 4 by ~10–20 % (their true value is 1 H each — the four ArH sum to 3.5 instead of 4.0). (ii) Integrals 9 and 12 are regions with solvent removed by curve‑fitting, so they carry ~±0.3 H uncertainty. (iii) Multiplicities 10/11 come from multi‑Lorentzian fits of partly overlapped lines — treat the smallest J (1.9 Hz) as tentative.

```json
{"peaks": [{"shift": 6.917, "range": [6.908, 6.936], "mult": "s", "J": [], "integral": 1.1}, {"shift": 6.884, "range": [6.871, 6.908], "mult": "d", "J": [8.4], "integral": 0.97}, {"shift": 6.852, "range": [6.821, 6.871], "mult": "d", "J": [8.4], "integral": 0.64}, {"shift": 6.667, "range": [6.641, 6.696], "mult": "s", "J": [], "integral": 0.81}, {"shift": 5.947, "range": [5.919, 5.969], "mult": "AB", "J": [0.9], "integral": 1.95}, {"shift": 4.052, "range": [4.013, 4.093], "mult": "d", "J": [15.8], "integral": 1.0}, {"shift": 3.77, "range": [3.751, 3.791], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.72, "range": [3.697, 3.745], "mult": "s", "J": [], "integral": 2.87}, {"shift": 3.328, "range": [3.246, 3.411], "mult": "m", "J": [], "integral": 3.41}, {"shift": 3.087, "range": [3.043, 3.121], "mult": "ddd", "J": [11.1, 5.1, 1.9], "integral": 1.09}, {"shift": 2.9, "range": [2.847, 2.945], "mult": "ddd", "J": [15.8, 11.9, 5.1], "integral": 1.08}, {"shift": 2.522, "range": [2.406, 2.636], "mult": "m", "J": [], "integral": 2.69}]}
```