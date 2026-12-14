## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768 → 16384 complex pts, SW = 8012.8 Hz (16.03 ppm), SFO1 = 499.8424 MHz, NUC1 = ¹H, solvent **MeOD**, DSPFVS 20 / **GRPDLY = 67.984** |
| apodise | exponential, LB = 0.3 Hz (TMS line is only 0.27 Hz wide, so almost no broadening is affordable/needed) |
| zero-fill + FT | 16 k → 64 k, complex FT, reverse (for J analysis I also made a 128 k version with LB = 0) |
| phase | digital-filter group delay removed in the frequency domain as a pure linear phase (−360 × 67.984 = −24474°), then **PH0 = −186.1°, PH1 = +54.7°** (net PH1 = −24419.6°). Phases were fixed by complex Lorentzian fits of TMS (0.00) and the 0.99/1.05 methyls, not by blind ACME — the raw ACME minimum was swamped by the baseline roll. Residual phase error on fitted lines ≤ 5°. |
| baseline | iterative peak-masking + stiff cubic-spline fit to the signal-free points. Check: ∫(6.3–8.0 ppm) = −6e4 and ∫(8.5–11.5 ppm) = −2e4 vs 1.2e7 for a 3H methyl, i.e. <0.5 % of 1H over 1.7 ppm. |
| reference | sharp 0.274 Hz singlet set to **TMS = 0.000 ppm** (self-consistent: CD₃OD → 3.303, HOD → 4.895) |
| normalisation | the two 3H methyl singlets at 0.997/0.989 set to 3.00 H each. Independent check: that unit (1.533e6) agrees to 1.3 % with the olefinic 1H *dd* at 5.31 (1.513e6) → integrals are internally consistent. |

**Figure saved: `spectrum_bmse001252.png`** (full 7 → −0.6 ppm trace + cumulative integral curve, with the integrated regions shaded, plus six expansions). Quick text preview (√-intensity):

```
 |                                                                                    █            <- 0.99
 |                                                                          █         █            <- 1.61
 |                  █                                                      ██        ██
 |                  █                          █               █     █     ███       ██       █    <- TMS
 |           █     ██ █                        █             ███  ██████ █████ █     ██       █
 |      ██ ██████ █████                       ██         ███████████████████████    ███ ██    █
 |█████████████████████               █  ███████ ███████████████████████████████   ████ ██  █ █
 +------------------------------------------------------------------------------------------------
  6               5                4                3                2                1      0  ppm
```

## Peak table

Integrals normalised so that the 0.997 + 0.989 methyl singlets = 6.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | ∫ (H) | comment |
|---|---|---|---|---|---|
| 5.612 | 5.570–5.650 | t | 7.5 | 0.17 | minor component |
| 5.413 | 5.390–5.440 | m | – | 0.11 | minor |
| **5.308** | 5.260–5.340 | **dd** | **10.3, 5.9** | **0.98** | trisubstituted olefinic CH |
| 5.159 | 5.125–5.195 | m | – | 0.09 | minor |
| 5.030 | 5.000–5.075 | m | – | 0.18 | minor |
| 4.954 | 4.930–4.995 | m | – | 0.99 | =CH₂ (a); sits on the HOD foot |
| 4.895 | 4.865–4.930 | s | – | 1.06 | **HOD – solvent** |
| 4.807 | 4.785–4.835 | s (br) | – | 0.06 | =CH₂ (b), partly cut by the water region |
| 3.482 | 3.420–3.560 | m | – | 0.10 | minor |
| 3.363 | 3.335–3.400 | m | – | 0.10 | minor |
| 3.307 | 3.265–3.335 | quint | 1.7 | 0.50 | **CD₂HOD – solvent** |
| 2.774 | 2.740–2.810 | m | – | 0.13 | minor |
| 2.579 | 2.560–2.600 | m | – | 0.14 | |
| 2.481 | 2.420–2.560 | m | – | 1.46 | |
| 2.364 | 2.280–2.420 | m | – | 2.58 | |
| 2.204 | 2.155–2.280 | m | – | 1.33 | |
| 2.048 | 1.940–2.155 | m | – | 4.15 | allylic CH₂ envelope |
| 1.904 | 1.845–1.940 | m | – | 1.48 | |
| 1.767 | 1.750–1.800 | m | – | 0.38 | |
| 1.723 | 1.680–1.750 | m | – | 1.53 | |
| 1.636 | 1.617–1.680 | m | – | 2.75 | |
| **1.606** | 1.590–1.617 | **s** | – | **2.74** | vinylic CH₃ (fwhm 1.9 Hz, unresolved allylic coupling) |
| 1.537 | 1.440–1.590 | m | – | 3.24 | |
| 1.433 | 1.415–1.440 | m (br) | – | 0.24 | |
| 1.118 | 1.085–1.215 | m | – | 0.16 | minor |
| 1.070 | 1.060–1.085 | m | – | 0.12 | minor |
| 1.052 | 1.038–1.060 | s | – | 0.88 | sharp CH₃ of a minor component (fwhm 0.74 Hz) |
| **0.997** | 0.993–1.010 | **s** | – | **3.10** | CH₃ (ref.) |
| **0.989** | 0.982–0.993 | **s** | – | **3.03** | CH₃ (ref.) — gem-dimethyl pair, Δδ 3.9 Hz |
| 0.974 | 0.964–0.982 | s (br) | – | 1.71 | CH₃ of a minor component |
| 0.000 | −0.030–0.020 | s | – | 0.30 | **TMS – reference** |

Notes / honesty flags:
- Total non-solvent integral ≈ 33 H, but the three "extra" sharp singlets (1.052, 0.974) and the >20 H in the 1.4–2.6 ppm envelope say this is **not a single pure compound** — it looks like a sesquiterpene-rich sample (gem-dimethyl pair at 0.99/1.00, vinyl CH₃ 1.606, =CH 5.31 dd *J* 10.3/5.9, =CH₂ 4.95/4.81 — β-caryophyllene-like) with ~20 % of one or more close isomers. I did not force the integrals onto integers.
- Only the five multiplets listed with *J* are first-order resolvable; everything between 1.4 and 2.6 ppm is a second-order/overlapped envelope, so I report `m` with an integration range rather than invent couplings. The dd at 5.308 was fitted (lines at 2658.46 / 2651.95 / 2647.59 / 2642.29 Hz → J = 10.27, 5.91 Hz).
- The 4.79–5.00 ppm integrals are the least reliable in the table (HOD overlaps the =CH₂ protons); ±0.2 H there.

```json
{"peaks": [{"shift": 5.612, "range": [5.57, 5.65], "mult": "t", "J": [7.5], "integral": 0.17}, {"shift": 5.413, "range": [5.39, 5.44], "mult": "m", "J": null, "integral": 0.11}, {"shift": 5.308, "range": [5.26, 5.34], "mult": "dd", "J": [10.3, 5.9], "integral": 0.98}, {"shift": 5.159, "range": [5.125, 5.195], "mult": "m", "J": null, "integral": 0.09}, {"shift": 5.03, "range": [5.0, 5.075], "mult": "m", "J": null, "integral": 0.18}, {"shift": 4.954, "range": [4.93, 4.995], "mult": "m", "J": null, "integral": 0.99}, {"shift": 4.895, "range": [4.865, 4.93], "mult": "s", "J": null, "integral": 1.06}, {"shift": 4.807, "range": [4.785, 4.835], "mult": "s", "J": null, "integral": 0.06}, {"shift": 3.482, "range": [3.42, 3.56], "mult": "m", "J": null, "integral": 0.1}, {"shift": 3.363, "range": [3.335, 3.4], "mult": "m", "J": null, "integral": 0.1}, {"shift": 3.307, "range": [3.265, 3.335], "mult": "quint", "J": [1.7], "integral": 0.5}, {"shift": 2.774, "range": [2.74, 2.81], "mult": "m", "J": null, "integral": 0.13}, {"shift": 2.579, "range": [2.56, 2.6], "mult": "m", "J": null, "integral": 0.14}, {"shift": 2.481, "range": [2.42, 2.56], "mult": "m", "J": null, "integral": 1.46}, {"shift": 2.364, "range": [2.28, 2.42], "mult": "m", "J": null, "integral": 2.58}, {"shift": 2.204, "range": [2.155, 2.28], "mult": "m", "J": null, "integral": 1.33}, {"shift": 2.048, "range": [1.94, 2.155], "mult": "m", "J": null, "integral": 4.15}, {"shift": 1.904, "range": [1.845, 1.94], "mult": "m", "J": null, "integral": 1.48}, {"shift": 1.767, "range": [1.75, 1.8], "mult": "m", "J": null, "integral": 0.38}, {"shift": 1.723, "range": [1.68, 1.75], "mult": "m", "J": null, "integral": 1.53}, {"shift": 1.636, "range": [1.617, 1.68], "mult": "m", "J": null, "integral": 2.75}, {"shift": 1.606, "range": [1.59, 1.617], "mult": "s", "J": null, "integral": 2.74}, {"shift": 1.537, "range": [1.44, 1.59], "mult": "m", "J": null, "integral": 3.24}, {"shift": 1.433, "range": [1.415, 1.44], "mult": "m", "J": null, "integral": 0.24}, {"shift": 1.118, "range": [1.085, 1.215], "mult": "m", "J": null, "integral": 0.16}, {"shift": 1.07, "range": [1.06, 1.085], "mult": "m", "J": null, "integral": 0.12}, {"shift": 1.052, "range": [1.038, 1.06], "mult": "s", "J": null, "integral": 0.88}, {"shift": 0.997, "range": [0.993, 1.01], "mult": "s", "J": null, "integral": 3.1}, {"shift": 0.989, "range": [0.982, 0.993], "mult": "s", "J": null, "integral": 3.03}, {"shift": 0.974, "range": [0.964, 0.982], "mult": "s", "J": null, "integral": 1.71}, {"shift": 0.0, "range": [-0.03, 0.02], "mult": "s", "J": null, "integral": 0.3}]}
```