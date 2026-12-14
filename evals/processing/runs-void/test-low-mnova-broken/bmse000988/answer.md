Processed in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 1.3, ph1 1.7), full-auto Whittaker baseline, referenced on the DMSO-d6 CHD₂ quintet (2.507 → 2.500 ppm). Solvent confirmed as DMSO-d₆ from the quintet fine structure (J = 1.9 Hz), so I left the header solvent alone. There is a sharp singlet at −0.011 ppm (TMS or grease); it implies a referencing error of only −0.011 ppm against the solvent lock, i.e. inside the linewidth, so I did not re-reference.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174833/spectrum.png`
Processed document: `.../processed.mnova`

Peak table. No structure was supplied, so integrals are relative; I normalized to the 3.80 ppm signal = 3H (the only plausible OCH₃-type singlet), and rounded. Mnova skipped its multiplet fitting on every signal (narrow fitted windows), so multiplicities below are read from the peak list/line shapes and the two aliphatic signals are clearly a mutually coupled CH₂–CH₂ pair.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.25 | 10.30–10.20 | s (br, exchangeable, OH/NH) | – | 1.0 |
| 7.56 | 7.60–7.53 | d | 8.2 | 1.2 |
| 6.85 | 6.89–6.82 | d | 2.2 | 1.2 |
| 6.76 | 6.79–6.72 | dd | 8.2, 2.2 | 1.3 |
| 3.80 | 3.84–3.78 | s | – | 3.0 |
| 3.11 | 3.16–3.07 | t | 7.2 | 2.8 |
| 2.66 | 2.70–2.62 | t | 7.2 | 4.0 |

Not compound peaks, excluded: 3.40 (HDO, integral 59 rel.), 2.50 (DMSO-d₆ residual), 1.05 and −0.01 (ethanol/grease and TMS traces), 2.70 (shoulder of the 2.66 triplet).

Caveats I did not resolve: absolute integrals depend on my 3H assumption at 3.80; the 2.66 triplet sits on the edge of the HDO/DMSO envelope so its integral (4.0) is the least reliable number in the table. Give me the SMILES and I will rescale to the true H count.

```json
{"peaks": [
 {"shift": 10.25, "range": [10.30, 10.20], "mult": "s", "J": [], "integral": 1.0},
 {"shift": 7.56, "range": [7.60, 7.53], "mult": "d", "J": [8.2], "integral": 1.2},
 {"shift": 6.85, "range": [6.89, 6.82], "mult": "d", "J": [2.2], "integral": 1.2},
 {"shift": 6.76, "range": [6.79, 6.72], "mult": "dd", "J": [8.2, 2.2], "integral": 1.3},
 {"shift": 3.80, "range": [3.84, 3.78], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 3.11, "range": [3.16, 3.07], "mult": "t", "J": [7.2], "integral": 2.8},
 {"shift": 2.66, "range": [2.70, 2.62], "mult": "t", "J": [7.2], "integral": 4.0}
]}
```