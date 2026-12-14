## Processing

| step | what was done |
|---|---|
| read | Bruker `fid`, TD=32768 (16384 complex), SW = 7002.8 Hz (14.01 ppm), SFO1 = 499.8423 MHz, D2O, `zgpr` (presat), NS=4 |
| digital filter | group delay removed (DECIM 24 / DSPFVS 12, grpdly ≈ 70.2 pts) — without this the whole spectrum is unphasable |
| window / FT | exponential, LB = 0.3 Hz (lines are ~1.2 Hz wide, so almost no broadening), zero-fill 16k → 64k, complex FT |
| phase | p0/p1 fixed on the two **isolated singlets** (2.776 and the DSS CH₃) by lineshape-symmetry: φ(δ) = +1.9° + 3.95°·δ (p0 ≈ +2°, p1 ≈ +55° over the sweep). Checked: no dispersive lobes left on the 18 M-high line (±2…±40 Hz wings now symmetric to <5 %) |
| baseline | peak-masked (>5σ, mask dilated ±0.05 ppm) smoothness-penalised LS baseline (λ=1e9) subtracted. Blank-region means are now 0 ± 1σ everywhere (σ = 1.2·10³; S/N of tallest line ≈ 15 000:1) |
| referencing | **DSS set to 0.000 ppm** (raw axis needed +0.108 ppm). Confirmed by all four DSS lines: 0.000 (9H), 0.621, 1.757, 2.914 → lit. 0.00/0.63/1.76/2.92. Residual HDO then sits at 4.6–4.8 ppm (presat hole ≈ 4.81), as expected |

```
FULL 1H SPECTRUM (bmse000396, DSS = 0 ppm)  [8.00 -> -0.45 ppm | sqrt y]
   |                                                           #
   |                                                           #
   |                                                           #
   |                                                           #       <- 2.776 (s)
   |                                                           #
   |                                                           #
   |                                                     #     #
   |      #                                              #     #
   |      #                                              #     #
   |     ##            5.07              3.32            #     #
   |     ##             |                 |              #     #
   |     ##             #                 #              #     #                              #
   |     ##             #                 #             ##   # ###                            #  <- DSS
   +------------------------------------------------------------------------------------------------
    8.00        6.79         5.59          4.38         3.17          1.96         0.76        -0.45
```

Expansions (linear y):

```
AROMATIC 7.53->7.37                        5.074 dd (J 7.84, 5.10)
 |                    #                     |             #
 |                #  ###                    |        ##   ##       #
 |               #######                    |        ### ###      ###
 |              ########                    |       ####  ####    ###
 |        ##   #########    ###             |      ######  ###   #####
 |      ###### ###########  #####  ##       |     #####################
 +----------------------------------        +--------------------------------
   7.50     7.48    7.45   7.42  7.40        5.11    5.09   5.07   5.04

3.317 m (AB of ABX)                        2.776 s  (w1/2 = 1.46 Hz)
 |       #                                   |              #
 |       ##                                  |              ##
 |      ####   #   #                         |             ####
 |      #### ### ###                         |            ######
 |     ##################                    |          #########
 +----------------------------------         +--------------------------------
   3.36    3.33   3.31  3.29  3.26             2.82   2.80   2.78  2.76
```
Full-resolution figure written to **`spectrum_final.png`** (full spectrum + the 4 analyte expansions + the 4 DSS expansions).

## Peaks, multiplicities, J and integrals

Integrals are normalised so the four analyte multiplets sum to 13 H (1 H = 1.08·10⁷ a.u.); they come out as 5 : 1 : 3 : 4 within 5 %.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment / notes |
|---|---|---|---|---|---|
| 7.459 | 7.380–7.530 | m (2nd-order AA′BB′C) | app. J_ortho ≈ 7.4 | **5.13 (5H)** | monosubstituted phenyl, all 5 H within 0.09 ppm |
| 5.074 | 5.030–5.120 | **dd** | **7.84, 5.10** | **0.95 (1H)** | X part of an ABX (4 equal lines, 2542.8/2537.7/2534.9/2529.8 Hz) |
| 3.317 | 3.250–3.370 | m (AB part of the ABX, strongly coupled) | **13.0** (gem), 7.8 / 5.1 (vic, = the dd above) | **2.95 (3H)** | δA 3.3235, δB 3.311 (Δν ≈ 6 Hz); 2 H of CH₂ + ~1 H of an overlapping resonance |
| 2.776 | 2.735–2.820 | **s** | – | **3.97 (4H)** | sharpest line (1.46 Hz); ¹³C satellites at ±71.7 Hz ⇒ ¹J_CH = 143.5 Hz |
| 2.914 | 2.890–2.945 | t (~8) | ~8 | 0.04 | DSS CH₂–SO₃ (2H) – sits on the ¹³C satellite of 2.776 |
| 1.757 | 1.700–1.810 | m (quint-like) | ~8 | 0.013 | DSS middle CH₂ (2H) |
| 0.621 | 0.580–0.680 | m (t-like) | ~8.5 | 0.017 | DSS Si–CH₂ (2H) |
| 0.000 | −0.040–0.040 | s | – | 0.055 | DSS Si(CH₃)₃ (9H) — chemical-shift reference |

Trace signals (each ≤0.04 H, not tabulated): 7.618, 7.308, 4.017, 3.462, 3.175 ppm, plus the broad residual HDO at 4.6–4.8 ppm (presaturated, excluded from all integrals).

Consistency check: the 7.8 / 5.1 Hz pair appears in both the 5.074 dd and the 3.32 multiplet, and 3.32 integrates to 2 H of CH₂ + 1 H extra — i.e. an Ar–CH(5.07)–CH₂(3.32) ABX fragment with a third proton overlapping at 3.32; the 2.776 singlet (4 H, ¹J_CH 143 Hz) carries no couplings.

```json
{"peaks": [
  {"shift": 7.459, "range": [7.380, 7.530], "mult": "m", "J": [7.4], "integral": 5.13},
  {"shift": 5.074, "range": [5.030, 5.120], "mult": "dd", "J": [7.84, 5.10], "integral": 0.95},
  {"shift": 3.317, "range": [3.250, 3.370], "mult": "m", "J": [13.0, 7.8, 5.1], "integral": 2.95},
  {"shift": 2.776, "range": [2.735, 2.820], "mult": "s", "J": [], "integral": 3.97},
  {"shift": 2.914, "range": [2.890, 2.945], "mult": "t", "J": [8.0], "integral": 0.04},
  {"shift": 1.757, "range": [1.700, 1.810], "mult": "m", "J": [8.0], "integral": 0.013},
  {"shift": 0.621, "range": [0.580, 0.680], "mult": "m", "J": [8.5], "integral": 0.017},
  {"shift": 0.000, "range": [-0.040, 0.040], "mult": "s", "J": [], "integral": 0.055}
]}
```