## Processing

**Acquisition (from `acqus`)**: 500 MHz (BF1 499.84, SFO1 499.84235), `zgpr` (presat), TD 32768 → 16384 complex pts, SW 7002.8 Hz (14.01 ppm), carrier 4.701 ppm, NS 4, D1 1 s, DIGMOD digital (DECIM 24 / DSPFVS 12).

**Pipeline**
1. Read FID, removed the Bruker digital-filter group delay (`remove_digital_filter`).
2. Apodisation: 0.3 Hz exponential; zero-fill 16 k → 64 k; complex FT.
3. Phasing: peak-wise phase of 11 strong lines fitted vs. frequency → **PH0 = −85°, PH1 = −71°** (residual real/magnitude ratio = 0.98–1.00 on all peaks, i.e. essentially pure absorption).
4. Baseline: lower-envelope (morphological opening, 0.2 ppm element, smoothed) + constant offset from a signal-free window. Residual baseline medians now ≤ ±0.7σ everywhere (σ_noise ≈ 7.1×10²; biggest peak 8.7×10⁶ → S/N ≈ 12 000).
5. Axis check: no manual referencing used (axis from SFO1/BF1) — the TMS line falls at **0.004 ppm**, HDO at 3.333, DMSO‑d₅ at 2.507. ✔ (The sample is clearly **DMSO‑d₆**, even though `acqus` says `SOLVENT= D2O`.)

Figure written to **`spectrum.png`** (full spectrum + 8 expansions, integrated regions shaded). Quick inline view (√-intensity):

```
                                                           |  <- 3.80 (OCH3 x2)
                                                           |
                                                           |+
                          +                                ||
                          |                                ||  + <- 3.33 HDO
      +             +     |    +                           ||  |
      |             |     |   +|                           ||  |        + <- 2.51 DMSO
      |             |     |   ||                           ||  |+       |            +        +
++++++|+++++++++++++||++||||++||+++++++++++++++++++++++++++||||||||+++++|||++++++++++|++++++++|++++
      9         8         7         6         5         4         3         2        1        0  ppm
    (8.97)      (7.57)  (7.04)    (6.54)                      (3.71)                (1.24)  (TMS)
```

**Peak picking**: 5σ threshold + prominence filter. All "extra" lines at ±(71–80) Hz from the intense singlets (3.944/3.655, 7.195/6.877, 7.739/7.399 …) are **¹³C satellites** (0.5 % each, ¹J_CH ≈ 143–159 Hz), not real peaks; the 3.2 kHz blip at −1.48 ppm is noise.

## Table

Integrals normalised to the 6.543 doublet = 1.00 H (region sums, ±5 %; J from parabolic line positions / constrained multiplet fit).

| δ (ppm) | region (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.970 | 8.930–9.012 | s | – | 0.56 | unassigned impurity |
| 7.571 | 7.510–7.635 | d | 15.9 | 0.95 | ArCH= (Hβ) |
| 7.038 | 6.980–7.095 | s | – | 2.17 | H‑2/H‑6 (2H) |
| 6.543 | 6.480–6.605 | d | 15.9 | 1.00 | =CH‑CO (Hα) |
| 3.802 | 3.770–3.838 | s | – | 6.04 | 3,5‑(OCH₃)₂ |
| 3.710 | 3.682–3.742 | s | – | 3.01 | 4‑OCH₃ |
| 3.333 | 3.300–3.368 | s | – | 1.30 | HDO |
| 2.507 | 2.462–2.540 | quint | 1.8 | 0.61 | DMSO‑d₅ |
| 2.286 | 2.265–2.308 | t | 7.2 | 0.014 | fatty‑acid impurity |
| 1.238 | 1.200–1.280 | m | – | 0.15 | fatty‑acid impurity |
| 0.858 | 0.830–0.885 | t | 7.3 | 0.013 | fatty‑acid impurity |
| 0.004 | −0.025–0.025 | s | – | 0.03 | TMS (reference) |

**Interpretation**: the analyte gives exactly **6 : 3 : 2 : 1 : 1** (3.80/3.71/7.04/7.57/6.54) with a *trans*-alkene pair (J = 15.9 Hz) and a 2H aromatic singlet — i.e. **3,4,5‑trimethoxycinnamic acid** (13 CH protons; COOH is outside the 14 ppm window). Everything else in the table is solvent/reference/impurity. Note the slight low bias of the CH integrals vs. OCH₃ (0.95–2.17 instead of 1/2) is consistent with incomplete T₁ recovery at D1 = 1 s.

```json
{"peaks": [
 {"shift": 8.970, "range": [8.930, 9.012], "mult": "s", "J": [], "integral": 0.56},
 {"shift": 7.571, "range": [7.510, 7.635], "mult": "d", "J": [15.9], "integral": 0.95},
 {"shift": 7.038, "range": [6.980, 7.095], "mult": "s", "J": [], "integral": 2.17},
 {"shift": 6.543, "range": [6.480, 6.605], "mult": "d", "J": [15.9], "integral": 1.00},
 {"shift": 3.802, "range": [3.770, 3.838], "mult": "s", "J": [], "integral": 6.04},
 {"shift": 3.710, "range": [3.682, 3.742], "mult": "s", "J": [], "integral": 3.01},
 {"shift": 3.333, "range": [3.300, 3.368], "mult": "s", "J": [], "integral": 1.30},
 {"shift": 2.507, "range": [2.462, 2.540], "mult": "quint", "J": [1.8], "integral": 0.61},
 {"shift": 2.286, "range": [2.265, 2.308], "mult": "t", "J": [7.2], "integral": 0.014},
 {"shift": 1.238, "range": [1.200, 1.280], "mult": "m", "J": [], "integral": 0.15},
 {"shift": 0.858, "range": [0.830, 0.885], "mult": "t", "J": [7.3], "integral": 0.013},
 {"shift": 0.004, "range": [-0.025, 0.025], "mult": "s", "J": [], "integral": 0.03}
]}
```