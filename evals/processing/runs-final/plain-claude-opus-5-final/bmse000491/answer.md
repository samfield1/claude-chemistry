## Processing (nmrglue, 500.1 MHz 1H, D₂O, `zgpr`)

| step | what I did |
|---|---|
| read | TD = 32768 → 16384 complex points, SW = 7002.8 Hz (14.01 ppm), SFO1 = 499.8423 MHz, NS = 4 |
| digital filter | Bruker DSP group delay removed (DECIM 24 / DSPFVS 12, 68 pts) |
| window | exponential, LB = 0.3 Hz (lines are ~1.3 Hz wide, so only light apodisation) |
| zero-fill / FT | → 65536 pts, complex FT, reversed |
| phase | PH0 = +37.6°, PH1 = −50.1° — obtained by fitting complex Lorentzians to 9 isolated lines across the spectrum and regressing the fitted phases vs. frequency (residual phase of each line then < 1°) |
| baseline | asymmetric-least-squares (λ=10⁷, p=0.001) on the real part; residual offset < 0.01 % of the tallest peak in all signal-free windows |
| reference | sharp 1.3-Hz line at the right edge set to **0.000 ppm** (DSS/TMS-silyl; its CH₂ multiplets at 0.65 / ~1.73 / 2.90 ppm are also present) → axis shifted by −0.0368 ppm |

Figure written to **`spectrum.png`** (full spectrum + ×25 trace + 8 zoom panels with the integral regions shaded). Quick look (√-intensity, 0.02-ppm bins):

```
 7.27 |##############            <- sharp singlet
 3.07 |################          <- d, J=3.5
 2.03 |###############
 2.01 |###################
 1.99 |######################    <- 4H forest 1.84-2.05
 1.95 |###################
 1.91 |#############
 1.73 |############             <- broad m
 1.63 |#######################  <- d, J=9.6
 1.61 |######################
 1.35 |############################################################
 1.29 |#######################################################
 0.95 |#########################################################
 0.65 |#####                    (DSS CH2)
 0.01 |#############            (DSS, 0.00 ppm)
```
Nothing above noise between 3.3–4.4, 5.1–7.0 and 7.5–11 ppm (water notch at 4.66 ppm from the presaturation).

## Peak table

Integrals normalised so that the three dominant singlets = 3 H each (they are CH₃: single Lorentzians, 1.5–1.8 Hz wide, with ¹³C satellites at ±63–65 Hz → ¹J(CH) ≈ 126–129 Hz).

| # | δ (ppm) | region (ppm) | mult. | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|---|
| 1 | 7.267 | 7.255–7.280 | s | – | 0.15 | sharp (1.2 Hz), minor component |
| 2 | 3.073 | 3.050–3.095 | d | 3.5 | 0.75 | on a broad unresolved base |
| 3 | 1.950 | 1.840–2.055 | m | – | 4.03 | dense 2nd-order forest, ~85 Hz wide |
| 4 | 1.725 | 1.698–1.768 | m | – | 0.83 | unresolved, FWHM ≈ 6 Hz |
| 5 | 1.617 | 1.593–1.648 | d | 9.6 | 1.02 | sharp doublet (1.6263/1.6072) |
| 6 | 1.346 | 1.330–1.362 | s | – | 2.92 | ¹J(CH) = 129 Hz |
| 7 | 1.294 | 1.279–1.310 | s | – | 3.04 | ¹J(CH) = 128 Hz |
| 8 | 0.941 | 0.926–0.957 | s | – | 3.04 | ¹J(CH) = 126 Hz |
| 9 | 0.647 | 0.634–0.662 | m | – | 0.03 | DSS, SiCH₂ |
| 10 | 0.000 | −0.013–0.013 | s | – | 0.14 | DSS Si(CH₃)₃, chemical-shift reference |

Notes / caveats
- Peaks 6 and 7 are 25.9 Hz apart. That is far too large for ³J(H,H) between a CH₃ and a CH, and their integrals match that of peak 8 individually, so I report them as **two independent methyl singlets**, not one doublet (if they were a P- or F-coupled CH₃ doublet, the pair would be one 3 H signal at δ 1.320, J = 25.9 Hz).
- Excluded from the table (all < 2 % of a methyl): the ¹³C satellites of peaks 6–8 (1.217/1.475, 1.166/1.422, 0.817/1.065 ppm), residual-water sidebands at 4.83/5.00 ppm, and ~0.4 H of broad trace humps spread over 2.1–3.0 ppm.
- The non-integral integrals of peaks 1–5 vs. the 9 H of methyls indicate this is **not a single pure compound** — there is at least one sharp-line major species (the three CH₃ singlets, the 1.617 d) plus broader minor species.
- Integration uncertainty ≈ ±3 % for the strong signals, ±10 % for peaks 1, 9 (small, sitting on broad features).

```json
{"peaks": [{"shift": 7.267, "range": [7.255, 7.280], "mult": "s", "J": [], "integral": 0.15}, {"shift": 3.073, "range": [3.050, 3.095], "mult": "d", "J": [3.5], "integral": 0.75}, {"shift": 1.950, "range": [1.840, 2.055], "mult": "m", "J": [], "integral": 4.03}, {"shift": 1.725, "range": [1.698, 1.768], "mult": "m", "J": [], "integral": 0.83}, {"shift": 1.617, "range": [1.593, 1.648], "mult": "d", "J": [9.6], "integral": 1.02}, {"shift": 1.346, "range": [1.330, 1.362], "mult": "s", "J": [], "integral": 2.92}, {"shift": 1.294, "range": [1.279, 1.310], "mult": "s", "J": [], "integral": 3.04}, {"shift": 0.941, "range": [0.926, 0.957], "mult": "s", "J": [], "integral": 3.04}, {"shift": 0.647, "range": [0.634, 0.662], "mult": "m", "J": [], "integral": 0.03}, {"shift": 0.000, "range": [-0.013, 0.013], "mult": "s", "J": [], "integral": 0.14}]}
```