## Peak table

¹H NMR (500 MHz, CDCl₃, TMS ref):

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 6.63 | 6.69–6.57 | m | ~14.9, 11.2 | 4 | H-11,11′ (dd) overlapped with H-15,15′ |
| 6.35 | 6.39–6.32 | d | 14.9 | 2 | H-12,12′ |
| 6.19 | 6.32–6.08 | m | — | 8 | H-7,7′, 8,8′, 10,10′, 14,14′ |
| 2.02 / 1.97 | 2.06–1.94 | t (4H) + s (12H) | 6.3 (t) | 16 | H-4,4′ (allylic CH₂) + 4 × polyene CH₃ (C9,9′,13,13′) |
| 1.72 | 1.73–1.71 | s | — | 6 | C5,5′ ring CH₃ |
| 1.61 | 1.67–1.55 | m (quint) | ~6.3 | 4 | H-3,3′ |
| 1.47 | 1.51–1.43 | m (t) | ~6.3 | 4 | H-2,2′ |
| 1.03 | 1.06–1.00 | s | — | 12 | gem-(CH₃)₂, C1,1′ |

Three corrections I made to Mnova's automatic output:

- The "d, J = 23.6 Hz" at 1.995 is not a doublet. 23.6 Hz at 500 MHz is 0.047 ppm, exactly the gap between the allylic triplet at 2.02 and the methyl singlet at 1.97; GSD paired two singlet-topped lines. Integral 16 H splits 4 + 12 on the structure.
- Mnova skipped the multiplet analysis at 1.718. It is a clean 6 H singlet (two equivalent ring vinyl methyls).
- The 6.63 region is left as "m" deliberately: H-11,11′ is a dd (J ≈ 14.9, 11.2, the 14.9 reciprocating with H-12,12′ at 6.35) but H-15,15′ sits on top of it, so no first-order label is honest.

Not checked: whether any *cis*-isomer is present at low level. The small olefinic signals expected for 13-*cis*-β-carotene (a doublet near 6.8) are not in the picked list, but I did not integrate the baseline for a <2% impurity.

```json
{"peaks": [{"shift": 6.63, "range": [6.57, 6.69], "mult": "m", "J": [14.9, 11.2], "integral": 4.0}, {"shift": 6.35, "range": [6.32, 6.39], "mult": "d", "J": [14.9], "integral": 2.0}, {"shift": 6.19, "range": [6.08, 6.32], "mult": "m", "J": [], "integral": 8.0}, {"shift": 1.99, "range": [1.94, 2.06], "mult": "m", "J": [6.3], "integral": 16.0}, {"shift": 1.72, "range": [1.71, 1.73], "mult": "s", "J": [], "integral": 6.0}, {"shift": 1.61, "range": [1.55, 1.67], "mult": "quint", "J": [6.3], "integral": 4.0}, {"shift": 1.47, "range": [1.43, 1.51], "mult": "t", "J": [6.3], "integral": 4.0}, {"shift": 1.03, "range": [1.00, 1.06], "mult": "s", "J": [], "integral": 12.0}]}
```