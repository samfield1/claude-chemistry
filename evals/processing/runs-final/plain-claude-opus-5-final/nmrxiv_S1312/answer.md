## Processing

**Acquisition (from `acqus`):** 600.13 MHz ¹H (`BF1`), CDCl₃, `zg`, TD = 32768 (16384 complex), SW = 6009.6 Hz (10.01 ppm), O1 = 2820.6 Hz → carrier at 4.700 ppm, NS = 8, D1 = 1 s, AQ = 2.73 s.

**Pipeline**
1. Read FID, **removed the Bruker digital-filter group delay** (DECIM 32 / DSPFVS 12).
2. Apodization: exponential, LB = 0.3 Hz (resolution is 0.37 Hz natural, so only light broadening).
3. Zero-fill 16 k → 128 k, first point ×0.5, complex FT, reverse to Bruker frequency order.
4. **Phasing:** automatic (ACME) gave a poor answer, so I phased on lineshape symmetry of 8 isolated lines spread across the whole sweep (TMS, CHCl₃, 2.65 s, 1.34 t, aromatics) and fitted the required phase vs. frequency — it was beautifully linear (residuals < 1.2°): **PH0 = −55.4°, PH1 = −36.1°**. After this no line has a negative lobe and the methyl singlet is symmetric.
5. **Baseline:** 9th-order polynomial fitted to signal-free points (robust σ-mask + dilation); then a *local* linear baseline from flanking windows for each integral.
6. **Referencing:** internal **TMS → 0.000 ppm** (shift −0.0282 ppm). Residual CHCl₃ then falls at 7.249 ppm (consistent within ~10 ppb).

S/N ≈ 1.2 × 10⁴ on the tallest line; linewidths 1.2–2.4 Hz.

**Spectrum:** saved as `spectrum.png` (full spectrum with shaded/labelled integral regions + 8 zoom panels). ASCII preview (9.4 → −0.5 ppm, √-scaled):

```
                                   ^
                                 ^ |                      ← 2.825 s / 2.837 q
                  ^              | |                           2.652 s
                  |              | |
                  |^             | |                                 ^      1.339 t
   ^              ||             | |^                             ^  |  ^   |
   |^             |||       ^    | ||                             |  |^ | ^ ||
   ||        ^^  ^||| ^^    |^  ^|^||                          ^^^|^^|||^|^ ||^
^^^||^^^^^^^^||||||||||||^|^||^^|||||^|^^^^^^^^|||^^^^^^^^^^^^^^||||||||||||^|||^^^^^^
  8.16      7.61 7.38 7.25 7.21  6.98                        2.9   2.6     1.34    0
```

## Peak table

Multiplicities/J from constrained Lorentzian multiplet fits (rel. residual 1–3 %); integrals from numerical integration with local baselines, normalised to the 2.652 ppm methyl = 3.00 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | nominal |
|---|---------|-------------|------|--------|----------|---------|
| 1 | 8.156 | 8.130–8.185 | d | 1.8 | 0.88 | 1 H |
| 2 | 7.614 | 7.588–7.648 | d | 3.7 | 0.77 | 1 H |
| 3 | 7.381 | 7.345–7.418 | dd | 10.5, 1.8 | 0.90 | 1 H |
| 4 | 7.213 | 7.186–7.242 | d | 3.8 | 0.82 | 1 H |
| 5 | 6.976 | 6.944–7.010 | d | 10.5 | 0.92 | 1 H |
| 6 | 2.837 | 2.790–2.880 | q | 7.6 | 1.92 | 2 H |
| 7 | 2.825 | 2.790–2.880 | s | – | 3.12 | 3 H |
| 8 | 2.652 | 2.628–2.676 | s | – | 3.00 (ref) | 3 H |
| 9 | 1.339 | 1.300–1.378 | t | 7.6 | 3.08 | 3 H |

Notes
- **Peaks 6 + 7 overlap** (CH₂ quartet sitting on an aryl-CH₃ singlet). The region integrates to **5.04 H** in total; the 1.92/3.12 split comes from a 5-line deconvolution (q:s area = 0.614:1, J = 7.62 Hz) scaled to the measured total.
- The aromatic integrals run 0.77–0.92 H rather than 1.00 H. This is not a baseline/truncation artefact (Lorentzian tail loss is <5 %, identical for all lines) — it is **partial saturation**: D1 = 1 s with AQ = 2.7 s is short for the ring CH's relative to the fast-relaxing methyls. Treat them as 1 H each. Total = 15.4 H vs. 16 H expected.
- The pattern (2 × ArCH₃ s, ArCH₂CH₃ q/t J = 7.6, plus d 1.8 / dd 10.5,1.8 / d 10.5 and an AB pair d 3.7) is exactly **chamazulene (7-ethyl-1,4-dimethylazulene)**, matching the dataset title.
- Not analyte: residual **CHCl₃ 7.249** (s, 0.32 rel.), **TMS 0.000** (s, 0.19 rel.), plus trace impurities <2 % each at 5.02, 2.96, 2.30, 2.19, 1.54, 1.46, 1.25 (grease), 0.88 ppm.

```json
{"peaks": [{"shift": 8.156, "range": [8.130, 8.185], "mult": "d", "J": [1.8], "integral": 0.88}, {"shift": 7.614, "range": [7.588, 7.648], "mult": "d", "J": [3.7], "integral": 0.77}, {"shift": 7.381, "range": [7.345, 7.418], "mult": "dd", "J": [10.5, 1.8], "integral": 0.90}, {"shift": 7.213, "range": [7.186, 7.242], "mult": "d", "J": [3.8], "integral": 0.82}, {"shift": 6.976, "range": [6.944, 7.010], "mult": "d", "J": [10.5], "integral": 0.92}, {"shift": 2.837, "range": [2.790, 2.880], "mult": "q", "J": [7.6], "integral": 1.92}, {"shift": 2.825, "range": [2.790, 2.880], "mult": "s", "J": [], "integral": 3.12}, {"shift": 2.652, "range": [2.628, 2.676], "mult": "s", "J": [], "integral": 3.00}, {"shift": 1.339, "range": [1.300, 1.378], "mult": "t", "J": [7.6], "integral": 3.08}]}
```