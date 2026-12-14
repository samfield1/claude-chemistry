## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD = 32768 (16384 complex), SW = 5387.93 Hz (8.98 ppm), SFO1 = 600.13240 MHz, O1 = 2400.52 Hz (4.0 ppm centre), NS = 8, `zg`, DMSO‑*d*₆, 298 K |
| digital filter | DSPFVS 12 / DECIM 32 → group delay **72.125 pts**, removed by a *fractional* FFT time‑shift (so the first‑order phase left over is ~0 instead of ~360°) |
| window / zero‑fill | exponential LB = 0.3 Hz, zero‑filled to 64 k, first point halved |
| FT | complex FT, reversed |
| phase | PH0 = **−44.5°**, PH1 = **−8.4°**, obtained from the complex‑sum phases of five isolated multiplets (7.54, 7.15, 6.06, 3.83, 2.50) with local complex baselines, then fitted linearly vs. frequency |
| baseline | asymmetric‑least‑squares (λ = 1e5, p = 5e‑4) on the 16×‑binned real spectrum, spline‑interpolated back and subtracted; empty regions now flat to <0.1 % of the tallest peak |
| reference | residual DMSO‑*d*₅ set to **2.500 ppm** (−0.0123 ppm shift of the carrier‑based axis) |
| quality | FWHM ≈ 2.6 Hz, noise σ ≈ 5.2e3, S/N(OCH₃) ≈ 6000 |
| J values | from 2–4 component Lorentzian deconvolution of each multiplet (residual ≈ 1 % of peak height) |

Figure written to **`spectrum_final.png`** (full spectrum + aromatic/vinyl zoom + OCH₃/solvent zoom + 4 multiplet insets, integrated regions shaded). Text preview:

```
FULL SPECTRUM                                 OCH3
                                                 ^
                                                 |
            ^    ^^       ^                      |    ^            <- H2O
          ^ | ^  ||       |                      |    |^       ^^  <- DMSO
          | | |  ||      ^|                      |^  ^||       ||
^^^^^^^^^^|^|^|^^||^^^^^^||^^^^^^^^^^^^^^^^^^^^^^||^^|||^^^^^^^||^^^^^^^^^^^^^
------------------------------------------------------------------------------
8.5          7.0             5.5             4.0             2.5           -0.5

ZOOM 5.9 - 7.7 ppm
                    ^ 7.32
       ^ ^          |                         ^^ 6.82
       | |          |                         || ^^ 6.75
       |||          |       ^^ 7.15           || |||                      ^ 6.06
       |||         ^|^      |||              ^||^|||^                    ^|^
^^^^^^||||^^^^^^^^^|||^^^^^^|||^^^^^^^^^^^^^^||||||||^^^^^^^^^^^^^^^^^^^^|||^^
------------------------------------------------------------------------------
7.7          7.4             7.1             6.8             6.5           5.9
```

## Peak table

Integrals normalised to the 6.06 ppm singlet = 1.00 H.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | nominal H | assignment (curcumin) |
|---|---|---|---|---|---|---|
| 7.544 | 7.478 – 7.580 | d | 15.79 | 1.98 | 2 | H‑1/H‑7 (ArCH=, *trans*) |
| 7.315 | 7.283 – 7.350 | d | 1.97 | 2.10 | 2 | ArH‑2/2′ (*meta*) |
| 7.148 | 7.114 – 7.178 | dd | 8.18, 1.99 | 2.00 | 2 | ArH‑6/6′ |
| 6.822 | 6.796 – 6.862 | d | 8.10 | 2.02 | 2 | ArH‑5/5′ |
| 6.750 | 6.718 – 6.783 | d | 15.80 | 2.03 | 2 | H‑2/H‑6 (=CH‑CO) |
| 6.060 | 6.022 – 6.096 | s | – | 1.00 | 1 | enol CH (C‑4 H) |
| 3.835 | 3.788 – 3.878 | s | – | 6.81 | 6 | 2 × OCH₃ |
| 3.40 | 3.00 – 3.64 | br s | – | 17.4 | – | H₂O / HOD |
| 2.500 | 2.428 – 2.568 | quint (unresolved) | ~1.9 | 1.24 | – | DMSO‑*d*₅ |
| 1.054 | 1.02 – 1.09 | m | – | 0.07 | – | minor aliphatic impurity |

Notes
- The six curcumin CH environments integrate to 1.98 : 2.10 : 2.00 : 2.02 : 2.03 : 1.00 — i.e. 2:2:2:2:2:1 to within 5 %, exactly as expected for the symmetric enol tautomer.
- The OCH₃ integral (6.81 vs. 6.00 expected) is inflated by a ~7 %‑height OMe shoulder at **3.823 ppm** (minor demethoxy‑curcumin‑type congener) plus the tail of the water peak; the sharp satellites at 3.965/3.744 ppm are the ¹³C satellites of the OCH₃ (¹J_CH ≈ 144 Hz).
- Small extra lines at 7.596, 7.294, 6.807/6.801, 5.876 ppm (2–5 % height) are minor congeners/impurities, not integrated.
- The phenolic OH (~9.7 ppm) and enolic OH (~16 ppm) lie **outside the acquired window** (spectrum spans −0.50 to 8.49 ppm), so they are not observable in this dataset.

```json
{"peaks": [{"shift": 7.544, "range": [7.478, 7.580], "mult": "d", "J": [15.79], "integral": 1.98}, {"shift": 7.315, "range": [7.283, 7.350], "mult": "d", "J": [1.97], "integral": 2.10}, {"shift": 7.148, "range": [7.114, 7.178], "mult": "dd", "J": [8.18, 1.99], "integral": 2.00}, {"shift": 6.822, "range": [6.796, 6.862], "mult": "d", "J": [8.10], "integral": 2.02}, {"shift": 6.750, "range": [6.718, 6.783], "mult": "d", "J": [15.80], "integral": 2.03}, {"shift": 6.060, "range": [6.022, 6.096], "mult": "s", "J": [], "integral": 1.00}, {"shift": 3.835, "range": [3.788, 3.878], "mult": "s", "J": [], "integral": 6.81}, {"shift": 3.40, "range": [3.00, 3.64], "mult": "br s", "J": [], "integral": 17.35}, {"shift": 2.500, "range": [2.428, 2.568], "mult": "quint", "J": [1.9], "integral": 1.24}, {"shift": 1.054, "range": [1.02, 1.09], "mult": "m", "J": [], "integral": 0.07}]}
```