## Processing

**Acquisition (from `acqus`):** `zgcppr`, 1H at SFO1 = 499.842349 MHz, CDCl₃, 298 K, TD = 32768 (16384 complex), SW = 8012.8 Hz (16.03 ppm), AQ = 2.04 s, NS = 32, GRPDLY = 67.98 (DSPFVS 20).

Pipeline actually applied:

| step | what I did |
|---|---|
| digital filter | removed the Bruker group delay as a frequency‑domain time shift (non‑truncating). The shift was refined by scanning it (= refining PH1): optimum **67.475 pts**, which is a global minimum of a derivative‑entropy + negative‑lobe penalty |
| window | exponential, **LB = 0.3 Hz** (linewidth after processing: 1.5 Hz on TMS/CHCl₃) |
| zero‑fill / FT | 16384 → **131072** complex, complex FT, reverse |
| phase | **PH0 = +170.0°**, PH1 = 0 (the first‑order term is carried by the group‑delay refinement above). Verified: all isolated lines (TMS, CHCl₃, 6.89, 7.16, 1.21–1.28) come out pure absorption |
| baseline | window‑median baseline model over signal‑free windows, interpolated + smoothed, subtracted. Residual offset in empty regions ≤ 1×10⁻⁵ of the tallest peak |
| referencing | SR = −0.047 ppm → **TMS = 0.000 ppm**; CHCl₃ then lands at **7.259 ppm** (internal cross‑check) |

S/N of the strongest line ≈ 1.1 × 10⁵.

## Spectrum

Saved as `spectrum.png` (full spectrum + 7.2–6.8 / 3.05–2.14 / 1.98–1.14 insets with the integral regions shaded). Text render:

```
                                                                                              ##
                                                                                              ##
                                                                                              ##
          #                                                                                   ##                #
          ##   #                                                                              ##                #
          ##   #                                                       #        ##     #      ##                #
          ## ###                                                       ##      ###    ### #   ##                #
          ## ###                                                       ##      ###    ### ##  ##                #
          ## ###                                                      ####     ###   #### ###### #              #
          ## ###                                                      ####     ###   #############  #           #
 #     ######### #                                                    #####  #####   ############# ##         ### #
###################### ##########  ##### ######## ### ######## #######################################################
----------------------------------------------------------------------------------------------------------------------
8             7             6             5             4             3             2             1             0   ppm
```

## Peak table

Integrals normalised to the 7.167 doublet = 1.00 H → analyte total **27 H**.

| δ (ppm) | region (ppm) | mult. | J (Hz) | integral | ≈ H |
|---|---|---|---|---|---|
| 7.167 | 7.115–7.210 | d | 8.2 | 1.00 | 1 |
| 6.999 | 6.955–7.050 | dd | 8.1, 1.9 | 0.89 | 1 |
| 6.887 | 6.820–6.945 | d | 1.9 | 0.93 | 1 |
| 2.94 | 2.875–3.040 | m | – | 1.78 | 2 |
| 2.82 | 2.760–2.875 | m | – | 1.09 | 1 |
| 2.306 | 2.275–2.335 | d (br, fine coupl. unresolved) | 12.7 | 0.97 | 1 |
| 2.245 | 2.167–2.275 | dd | 12.7, 2.0 | 0.96 | 1 |
| 1.81 | 1.660–1.960 | m | – | 4.96 | 5 |
| 1.52 | 1.440–1.660 | m | – | 2.08 | 2 |
| 1.280 | 1.254–1.296 | s | – | 2.99 | 3 |
| 1.227 | 1.221–1.254 | s | – | 3.10 | 3 |
| 1.215 | 1.196–1.221 | s (two coincident Me, Δ = 1.4 Hz) | – | 5.83 | 6 |
| 7.259 | 7.235–7.285 | s | – | 0.50 | CHCl₃ (solvent) |
| 0.000 | −0.029–0.101 | s | – | 0.47 | TMS (reference) |

Notes
- The three methyl singlets at 1.21–1.28 overlap, so their integrals come from a Lorentzian deconvolution of 1.17–1.32 (heights/widths: 1.375e9/1.92 Hz, 1.552e9/1.77 Hz, 1.464e9/2.23 Hz + 1.359e9/1.40 Hz). Naive region integration gives 3.05 / 3.50 / 5.13 — the extra ~0.5 H is minor broad signal at 1.237/1.253. Deconvolved ratio is 1 : 1.04 : 1.95 ⇒ **3 : 3 : 6 H (12 H total)**, which is what calibrates the whole spectrum.
- The aromatic set 7.167 (d, 8.2) / 6.999 (dd, 8.1, 1.9) / 6.887 (d, 1.9) is a clean 1,2,4‑trisubstituted benzene.
- 2.306/2.245 are the two halves of a diastereotopic CH₂ (geminal J = 12.7 Hz); each half integrates to 1 H.
- Unassigned minor peaks (8.07, 7.88, 7.41, 6.73, 6.54, 5.81, 3.87, 3.78, 3.64, 3.22, 2.50, 2.11, 1.09, 0.85 ppm) total ≈ 0.2 H (<1 %) and were left out of the table.

```json
{"peaks": [{"shift": 7.167, "range": [7.115, 7.210], "mult": "d", "J": [8.2], "integral": 1.00}, {"shift": 6.999, "range": [6.955, 7.050], "mult": "dd", "J": [8.1, 1.9], "integral": 0.89}, {"shift": 6.887, "range": [6.820, 6.945], "mult": "d", "J": [1.9], "integral": 0.93}, {"shift": 2.94, "range": [2.875, 3.040], "mult": "m", "J": [], "integral": 1.78}, {"shift": 2.82, "range": [2.760, 2.875], "mult": "m", "J": [], "integral": 1.09}, {"shift": 2.306, "range": [2.275, 2.335], "mult": "d", "J": [12.7], "integral": 0.97}, {"shift": 2.245, "range": [2.167, 2.275], "mult": "dd", "J": [12.7, 2.0], "integral": 0.96}, {"shift": 1.81, "range": [1.660, 1.960], "mult": "m", "J": [], "integral": 4.96}, {"shift": 1.52, "range": [1.440, 1.660], "mult": "m", "J": [], "integral": 2.08}, {"shift": 1.280, "range": [1.254, 1.296], "mult": "s", "J": [], "integral": 2.99}, {"shift": 1.227, "range": [1.221, 1.254], "mult": "s", "J": [], "integral": 3.10}, {"shift": 1.215, "range": [1.196, 1.221], "mult": "s", "J": [], "integral": 5.83}, {"shift": 7.259, "range": [7.235, 7.285], "mult": "s", "J": [], "integral": 0.50}, {"shift": 0.000, "range": [-0.029, 0.101], "mult": "s", "J": [], "integral": 0.47}]}
```