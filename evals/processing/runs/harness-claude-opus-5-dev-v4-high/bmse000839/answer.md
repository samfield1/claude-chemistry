**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172509/spectrum.png` (Mnova document alongside it at `.../processed.mnova`).

Processing: Advised Processing (window + FT + zero-fill), automatic phase (ph0 −5.0, ph1 +2.2), full-auto Whittaker baseline, referenced on residual CHCl3 at 7.260 ppm (identified by its ±104.5 Hz ¹³C satellites, so the reference is solid). 500 MHz, CDCl₃.

Reference note: there is a very strong sharp singlet at −0.011 ppm. The satellite-confirmed CDCl₃ line says the axis is correct as is, so I left it; the −0.011 is within the linewidth of TMS at 0.00 and I did not shift the spectrum by it.

The spectrum is entirely aliphatic (0.9–2.8 ppm), 16 H, with two allylic methyls on a fully substituted alkene (1.98, 1.77) and one methyl doublet (0.99, J = 6.2). That is pulegone (C₁₀H₁₆O, exact mass 152.1201, InChIKey NZGWDASTMWDZIW-MRVPVSSYSA-N for the (R)-enantiomer); I used that formula only to scale the integrals, and ¹H data alone say nothing about which enantiomer.

**Peak table** (integrals rounded to whole H; my labels, touched up from Mnova's automatic multiplets)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 2.70 | 2.75–2.66 | dt | 15.4, 4.4, 4.4 | 1H | C(O)CH₂, H_eq |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1H | C(O)CH₂, H_ax |
| 2.24 | 2.30–2.18 | ddd | 13.6, 3.6, 1.8 | 1H | allylic ring CH₂ |
| 1.90–2.05 | 2.05–1.90 | m (overlapped) | – | 5H | =C(CH₃) 3H br s at 1.98 + 2 ring H |
| 1.86 | 1.90–1.81 | m | – | 1H | ring CH₂ |
| 1.77 | 1.79–1.75 | br s (d, 1.4) | 1.4 (allylic) | 3H | =C(CH₃) |
| 1.32 | 1.39–1.26 | qd-like dddd | 13.0, 12.0, 10.5, 4.7 | 1H | ring CH₂, H_ax |
| 0.99 | 1.03–0.95 | d | 6.2 | 3H | CH–CH₃ |

Changes I made to the automatic output: Mnova's 1.973 "m" (4.7H) is a coincidental overlap of the 3H vinylic methyl with two ring protons, so I report it as a 5H region rather than one multiplet; the 19.0 Hz listed in the 2.24 multiplet comes from overlap at the edge of that region and is not a real coupling (geminal 13.6 is); the 0.18H signal at 1.67 is residual H₂O/impurity and is out of the compound list, as is the 0.00 ppm singlet.

```json
{"peaks": [{"shift": 2.70, "range": [2.66, 2.75], "mult": "dt", "J": [15.4, 4.4], "integral": 1.0}, {"shift": 2.48, "range": [2.44, 2.53], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0}, {"shift": 2.24, "range": [2.18, 2.30], "mult": "ddd", "J": [13.6, 3.6, 1.8], "integral": 1.0}, {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.77, "range": [1.75, 1.79], "mult": "br s", "J": [1.4], "integral": 3.0}, {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}]}
```