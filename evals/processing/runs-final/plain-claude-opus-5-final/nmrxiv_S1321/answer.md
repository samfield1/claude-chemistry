## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` (TD = 16384 → 8192 complex pts), SW = 2403.85 Hz (3.433 ppm), SFO1 = 700.1510 MHz, O1 = 980.21 Hz, CDCl₃, `zg`, NS = 4 |
| digital filter | DSPFVS 12 / DECIM 64 → group delay 72.375 pts, removed as a frequency‑domain linear phase (keeps the fractional part, avoids a residual PH1) |
| DC / window / ZF | FID DC offset removed, EM lb = 0.3 Hz, zero‑fill 8192 → 32768, first point ×0.5 |
| FT + phase | complex FT; PH0 = +111.7°, PH1 = –7.6° (ACME auto‑phase, refined by minimising negative area; residual negative/positive area = 0.5 %) |
| baseline | airPLS (λ = 1e7) + constant offset from signal‑free windows; flat to ≈ ±1 k on a 19.7 M peak |
| reference | sharp singlet at –0.0021 ppm set to 0.000 (TMS) → SR = +1.5 Hz |
| quality | line width (TMS) 1.49 Hz, lines are Voigt (η_Lorentz ≈ 0.34); noise ≈ 270 → S/N ≈ 7·10⁴ |

⚠️ Note the acquisition window is only **–0.24 → 3.00 ppm** (narrow SW), so nothing outside that region exists in this dataset (no CHCl₃/olefinic region).

Figure written to `spectrum.png` (full spectrum + 4 expansions). ASCII overview (cube‑root intensity scale):

```
                                                              #
                                                             ##   ####
                                                             ##   ####
                                                             ##   ####
                                                             ##   ####
                              #                              ##   ####
                              ##                             ##   ####
                              ##                             ##   ####     #                    #
              ##          #   ##                       #     ## # ####     #                    ##  #
              ##          #   ##                      ##     ## # ####    ##                    ##  #
              ##         ##   ##                      ###    ## # ####    ##                    ##  #
              ##         ##   ##         #            ###    ## # ####    ##                    ##  #
              ##         ##   ##         #            ### ## #### ####    ##                    ##  ##
              ##         ##   ##         ##           ###### ############ ##                    ##  ##
              ####       #######  ##     ##        ###################### ##     #              ### ###
         ###########  ## ###########  #######  # # ###############################          ############
-------------------------------------------------------------------------------------------------------
.0             2.5              2.0              1.5              1.0              0.5             0.0  ppm
```

## Peaks, multiplets, integrals

Integrals = numerical sums over the listed windows (satellites excluded), normalised so the ten analyte multiplets = 16 H. Multiplicities/J from Voigt multiplet fitting (line width constrained to the 1.9 Hz natural width so small J's are not faked).

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral | nominal | assignment |
|---|---|---|---|---|---|---|---|
| 1 | 2.546 | 2.513–2.578 | ddd | 18.8, 2.6, 1.3 | 0.97 | 1 H | H‑2a (CH₂ α to C=O) |
| 2 | 2.218 | 2.185–2.252 | dq | 7.5, 1.3 | 0.80 | 1 H | H‑4 (CH–CH₃) |
| 3 | 2.070 | 2.039–2.100 | d | 18.8 | 0.96 | 1 H | H‑2b |
| 4 | 1.755 | 1.742–1.768 | s | – | 0.06 | – | minor impurity |
| 5 | 1.356 | 1.310–1.402 | sept | 6.8 | 0.81 | 1 H | iPr CH |
| 6 | 1.157 | 1.135–1.177 | d | 7.5 | 3.17 | 3 H | CH₃–C4 |
| 7 | 1.086 | 1.071–1.099 | dd | 8.1, 4.0 | 0.87 | 1 H | H‑6a (cyclopropane CH₂) |
| 8 | 1.009 | 0.988–1.023 | d | 6.9 | 3.22 | 3 H | iPr CH₃ |
| 9 | 0.954 | 0.936–0.975 | d | 6.9 | 3.21 | 3 H | iPr CH₃ |
| 10 | 0.762 | 0.734–0.788 | ddd | 8.1, 5.6, 2.5 | 1.00 | 1 H | H‑5 (cyclopropane CH) |
| 11 | 0.124 | 0.100–0.145 | dd | 5.6, 4.0 | 1.00 | 1 H | H‑6b |
| 12 | 0.000 | –0.011–0.011 | s | – | 0.17 | – | TMS |

**Consistency checks / notes**

- The J network closes perfectly: 18.8 Hz geminal pair (2.546/2.070); 7.5 Hz between H‑4 and CH₃ 1.157; 6.8–6.9 Hz between the iPr septet and both iPr doublets; cyclopropane set J(H5–H6a) = 8.1, J(H5–H6b) = 5.6, J(H6a–H6b) = 4.0; and a W‑coupling 2.5 Hz H‑2a↔H‑5 plus 1.3 Hz H‑2a↔H‑4. Total 16 H, C₁₀H₁₆O — i.e. **α‑thujone**, matching the dataset name.
- All remaining small lines (1.19–1.25, 1.03–1.07, 0.86–0.93, 0.64–0.67, 0.21–0.24, 1.98–2.18, 2.44–2.64 ppm, 1–2 % height) are ¹³C satellites (±62 Hz for sp³ CH/CH₃, ±80 Hz for the cyclopropane CH/CH₂); they are deliberately outside the integration windows.
- H‑4 (0.80), iPr‑CH (0.81) and H‑6a (0.87) integrate ~15 % low relative to the CH₂/CH₃ signals. This is the data, not the processing (same result from direct integration and from deconvolution, and independent of baseline λ): with D1 = 1 s + AQ = 3.4 s the isolated CH protons are partially saturated. Use with caution for quantitation; ±3 % is the realistic error on the others.
- Two broad humps at 3.04–3.11 and –0.25 to –0.31 ppm are digital‑filter edge roll‑off and were excluded.

```json
{"peaks": [{"shift": 2.546, "range": [2.513, 2.578], "mult": "ddd", "J": [18.8, 2.6, 1.3], "integral": 0.97}, {"shift": 2.218, "range": [2.185, 2.252], "mult": "dq", "J": [7.5, 1.3], "integral": 0.8}, {"shift": 2.07, "range": [2.039, 2.1], "mult": "d", "J": [18.8], "integral": 0.96}, {"shift": 1.755, "range": [1.742, 1.768], "mult": "s", "J": [], "integral": 0.06}, {"shift": 1.356, "range": [1.31, 1.402], "mult": "sept", "J": [6.8], "integral": 0.81}, {"shift": 1.157, "range": [1.135, 1.177], "mult": "d", "J": [7.5], "integral": 3.17}, {"shift": 1.086, "range": [1.071, 1.099], "mult": "dd", "J": [8.1, 4.0], "integral": 0.87}, {"shift": 1.009, "range": [0.988, 1.023], "mult": "d", "J": [6.9], "integral": 3.22}, {"shift": 0.954, "range": [0.936, 0.975], "mult": "d", "J": [6.9], "integral": 3.21}, {"shift": 0.762, "range": [0.734, 0.788], "mult": "ddd", "J": [8.1, 5.6, 2.5], "integral": 1.0}, {"shift": 0.124, "range": [0.1, 0.145], "mult": "dd", "J": [5.6, 4.0], "integral": 1.0}, {"shift": 0.0, "range": [-0.011, 0.011], "mult": "s", "J": [], "integral": 0.17}]}
```