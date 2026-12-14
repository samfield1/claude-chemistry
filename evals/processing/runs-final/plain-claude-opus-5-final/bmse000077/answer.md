Processing is done — here's the full story.

## What was in the file
`zg`, 1 scan, 400.13 MHz, CDCl₃, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.0 ppm), DECIM 32 / DSPFVS 12 → group delay 72.125 pts.

## Processing applied
1. **Digital-filter / group-delay removal** (Bruker DSP, 72.125 pts).
2. **Apodisation** exponential, LB = 0.5 Hz; first point halved; **zero-fill** to 64 k → 0.073 Hz/pt.
3. **FT** (Bruker sign convention).
4. **Phasing**: complex Lorentzian fits to 6 isolated lines gave the phase at each frequency; a linear fit of those gave **PH0 = −33.4°, PH1 = −29.9°**. Residual phase error ≤ 3°; fitted FWHM 1.35 Hz (lines are genuinely sharp).
5. **Baseline**: signal regions masked, a Whittaker (λ = 2·10⁶) smooth baseline fitted to the remainder and subtracted. Empty-region medians are now 0 ± 110 (= noise), S/N ≈ 1850.
6. **Referencing**: TMS line set to 0.000 ppm (it appeared at 0.0127 ppm with the default carrier referencing).

Spectrum (full trace with integral brackets + 6 zoomed multiplets): **`spectrum.png`**

## Multiplet analysis
Integrals 1 : 1 : 1 : 1 : 1 : 1 over six aromatic/olefinic multiplets, two mutually coupled doublets with J = 9.5 Hz at 7.72/6.43, and an *ortho*-disubstituted benzene ring → **coumarin (2H-chromen-2-one)**. The two 2H envelopes (7.43–7.60 and 7.19–7.39) were separated by a constrained first-order multiplet fit (4 centres, 6 shared ring J's, one linewidth, plus a CHCl₃ singlet): rms residual 2.7 % of peak height, fitted amplitudes 1.02 : 1.02 : 0.97 : 1.00. Each envelope has a clean baseline dip, so they could then be integrated separately.

| assignment | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|---|
| H4 | 7.720 | 7.655–7.775 | d | 9.5 | 1.00 |
| H7 | 7.540 | 7.513–7.600 | ddd | 8.3, 7.3, 1.6 | 0.97 |
| H5 | 7.495 | 7.426–7.513 | dd | 7.7, 1.6 | 1.02 |
| H8 | 7.340 | 7.319–7.390 | dd | 8.3, 1.1 | 0.96 |
| H6 (+ CHCl₃ 7.271, 0.13 H) | 7.288 | 7.185–7.319 | td | 7.5, 1.1 | 1.18 |
| H3 | 6.432 | 6.365–6.485 | d | 9.5 | 1.00 |
| H₂O (residual) | 1.666 | 1.570–1.780 | br s | – | 0.36 |
| alkane/grease impurity | 1.260 | 1.235–1.305 | s | – | 0.04 |
| TMS (ref) | 0.000 | −0.030–0.040 | s | – | 0.10 |

Notes: the 7.288 row is inflated by the residual-CHCl₃ singlet at 7.271 ppm (0.125 H from the fit) that sits on H6's low-frequency line — H6 itself is 1.05 H. Trace peaks at 6.22 and 3.50 ppm (<0.01 H) were left out. Small couplings J58 ≈ 0.7 Hz and J46 ≈ 0 are below the 1.35 Hz linewidth, so H5/H8 are quoted as dd rather than ddd.

```json
{"peaks": [{"shift": 7.72, "range": [7.655, 7.775], "mult": "d", "J": [9.5], "integral": 1.0}, {"shift": 7.54, "range": [7.513, 7.6], "mult": "ddd", "J": [8.3, 7.3, 1.6], "integral": 0.97}, {"shift": 7.495, "range": [7.426, 7.513], "mult": "dd", "J": [7.7, 1.6], "integral": 1.02}, {"shift": 7.34, "range": [7.319, 7.39], "mult": "dd", "J": [8.3, 1.1], "integral": 0.96}, {"shift": 7.288, "range": [7.185, 7.319], "mult": "td", "J": [7.5, 1.1], "integral": 1.18}, {"shift": 6.432, "range": [6.365, 6.485], "mult": "d", "J": [9.5], "integral": 1.0}, {"shift": 1.666, "range": [1.57, 1.78], "mult": "s (br)", "J": null, "integral": 0.36}, {"shift": 1.26, "range": [1.235, 1.305], "mult": "s", "J": null, "integral": 0.04}, {"shift": 0.0, "range": [-0.03, 0.04], "mult": "s", "J": null, "integral": 0.1}]}
```