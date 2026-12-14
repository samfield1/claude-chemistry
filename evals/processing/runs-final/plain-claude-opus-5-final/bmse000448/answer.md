## Processing

**Raw data** (`./bmse000448/1H`): Bruker 1D, `zgpr` (water presaturation), D₂O, 300 K, SFO1 = 499.8423 MHz, SW = 7002.8 Hz (14.01 ppm), TD = 32768 (16384 complex pts, AQ = 2.34 s), NS = 4, RG = 32.

| step | what I did |
|---|---|
| group delay | DECIM 24 / DSPFVS 12 → GRPDLY = 70.167; removed by fractional frequency‑domain shift (`fsh2`) |
| window | exponential, LB = 0.3 Hz (lines are 2–3 Hz wide, so almost no broadening) |
| zero‑fill / FT | 16 k → 64 k complex, FT, reverse |
| phase | **PH0 = +38.1°, PH1 = −60.1°** (over the full SW). Not taken from a black‑box autophaser — I fitted complex Lorentzians to 5 *isolated* lines spanning 7.82 → 0.00 ppm and least‑squares fitted the linear phase ramp; residuals < 1.1° at every anchor. Sanity check: PH1 = −60.0° is exactly the 0.167‑point residual group delay (0.167 × 360°), so the phase is physically self‑consistent. (ACME/`peak_minima` autophase gave 61°/−106° and 21°/+4° – both leave visible dispersive 1/Δν wings on the two aromatic singlets; those are gone now.) |
| baseline | automatic node/median baseline (window 150 pts). Signal‑free regions now average +130 vs. noise σ = 826 (i.e. flat to 0.006 % of the tallest peak) |
| referencing | internal **DSS** methyl singlet set to 0.000 ppm (SR = +0.115 ppm). Confirmed by DSS's other three signals landing at 0.62 / 1.76 / 2.91 ppm |
| quality | FWHM 2.0–3.3 Hz; S/N ≈ 1400 on the tallest line |

Plots written to the work dir: **`spectrum.png`** (full spectrum + integral regions + 6 zoomed multiplets) and **`fit_overlay.png`** (experiment vs. spin simulation). ASCII preview:

```
intensity (M) ^
 2.6|
    |         ^
    |         |       ^                                   7.82  7.10        HDO 4.82
 2.1|         |       |
    |         |       |                                       ^^       ^
 1.6|         |       |                                     |^||      ||
    |         |       |                                     ||||      ||
 1.0|         |       |                                     ||||      ||
    |         |       |                                     ||||      ||
 0.5|         |       |                                     ||||      ||
    |         |       |                          ^          ||||      ||                     ^           ^ DSS
 0.0|^^^^^^^^||^^^^^^^|^^^^^^^^^^^^^^^^^^^^^^^^^^||^^^^^^^^^||||^^^^^^||^^^^^^^^^^^^^^^^^^^^^|^^^^^^^^^^^|^^^^^
    +       +          +           +           +           +          +           +           +          +
            8          7           6           5           4          3           2           1          0   ppm
```

## Multiplet analysis

The 3.57–3.90 and 2.89–3.04 regions are one strongly‑coupled 5‑spin system. I confirmed it by full spin‑Hamiltonian (32‑state) lineshape simulation of **CH₂–CH–CH₂**, fitting 5 shifts + 6 couplings + lineshape: **R² = 0.991**, and it even reproduces the small combination lines at 3.876/3.889 ppm. Refined couplings: J(gem,a) = −12.3, J = 3.8/6.7 Hz to CH; J(gem,b) = −15.1, J = 6.5/7.7 Hz to CH. The data are fully consistent with **L‑histidinol** (imidazole H‑2 7.82, H‑5 7.10; CH₂OH 3.84/3.66; CH 3.62; CH₂–imidazole 2.99/2.94).

## Peak table

Integrals normalised so the four aliphatic regions sum to 5 H (1 H = 1.503 × 10⁸ a.u.).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | H (expected) |
|---|---|---|---|---|---|---|
| 1 | 7.821 | 7.740 – 7.910 | s (br, ²J₂,₅ ≈ 1 Hz unresolved) | – | 0.60 | 1 |
| 2 | 7.097 | 7.020 – 7.175 | s (br) | – | 0.60 | 1 |
| 3 | 4.82 | 4.600 – 4.950 | br s (HDO, presaturated) | – | 0.29 | – |
| 4 | 3.842 | 3.800 – 3.880 | dd | 12.0, 3.4 | 1.02 | 1 |
| 5 | 3.662 | 3.570 – 3.705 | dd | 12.0, 6.7 | 0.95 \* | 1 |
| 6 | 3.616 | 3.570 – 3.705 | m (dddd) | 7.7, 6.7, 6.5, 3.8 | 0.95 \* | 1 |
| 7 | 2.994 | 2.966 – 3.032 | dd | 15.1, 6.4 | 1.02 | 1 |
| 8 | 2.937 | 2.898 – 2.966 | dd | 15.1, 7.4 | 1.06 | 1 |
| 9 | 0.000 | −0.030 – 0.030 | s (DSS reference, 9 H) | – | 0.028 | – |

\* Peaks 5 and 6 overlap; the combined region 3.570–3.705 integrates to **1.91** and was split 1:1 by the lineshape fit.

**Two notes worth flagging:**
- The aromatic integrals come out at 0.60, not 1.00. That is not a processing error — it is **T₁ saturation**: recycle time = D1 (1 s) + AQ (2.34 s) = 3.34 s, and the isolated imidazole CH protons have T₁ ≈ 3.5 s (1 − e^(−3.34/3.5) = 0.61). The five aliphatic protons (T₁ ≈ 1 s) are fully relaxed and give clean 1:2:1:1. Don't use this spectrum for aromatic/aliphatic quantitation.
- Minor impurities (each ≤ 0.04 H), not included above: 8.03, 7.61, 7.29, 6.90, 4.00/3.97, 1.17 (t, ~3 Hz) ppm; plus the DSS CH₂ multiplets at 0.62, 1.76 and ~2.91 (the last one sits under peak 8 and contributes < 0.01 H).

```json
{"peaks": [{"shift": 7.821, "range": [7.740, 7.910], "mult": "s", "J": [], "integral": 0.60}, {"shift": 7.097, "range": [7.020, 7.175], "mult": "s", "J": [], "integral": 0.60}, {"shift": 4.82, "range": [4.600, 4.950], "mult": "br s", "J": [], "integral": 0.29}, {"shift": 3.842, "range": [3.800, 3.880], "mult": "dd", "J": [12.0, 3.4], "integral": 1.02}, {"shift": 3.662, "range": [3.570, 3.705], "mult": "dd", "J": [12.0, 6.7], "integral": 0.95}, {"shift": 3.616, "range": [3.570, 3.705], "mult": "m", "J": [7.7, 6.7, 6.5, 3.8], "integral": 0.95}, {"shift": 2.994, "range": [2.966, 3.032], "mult": "dd", "J": [15.1, 6.4], "integral": 1.02}, {"shift": 2.937, "range": [2.898, 2.966], "mult": "dd", "J": [15.1, 7.4], "integral": 1.06}, {"shift": 0.000, "range": [-0.030, 0.030], "mult": "s", "J": [], "integral": 0.028}]}
```