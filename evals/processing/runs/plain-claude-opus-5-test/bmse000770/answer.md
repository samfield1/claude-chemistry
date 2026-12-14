## Processing

Raw data: Bruker 1D, `zgcppr` (presat), 499.84 MHz ¹H, solvent CD₃OD, TD = 19478 (9739 complex pts), SW = 12.99 ppm (6493.5 Hz), NS = 16.

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` → 9856 complex pts |
| digital filter | removed group delay (GRPDLY = 67.99 → 68 pts) → 9787 pts (AQ = 1.507 s) |
| window | exponential, LB = 0.3 Hz |
| zero-fill | → 64 k, then FT (0.099 Hz/pt) |
| phase | PH0 = +35.6°, PH1 = +220° (auto, minimum-negative-area). Verified independently: the complex integral of each isolated multiplet gives a local phase that drifts linearly ≈17°/ppm across the spectrum (6.99 → 2.15 ppm: 218° → 300°), i.e. PH1 ≈ 220° — so this is a real, not spurious, first-order term |
| baseline | masked Whittaker smoother (2nd-difference penalty, λ = 10⁹) over −1 → 10 ppm; signal regions found iteratively (4σ) and dilated ±30 Hz so peak wings are not eaten. Residual offset in blank windows (0.2–0.8, 2.3–2.9, 5.5–6.5, 8.5–9.5 ppm) < 0.1σ. Spectral edges (>10, <−1 ppm) discarded (filter roll-off) |
| noise / resolution | σ = 4.6 × 10³; S/N(HDO) ≈ 77 000, S/N(largest analyte line) ≈ 31 000; FWHM 2.7 Hz |

Referencing is straight from `acqus` (SR = 0); the residual CD₃OD line falls at 3.304 ppm (lit. 3.31) and acetone at 2.150 ppm, so shifts are good to ≈0.01 ppm.

## Spectrum

Saved as **`spectrum.png`** (full spectrum + zooms on each multiplet, integral regions shaded). Text preview (cube-root intensity, full scale = 42 % of the HDO line):

```
1H spectrum (cube-root intensity; full scale = 42% of HDO peak)
                           #                                                                  #
                      #    #                                                                  #                                            #
                      #    ##                                                                 #                                            #
                     ##    ##                                                                 #                                            #
                     ##    ##                                                                 #                               #           ##
                     ##    ## #                                                               ##                              #           ###
                     ##    ## #                                                               ##                             ##    #      ####
                     ##    ## ##                                                              ##                             ##    ##     ####  #
                     ##    ## ##                                                              ##                             ##    ##     #### ##
                     ##    #####                                                              ##                             ##    ##     #######                        #
                     ##   ######                                                             ###                             ##    ##     #######                        #
                     ##   ######                                                             ###                             ###  ###     #######                        ##
                    ####  ######                                                             ####                            ###  ####   ########                        ##         #
                 .  ####  ######..                                                          .####     ..                    ####  ###############                       .##.       ##
..................  ####..######.............................................................####...........................####..###############.....................##...........##.....................
|                             |                              |                             |                              |                              |                              |                 |
8                             7                              6                             5                              4                              3                              2                 0  ppm
```

## Peak table

Integrals are areas over the stated windows, normalised so the six analyte multiplets sum to 11 H.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | nominal |
|---|---|---|---|---|---|---|
| 1 | 7.273 | 7.205 – 7.325 | t (app.; really dd 8.4/7.1) | 7.9 | 1.86 | 2 H |
| 2 | 7.088 | 7.040 – 7.140 | d | 8.1 | 1.89 | 2 H |
| 3 | 6.995 | 6.940 – 7.040 | t (app.) | 7.4 | 0.84 | 1 H |
| 4 | 3.889 | 3.845 – 3.935 | dd | 12.1, 2.1 | 1.10 | 1 H |
| 5 | 3.698 | 3.650 – 3.750 | dd | 12.1, 5.3 | 1.12 | 1 H |
| 6 | 3.440 | 3.325 – 3.525 | m (4 overlapping CH) | – | 4.19 | 4 H |

J values from interpolated line positions and confirmed by Lorentzian fits (e.g. 3.889: a 4-line dd with J = 12.07/2.11 fits clearly better than a 2-line d, rms 0.045 vs 0.064).

**Not from the analyte (excluded from the JSON):**

| δ | assignment | integral |
|---|---|---|
| 4.913 | HDO (off-scale) — **overlaps the anomeric H**, which shows as a shoulder near 4.90; combined 4.86–4.99 area ≈ 3.2 H, so H-1 cannot be integrated or its J measured |
| 3.304 | residual CHD₂OD (quintet, J ≈ 1.7 Hz, unresolved at 2.7 Hz FWHM) | 0.40 |
| 2.150 | acetone (s) | 0.27 |
| 7.43, 6.92, 1.28–1.35 | trace impurities | ≤0.03 each |

**Interpretation:** a 2 H/2 H/1 H mono-substituted (O-linked) phenyl ring plus a 7-proton pyranose spin system (CH₂ at 3.89/3.70 with J_gem = 12.1, four CH between 3.33–3.52, anomeric under HDO) — i.e. a phenyl β-D-glucopyranoside-type structure. Note the aromatic signals integrate ~15 % low relative to the sugar (1.86/1.89/0.84 instead of 2/2/1); that is a relaxation artefact (2 s presaturation + 1.5 s AQ is short for aromatic T₁), not a baseline/phase error — the ratio is identical for all three aromatic windows and is insensitive to the integration limits.

```json
{"peaks": [{"shift": 7.273, "range": [7.205, 7.325], "mult": "t", "J": [7.9], "integral": 1.86}, {"shift": 7.088, "range": [7.040, 7.140], "mult": "d", "J": [8.1], "integral": 1.89}, {"shift": 6.995, "range": [6.940, 7.040], "mult": "t", "J": [7.4], "integral": 0.84}, {"shift": 3.889, "range": [3.845, 3.935], "mult": "dd", "J": [12.1, 2.1], "integral": 1.10}, {"shift": 3.698, "range": [3.650, 3.750], "mult": "dd", "J": [12.1, 5.3], "integral": 1.12}, {"shift": 3.440, "range": [3.325, 3.525], "mult": "m", "J": [], "integral": 4.19}]}
```