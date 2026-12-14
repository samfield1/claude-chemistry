## Processing

**Acquisition parameters read from `acqus`**

| | |
|---|---|
| nucleus / field | ¹H, SFO1 = 600.1329 MHz (BF1 600.13) |
| TD / complex pts | 32768 / 16384, AQ = 1.704 s |
| SW | 9615.4 Hz = 16.02 ppm, carrier O1 = 2850.48 Hz (= 4.750 ppm) |
| pulse prog / solvent | `zgcppr` (presaturation), D₂O, 298 K, NS = 16 |
| GRPDLY | 67.98 (digital filter group delay) |

**Pipeline**

1. **Group delay** – the first 68 complex points are the Bruker digital‑filter ramp; left‑shifted by 68 so that the filter echo maximum is t = 0 (that point is a large glitch → it becomes a constant complex offset in the spectrum, removed later by the baseline step).
2. **Apodization / FT** – exponential, LB = 0.5 Hz; zero‑fill 16k → 64k; FFT + axis reversal.
3. **Phasing** – PH0 = **−35.8°**, PH1 = **−113.7°** (optimised by minimising the dispersive/antisymmetric content of the four strongest lines; verified: negative lobes < 0.5 % of peak height).
4. **Baseline** – signals masked (>6σ, dilated ±0.04 ppm), cubic spline through window medians of the signal‑free points, subtracted. Residual baseline flat to |mean| < 0.1σ in every blank window; noise σ = 1.7 × 10³ (S/N of the main lines ≈ 2000).
5. Peak pick (parabolic interpolation), FWHM 1.6–1.8 Hz (HDO 2.4 Hz), integration by trapezoid over the regions below. Figure also written to **`spectrum.png`**.

```
1H, 600 MHz, D2O  (log intensity scale, delta/ppm):
|           # #                                #                                                     #
|           # #                                #                                                     #
|           # #                                #                                                     #
|           # #                                #                                                     #
|           # #                                #                                                     #
|           # #                                #                                                     #
|           # #                                #                                #                    #
|           # #                                #                                #                    #
|         # # # #                              #                                #                    #
|         # ### #                              #                                #                   ##
|         # #####                              #                                #                   ###
|         ########  #                         ##                               ##                   ###
|#####  ############### #### ######## # ####  ## ##### ### ### # ## ### ###### ################### #########
|############################################################################################################
+------------------------------------------------------------------------------------------------------------
 9         8          7          6          5          4          3          2          1          0
```

```
ZOOM 7.55–8.15 (linear)            ZOOM 1.69–1.80 (linear)
|                      #           |                 #  #
|           #          #           |                 ## ## ##
|           #          ##          |         #       ## ## ##
|           #          ##          |         ##      ########
|           #          ##          |         ##      ########
|           #          ##          |         ##      #########  ## ##  #
|           #          ##          |        ###     ##########  ########
|          ##          ##          |        ####    ####################
|         ###         ###          |       #############################
+-------7.92--------7.79-----      +----1.75---1.74--1.73--1.72---------
```

The four intense lines are clean Lorentzians (not artefacts) and each carries ¹³C satellites, which is a nice internal consistency check on the axis direction:

* 7.792 and 7.924 → satellites at ±99 Hz ⇒ **¹J(CH) ≈ 199 Hz** (sp² heteroaromatic CH)
* −0.210 → satellites at ±59 Hz (0.53 % each) ⇒ **¹J(CH) ≈ 117 Hz** (Si–CH₃ type reference signal)
* 4.706 is the presaturated residual HDO (broader, 2.4 Hz)
* every strong line also shows a weak (<2 %) comb of ~2 Hz‑spaced sidebands (cryoprobe vibration), not listed as peaks

## Peak table

Integrals normalised to the 7.792 singlet = 1.00 H.

| δ (ppm) | integration range (ppm) | mult. | J (Hz) | integral | assignment / note |
|---|---|---|---|---|---|
| 7.924 | 7.975 – 7.885 | s | – | 0.94 (1 H) | aromatic CH, ¹J_CH = 198 Hz |
| 7.792 | 7.840 – 7.750 | s | – | 1.00 (1 H) | aromatic CH, ¹J_CH = 199 Hz |
| 4.706 | 4.800 – 4.620 | s (br) | – | 1.20 | residual HDO, presaturated (not quantitative) |
| 1.738 | 1.765 – 1.705 | m | ≈8.1, ≈2.1 (apparent line spacings) | 0.12 | minor component/impurity (~10 mol %) |
| −0.210 | −0.160 – −0.260 | s | – | 0.77 (≈9 H of a dilute std.) | (CH₃)₃Si– reference line, ¹J_CH = 117 Hz |

Nothing else rises above 5σ anywhere between −3 and +12.8 ppm (checked after baseline correction, including broad features by heavy smoothing) — so the analyte is a two‑CH heteroaromatic (two 1:1 singlets, ¹J_CH ≈ 200 Hz) with all other protons exchanged in D₂O.

**Referencing caveat:** only `fid` + `acqus` were given (no `procs`/SR), so the ppm axis is set from the carrier (O1 = 4.750 ppm); this puts residual HDO at 4.706 ppm, which is right for D₂O at 298 K. If instead you reference the (CH₃)₃Si line to exactly 0.00 ppm, add **+0.210 ppm** to every shift (→ 8.134, 8.002, 4.916, 1.948).

```json
{"peaks": [{"shift": 7.924, "range": [7.885, 7.975], "mult": "s", "J": [], "integral": 0.94}, {"shift": 7.792, "range": [7.750, 7.840], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.706, "range": [4.620, 4.800], "mult": "br s", "J": [], "integral": 1.2}, {"shift": 1.738, "range": [1.705, 1.765], "mult": "m", "J": [8.1, 2.1], "integral": 0.12}, {"shift": -0.21, "range": [-0.26, -0.16], "mult": "s", "J": [], "integral": 0.77}]}
```