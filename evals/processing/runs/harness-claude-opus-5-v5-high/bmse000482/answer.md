## Peak table

¹H NMR (500 MHz, CDCl₃, TMS ref)

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Int. (H) | Assignment (inferred) |
|---|---|---|---|---|---|
| 5.73 | 5.76–5.69 | br s | – | 1 | H-4 (C=CH, broadened by allylic coupling) |
| 2.54 | 2.58–2.49 | t | 9.0 | 1 | H-17 |
| 2.36 | 2.49–2.25 | m | – | 4 | H-2, H-6 |
| 2.19 | 2.25–2.14 | m | – | 1 | ring CH |
| 2.13 | 2.14–2.11 | s | – | 3 | 21-CH₃ (COCH₃) |
| 2.06 | 2.11–2.00 | m | – | 2 | ring CH₂ |
| 1.87 | 1.91–1.81 | m | – | 1 | ring CH |
| 1.60 | 1.77–1.38 | m | – | 7 | ring CH/CH₂ envelope |
| 1.23 | 1.33–1.12 | m | – | 5 | 19-CH₃ (s, 1.19) + 2 ring H |
| 1.03 | 1.12–0.93 | m | – | 2 | H-9, H-14 |
| 0.67 | 0.69–0.60 | s | – | 3 | 18-CH₃ |

Notes on what I changed from Mnova's automatic output:
- Mnova labelled 5.73 "m"; at this resolution it is a broad singlet (only small allylic/long-range couplings), so no J is quotable.
- Mnova's narrow 2.14–2.11 window clipped the acetyl singlet to 2.33 H. Widening it to the true base of the peak gives 3 H and takes the overlapping multiplets at 2.36 and 2.06 to 4 H and 2 H. Integrals are rounded to whole H and sum to 30.
- The 1.33–1.12 multiplet is not a single environment: the 19-CH₃ singlet at 1.19 sits on top of two skeletal protons. Only the sharp singlet component is a real 3 H methyl.
- The 7 H and 5 H envelopes are unresolved steroid ring protons; no J values are extractable from a 1D at this line width. Residual CHCl₃ (7.26) and TMS (0.00) are excluded from the compound list.

The only genuinely resolved coupling in the spectrum is the H-17 triplet, J = 9.0 Hz.

```json
{"peaks": [{"shift": 5.73, "range": [5.76, 5.69], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 2.54, "range": [2.58, 2.49], "mult": "t", "J": [9.0], "integral": 1.0}, {"shift": 2.36, "range": [2.49, 2.25], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.19, "range": [2.25, 2.14], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.13, "range": [2.14, 2.11], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.06, "range": [2.11, 2.00], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.87, "range": [1.91, 1.81], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.60, "range": [1.77, 1.38], "mult": "m", "J": [], "integral": 7.0}, {"shift": 1.23, "range": [1.33, 1.12], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.03, "range": [1.12, 0.93], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.67, "range": [0.69, 0.60], "mult": "s", "J": [], "integral": 3.0}]}
```