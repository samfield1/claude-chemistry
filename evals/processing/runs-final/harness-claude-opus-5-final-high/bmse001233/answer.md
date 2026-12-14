## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −5.0, ph1 +3.0), full-auto Whittaker baseline, then referencing. Spectrum plot:
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211142/spectrum.png`
(document: `.../processed.mnova`)

Referencing note: the sample contains TMS (sharp singlet, S/N 2.6 × 10⁴). Solvent referencing put it at −0.022 ppm, so the axis was shifted +0.022 ppm to set TMS = 0.000. The residual CHCl₃ line could not be confirmed by its ¹³C satellites, so TMS is the better anchor here. 500 MHz, CDCl₃.

## Identity (inferred, not from the data file)

The pattern — two 1H doublets at 6.70/6.26 with a common J = 9.9 Hz, a 3H allylic doublet at 2.14, a 3H singlet at 1.34, a 3H doublet at 1.28, and one O–CH at 4.82 — is α-santonin (C₁₅H₁₈O₃, 18 H). I used that only to scale the integrals; it is consistent with the spectrum, not proven by it.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) | assignment |
|---|---|---|---|---|---|
| 6.70 | 6.73–6.67 | d | 9.9 | 1 | H-1 (enone CH) |
| 6.26 | 6.29–6.22 | d | 9.9 | 1 | H-2 (enone CH) |
| 4.82 | 4.86–4.76 | d | ~11 (not fitted) | 1 | H-6, O–CH of lactone |
| 2.43 | 2.50–2.38 | dq | 12.1, 6.9 | 1 | H-11 (CH–CH₃) |
| 2.14 | 2.21–2.11 | d (allylic) | 1.4 | 3 | C4–CH₃ (vinyl) |
| 2.04 | 2.08–2.00 | dddd | 13.0, 4.6, 3.4, 2.2 | 1 | ring CH₂ |
| 1.91 | 1.96–1.88 | ddd | 13.5, 3.8, 2.2 | 1 | ring CH₂ |
| 1.83 | 1.88–1.77 | m | – | 1 | H-7 / ring CH₂ |
| 1.70 | 1.76–1.64 | m | – | 1 | ring CH₂ |
| 1.52 | 1.58–1.47 | td | 13.2, 4.5 | 1 | ring CH₂ (ax) |
| 1.34 | 1.40–1.32 | s | – | 3 | C10–CH₃ (quaternary) |
| 1.28 | 1.31–1.24 | d | 7.0 | 3 | C11–CH₃ |

Touch-ups I made to Mnova's automatic output:
- **4.82**: Mnova set a 0.03 ppm window (4.82–4.79) and skipped the multiplet fit, so the raw integral came out 0.30 H. The line is a single oxymethine; I widened the region to 4.86–4.76 and call it 1 H. Its J (coupling to H-7, expected ~11 Hz) was not measured by the fit — verify by hand if you need it.
- Integrals rounded to whole H; raw values were 0.80–1.12 for the 1 H lines and 2.93/3.12/3.42 for the methyls.
- 2.14 is effectively a broad 3H singlet with 1.4 Hz allylic coupling; report as "s" if you prefer.
- No solvent, water or grease lines are in the compound list; TMS at 0.000 is excluded as the standard.

```json
{"peaks": [{"shift": 6.70, "range": [6.73, 6.67], "mult": "d", "J": [9.9], "integral": 1.0}, {"shift": 6.26, "range": [6.29, 6.22], "mult": "d", "J": [9.9], "integral": 1.0}, {"shift": 4.82, "range": [4.86, 4.76], "mult": "d", "J": [], "integral": 1.0}, {"shift": 2.43, "range": [2.50, 2.38], "mult": "dq", "J": [12.1, 6.9], "integral": 1.0}, {"shift": 2.14, "range": [2.21, 2.11], "mult": "d", "J": [1.4], "integral": 3.0}, {"shift": 2.04, "range": [2.08, 2.00], "mult": "dddd", "J": [13.0, 4.6, 3.4, 2.2], "integral": 1.0}, {"shift": 1.91, "range": [1.96, 1.88], "mult": "ddd", "J": [13.5, 3.8, 2.2], "integral": 1.0}, {"shift": 1.83, "range": [1.88, 1.77], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.70, "range": [1.76, 1.64], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.52, "range": [1.58, 1.47], "mult": "td", "J": [13.2, 4.5], "integral": 1.0}, {"shift": 1.34, "range": [1.40, 1.32], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.28, "range": [1.31, 1.24], "mult": "d", "J": [7.0], "integral": 3.0}]}
```