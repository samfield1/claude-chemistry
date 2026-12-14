## Processing

| step | what I did |
|---|---|
| read | `./bmse000928/1H` — TD 32768 (16384 complex), SW 8012.8 Hz = 16.03 ppm, SFO1 499.8424 MHz, `zgcppr` (presat), NS 8, GRPDLY 67.98 |
| digital filter | removed the Bruker DSP group delay in the frequency domain (`truncate=False`) — this is what fixes the huge linear‑phase roll |
| window / ZF / FT | EM 0.5 Hz, zero-fill 16384 → 65536, complex FT, reverse |
| phase | PH0 = +79.8°, PH1 = +125.2°. Found by minimising negative lobes in the four signal windows, then cross-checked against the local lineshape‑symmetry optimum of each isolated peak (0.00 ppm → 180°, 1.61 → 170°, 7.28 → 124°; these lie exactly on the fitted ramp) |
| baseline | cubic spline through medians of signal‑free bins (peak windows masked). This removes a large broad hump under 2–6 ppm. Residual baseline ≈ 0, noise σ = 3.9 × 10³ |
| calibration | the sharp singlet at 0.0108 ppm (¹JCH = 118 Hz satellites → trimethylsilyl, i.e. DSS/TSP) set to 0.000 ppm |

Figure written to **`spectrum.png`** (full spectrum + ×120 trace + 8 zoom panels). Text preview:

```
  sqrt-intensity preview (max = 4.47e+08)
                                                             |                                                 
                                                             |                      3.644/3.609                
                                                             |                                                 
                                                             |                                          ||   DSS
                 |  CHCl3                                    |                       |                  ||     
                 |                                           ||                      |  1.612           ||     
                 |                                         |||||||                   ||  ||   ||        ||     
   ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
         8           7           6           5           4           3           2           1           0     
```

## Peaks

Integrals normalised to the 7.275 ppm singlet = 1.00 (that line is a 1H impurity, see notes). No coupling is resolved anywhere in this spectrum — every signal fits a single Lorentzian; multi‑Lorentzian fits of the 3.6 pair drive J → 0.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | FWHM | assignment / note |
|---|---|---|---|---|---|---|
| 7.275 | 7.330–7.235 | s | – | 1.00 | 1.5 Hz | CHCl₃ impurity (¹³C satellites 7.492/7.074, ¹J<sub>CH</sub> = 209 Hz, 0.6 % each) |
| 3.644 | 3.673–3.626 | s | – | 44.6 | 5.1 Hz | dominant component; ¹³C satellites at 3.782/3.501 (¹J<sub>CH</sub> ≈ 138 Hz) |
| 3.609 | 3.626–3.580 | s | – | 47.1 | 5.1 Hz | dominant component; Δν to the 3.644 line = 17.4 Hz, areas 1 : 0.96 |
| 1.612 | 1.675–1.555 | s (br) | – | 2.72 | 5.0 Hz | same broadened family as the 3.6 lines |
| 1.252 | 1.300–1.215 | s (br) | – | 0.16 | 4.3 Hz | aliphatic (CH₂)ₙ impurity |
| 0.843 | 0.900–0.790 | m | – | 0.16 | ~14 Hz | CH₃ of the same aliphatic impurity (unresolved, several maxima ~5–6 Hz apart) |
| 0.000 | 0.075–(−0.060) | s | – | 1.52 | 1.5 Hz | DSS/TSP reference, 9H (satellites ±59 Hz) |

Notes worth knowing:

- **The integrals are not from one molecule.** The 3.64/3.61 pair is ~45× the next‑largest signal, so this is a very concentrated main component plus a reference (DSS) and trace impurities (CHCl₃, grease/lipid at 1.25/0.84).
- **3.644 + 3.609 are a 1:1 pair 17.4 Hz apart.** I report them as two singlets because no coupling partner with that J exists anywhere in the spectrum. Formally the data are *identical* to one proton appearing as a doublet with J = 17.4 Hz (the ¹³C‑satellite pattern cannot distinguish the two cases) — if you know the compound has a CH next to ³¹P or a geminal partner hidden under the presaturated water, read it as "d, J = 17.4 Hz, δ 3.626".
- Linewidths split into two classes: 1.5 Hz (CHCl₃, DSS) vs 4–5 Hz (3.64, 3.61, 1.61, 1.25). Since the shims give 1.5 Hz lines, the 5 Hz lines are genuinely broadened (exchange/viscosity), not unresolved multiplets.
- 4.50–4.95 ppm is destroyed by the presaturation pulse; any signal there is unrecoverable. Trace peaks at ~2.27, 2.36, 3.10, 5.18 ppm sit at S/N 10–18 and were not integrated.

```json
{"peaks": [{"shift": 7.275, "range": [7.235, 7.330], "mult": "s", "J": null, "integral": 1.00},
           {"shift": 3.644, "range": [3.626, 3.673], "mult": "s", "J": null, "integral": 44.6},
           {"shift": 3.609, "range": [3.580, 3.626], "mult": "s", "J": null, "integral": 47.1},
           {"shift": 1.612, "range": [1.555, 1.675], "mult": "s", "J": null, "integral": 2.72},
           {"shift": 1.252, "range": [1.215, 1.300], "mult": "s", "J": null, "integral": 0.16},
           {"shift": 0.843, "range": [0.790, 0.900], "mult": "m", "J": null, "integral": 0.16},
           {"shift": 0.000, "range": [-0.060, 0.075], "mult": "s", "J": null, "integral": 1.52}]}
```