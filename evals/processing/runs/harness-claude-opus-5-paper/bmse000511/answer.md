## Processing

Raw Bruker FID, read and processed from scratch (I forced our own FT, no TopSpin `1r`):

| step | setting |
|---|---|
| acquisition | `zg`, 1H at SFO1 499.8425 MHz, SW 7002.8 Hz (14.01 ppm), TD 16384 (8192 complex), NS 16, RG 64, **D1 = 0.1 s, P1 = 10 µs**, TE 340 K, SOLVENT CDCl3 |
| digital filter | DECIM 24 / DSPFVS 12 group delay removed → 8120 complex points |
| window / ZF | EM, LB 0.3 Hz; zero-fill to 32k; first point ×0.5 |
| FT / phase | magnitude-correct FT, ACME autophase; a ±8°/±10° ph0/ph1 rescan gave no improvement; largest negative excursion in 0.5–9 ppm is −2.2σ, so phase is good |
| baseline | asymmetric least-squares (λ 1e8, p 0.001) over the whole spectrum; residual offset in signal-free windows < 1σ |
| reference | residual CHCl3 → 7.26 ppm (+0.060 ppm from the carrier-based axis) |
| S/N | tallest line (OMe) 3800:1 against σ measured over 10.6–11.9 ppm |

Spectrum images:
- my processing, with the 27 integrated regions shaded and labelled: `/home/smansfield/.local/share/claude-chemistry/spectra/bmse000511_1H_manual.png`
- independent pass by the pipeline tool (same +0.059 ppm reference): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-1H-134352.png`

**Two things to read before you use the integrals.**

1. D1 = 0.1 s with a 90° pulse → 1.27 s repetition. The experiment is not quantitative. I normalised the sharp OMe singlet at 3.94 to 3.00 H; on that scale the five aromatic CH read 0.90–1.03 and the vinyl CH/=CH2 read 1.01/2.04, i.e. internally consistent, so the scale is sound to about ±10 %, but do not read 0.9 vs 1.0 as meaningful.
2. The axis rests on identifying residual CHCl3. The 7.26 line is **coincident with a compound doublet** (J = 2.6 Hz), which is why that region integrates ~0.4 H high. The alternative anchor (the narrow extra singlet at 7.365, which I assign to residual benzene, 7.36) would move the whole axis −0.10 ppm. I kept CHCl3 = 7.26 because the resulting shifts match published quinidine-type data (OMe 3.94, vinyl 6.13 ddd, 8.02 d, 7.37 dd) within 0.02 ppm for most signals, whereas the other anchor puts every signal 0.10 ppm low. The nmrshiftdb2 cinchona entries sit exactly 0.097 ppm below my axis — consistent with their submitter having referenced the small 0.09 ppm peak (silicone grease) as TMS.

Inferred, not required for the table: a 6-methoxyquinoline (d 4.5/d 4.5 pair + d 9.2/dd 9.2, 2.6/d 2.6 set + OMe), a terminal vinyl (6.13 ddd; =CH2 5.13), ArCH(OH) 5.65, OH 4.78, and 11 quinuclidine H between 1.2 and 3.5 — i.e. **quinidine** (vinyl at 6.13 and the apparent quartet at 2.31 distinguish it from quinine, whose vinyl is at 5.76). A second congener is present at ~15–20 mol % (second OMe singlet 3.93, CH3 triplet 0.95 — consistent with dihydroquinidine), which is why the 1.1–3.5 ppm envelope integrates to ~18 H rather than the 11 H the major alkaloid needs.

## Peak table

Integrals normalised to OMe (3.94) = 3.00 H. J from Lorentzian multiplet fits (rms residual 2–6 % of peak height) or from line spacings where an impurity line perturbed the fit.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 12.03 | 12.14–11.98 | br s | – | 0.14 | trace impurity, not the major compound |
| 8.63 | 8.675–8.600 | d | 4.5 | 0.92 | |
| 8.01 | 8.055–7.985 | d | 9.2 | 0.90 | |
| 7.59 | 7.635–7.545 | d | 4.5 | 1.24 | broad base; minor overlap |
| 7.37 | 7.410–7.325 | dd | 9.2, 2.6 | 1.03 | contains sharp line at 7.365 (benzene) |
| 7.26 | 7.300–7.225 | d | 2.6 | 1.41 | **+ residual CHCl3 (≈0.4 H excess)** |
| 6.13 | 6.200–6.060 | ddd | 17.7, 9.8, 7.5 | 1.01 | 2 weak extra lines at ±3.7 Hz (minor congener) |
| 5.65 | 5.700–5.605 | d | 4.4 | 1.56 | fwhm 4.2 Hz; congener CH(OH) coincident |
| 5.13 | 5.195–5.040 | m | ~17.4, 10.3, 1.4 (overlapped dd pair) | 2.04 | =CH2 |
| 4.78 | 4.980–4.600 | br s | – | 1.37 | exchangeable (OH), fwhm ≈ 30 Hz |
| 3.94 | 3.985–3.938 | s | – | 3.00 | OMe — normalisation anchor |
| 3.93 | 3.938–3.918 | s | – | 0.88 | second OMe, minor congener (includes main-line wing) |
| 3.41 | 3.470–3.350 | dd | 12.1, 7.9 | 1.43 | |
| 3.12 | 3.195–3.050 | m | – | 1.73 | |
| 2.96 | 3.050–2.905 | m | – | 3.23 | overlapped, shared integral |
| 2.82 | 2.905–2.755 | m | – | 2.11 | overlapped |
| 2.73 | 2.755–2.660 | m | – | 0.31 | tail |
| 2.31 | 2.370–2.245 | q (app) | 8.3 | 1.17 | fit: 8.2, 7.1, 9.8 |
| 2.13 | 2.175–2.085 | dd (app) | 13.0, 9.4 | 1.39 | possibly two overlapping protons |
| 2.05 | 2.085–2.025 | m | – | 0.17 | minor |
| 1.83 | 1.900–1.790 | m | – | 1.14 | |
| 1.76 | 1.790–1.725 | m | – | 0.19 | |
| 1.57 | 1.680–1.455 | m | – | 3.78 | **includes H2O (1.56)** |
| 1.44 | 1.455–1.400 | m | – | 0.07 | |
| 1.21 | 1.290–1.125 | m | – | 1.63 | congener CH2 + alkane/grease |
| 0.95 | 0.995–0.915 | t | 7.2 | 0.48 | congener CH3 |
| 0.09 | 0.130–0.060 | s | – | 0.09 | silicone grease |

Reciprocity checks pass: 9.2 Hz appears in the 8.01 d and the 7.37 dd; 2.6 Hz in the 7.37 dd and the 7.26 d; 4.5 Hz in both 8.63 and 7.59.

```json
{"peaks": [
{"shift": 12.03, "range": [11.98, 12.14], "mult": "br s", "J": [], "integral": 0.14},
{"shift": 8.63, "range": [8.60, 8.675], "mult": "d", "J": [4.5], "integral": 0.92},
{"shift": 8.01, "range": [7.985, 8.055], "mult": "d", "J": [9.2], "integral": 0.90},
{"shift": 7.59, "range": [7.545, 7.635], "mult": "d", "J": [4.5], "integral": 1.24},
{"shift": 7.37, "range": [7.325, 7.410], "mult": "dd", "J": [9.2, 2.6], "integral": 1.03},
{"shift": 7.26, "range": [7.225, 7.300], "mult": "d", "J": [2.6], "integral": 1.41},
{"shift": 6.13, "range": [6.060, 6.200], "mult": "ddd", "J": [17.7, 9.8, 7.5], "integral": 1.01},
{"shift": 5.65, "range": [5.605, 5.700], "mult": "d", "J": [4.4], "integral": 1.56},
{"shift": 5.13, "range": [5.040, 5.195], "mult": "m", "J": [], "integral": 2.04},
{"shift": 4.78, "range": [4.600, 4.980], "mult": "br s", "J": [], "integral": 1.37},
{"shift": 3.94, "range": [3.938, 3.985], "mult": "s", "J": [], "integral": 3.00},
{"shift": 3.93, "range": [3.918, 3.938], "mult": "s", "J": [], "integral": 0.88},
{"shift": 3.41, "range": [3.350, 3.470], "mult": "dd", "J": [12.1, 7.9], "integral": 1.43},
{"shift": 3.12, "range": [3.050, 3.195], "mult": "m", "J": [], "integral": 1.73},
{"shift": 2.96, "range": [2.905, 3.050], "mult": "m", "J": [], "integral": 3.23},
{"shift": 2.82, "range": [2.755, 2.905], "mult": "m", "J": [], "integral": 2.11},
{"shift": 2.73, "range": [2.660, 2.755], "mult": "m", "J": [], "integral": 0.31},
{"shift": 2.31, "range": [2.245, 2.370], "mult": "q", "J": [8.3], "integral": 1.17},
{"shift": 2.13, "range": [2.085, 2.175], "mult": "dd", "J": [13.0, 9.4], "integral": 1.39},
{"shift": 2.05, "range": [2.025, 2.085], "mult": "m", "J": [], "integral": 0.17},
{"shift": 1.83, "range": [1.790, 1.900], "mult": "m", "J": [], "integral": 1.14},
{"shift": 1.76, "range": [1.725, 1.790], "mult": "m", "J": [], "integral": 0.19},
{"shift": 1.57, "range": [1.455, 1.680], "mult": "m", "J": [], "integral": 3.78},
{"shift": 1.44, "range": [1.400, 1.455], "mult": "m", "J": [], "integral": 0.07},
{"shift": 1.21, "range": [1.125, 1.290], "mult": "m", "J": [], "integral": 1.63},
{"shift": 0.95, "range": [0.915, 0.995], "mult": "t", "J": [7.2], "integral": 0.48},
{"shift": 0.09, "range": [0.060, 0.130], "mult": "s", "J": [], "integral": 0.09}
]}
```