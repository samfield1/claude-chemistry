Processing is done — here's the spectrum (saved as **`spectrum.png`**: top = full spectrum with integrals, middle = ×25 zoom, bottom = the seven integrated multiplets).

**Processing chain**
| step | what I did |
|---|---|
| read | Bruker `fid`, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), SFO1 = 400.1319 MHz, D₂O, 306 K, NS = 1 |
| digital filter | removed DSP group delay (DECIM 32 / DSPFVS 12 → 74 pts) |
| window / FT | EM, LB = 0.3 Hz; zero-fill to 64 k; first point ×0.5; complex FT (0.073 Hz/pt) |
| phase | ACME autophase was biased by the enormous HDO line, leaving dispersive tails that flipped sign across the carrier. Re-phased by regressing the phase at symmetric multiplet centres vs. frequency → **p0 = −28.8°, p1 = −64.8°** (residual ≤10° on isolated lines) |
| baseline | airPLS asymmetric-least-squares (λ = 10⁵ on 8× decimated points), water wings included; signal-free regions now flat to <0.1 % of peak height |
| referencing | internal **DSS** methyl singlet set to 0.000 ppm (+0.119 ppm vs. the carrier-based axis). Cross-check: the DSS S–CH₂ triplet then falls at **2.918 ppm** (lit. 2.91) ✓. On the uncalibrated axis HDO sits at 4.700; after calibration HDO = 4.82 |

Integrals are local-baseline trapezoidal areas, normalised to the 1.064 ppm triplet = 3H; they are stable to ±0.02 H when the windows are widened by 0.015 ppm.

**Peak table** (δ in ppm, J in Hz)

| δ | range | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.262 | 7.305–7.220 | d | 8.6 | 1.02 | ArH |
| 6.910 | 6.952–6.868 | d | 8.6 | 1.03 | ArH (ortho-coupled partner) |
| 6.078 | 6.112–6.045 | s (br, 4.1 Hz) | – | 0.99 | =CH₂ (one proton) |
| 5.697 | 5.730–5.664 | s (br, 3.1 Hz) | – | 0.99 | =CH₂ (other proton) |
| 4.622 | 4.655–4.589 | s | – | 2.02 | O–CH₂–CO₂⁻ |
| 2.366 | 2.418–2.315 | q (lines 3.5 Hz wide) | 7.4 | 1.98 | CH₂ of ethyl |
| 1.064 | 1.113–1.016 | t | 7.4 | 3.00 | CH₃ of ethyl |

Not in the table: **HDO** at 4.82 ppm (huge, truncated in the plot, not integrated) and the **DSS** reference (0.000 s, 0.63 m, 1.76 m, 2.918 t; ≈0.5 mol % of the analyte).

Notes: the sharp lines have FWHM ≈ 2.3 Hz; the two olefinic singlets (4.1 / 3.1 Hz) and the ethyl quartet lines (3.5 Hz) are extra-broadened by unresolved geminal/allylic couplings (≲1.5 Hz) — hence "br s" rather than resolved multiplets. The 11 H pattern (two ortho-coupled ArH, a 1,1-disubstituted =CH₂, an isolated OCH₂, and an ethyl on sp² carbon) is exactly **ethacrynic acid** (2,3-dichloro-4-(2-methylenebutanoyl)phenoxyacetate, as its carboxylate in D₂O) — the match to the literature olefinic/ethyl shifts (5.69/6.08, 2.39, 1.08) is another confirmation that the DSS calibration, not the carrier-based axis, is the correct one.

```json
{"peaks": [{"shift": 7.262, "range": [7.305, 7.220], "mult": "d", "J": [8.6], "integral": 1.02}, {"shift": 6.910, "range": [6.952, 6.868], "mult": "d", "J": [8.6], "integral": 1.03}, {"shift": 6.078, "range": [6.112, 6.045], "mult": "s", "J": [], "integral": 0.99}, {"shift": 5.697, "range": [5.730, 5.664], "mult": "s", "J": [], "integral": 0.99}, {"shift": 4.622, "range": [4.655, 4.589], "mult": "s", "J": [], "integral": 2.02}, {"shift": 2.366, "range": [2.418, 2.315], "mult": "q", "J": [7.4], "integral": 1.98}, {"shift": 1.064, "range": [1.113, 1.016], "mult": "t", "J": [7.4], "integral": 3.00}]}
```