## Processing

One pass in MestReNova was enough: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −0.6°, ph1 0.0°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

- 1H, 400 MHz, D2O (confirmed by the strong HDO line at 4.79).
- There is a sharp singlet at 0.00 ppm (S/N 36). In D2O that is DSS/TSP, and since HDO drifts with temperature the axis is referenced to that singlet rather than to HDO. This moved the axis by +0.09 ppm (HDO landed at 4.79).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190137/spectrum.png`
Processed document (open to inspect/retouch): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190137/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative**, normalized to the 6.02 dd = 1.00. Absolute H counts need the formula.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 7.41 | 7.43–7.34 | m | – | 0.16 | minor; probably an aromatic impurity |
| 7.27 | 7.31–7.25 | m | – | 0.14 | minor, same impurity |
| 6.02 | 6.06–5.99 | dd | 10.3, 1.7 | 1.00 | olefinic, partner of 5.92 |
| 5.92 | 5.97–5.88 | dd | 10.3, 3.2 | 1.02 | olefinic (the 5.965 line Mnova split off is an inner line of this dd, folded in here) |
| 4.51 | 4.54–4.49 | m | – | 0.47 | sits on the HDO foot — integral is the least trustworthy in the table |
| 3.54 | 3.57–3.53 | m | – | 0.16 | minor |
| 3.12 | 3.15–3.08 | d | 9.4 | 0.74 | |
| 1.90 | 1.92–1.90 | s | – | 0.25 | narrow singlet; acetate is the usual culprit at this shift in D2O |
| 1.54 | 1.56–1.50 | m | – | 0.15 | minor |
| 0.88 | 0.91–0.86 | m | – | 0.24 | minor, aliphatic impurity region |

Excluded as solvent/reference: HDO 4.79 (Mnova classified it as solvent) and the DSS/TSP singlet at 0.00.

What I changed from the automated output: relabelled 1.90 from "m" to "s" (its 0.02 ppm width is a singlet, not a multiplet), merged the 5.965 fragment into the 5.92 dd, and quoted the mutual coupling of the two olefinic protons as a single reciprocal value of 10.3 Hz (Mnova fitted 10.2 and 10.4 independently).

What I did not do: assign the spectrum. The 6.02/5.92 pair (J = 10.3 Hz, cis-olefinic in a ring, each with one extra small allylic/vicinal coupling) plus the 4.51 CH and the 3.12 d (J = 9.4) are consistent with a cyclic diene carrying a CHOH, but I will not name a compound without the formula or a candidate structure from you. Give me a SMILES and I will rescale the integrals to the H count and check the multiplet pattern against it.

```json
{"peaks": [{"shift": 7.41, "range": [7.43, 7.34], "mult": "m", "J": [], "integral": 0.16}, {"shift": 7.27, "range": [7.31, 7.25], "mult": "m", "J": [], "integral": 0.14}, {"shift": 6.02, "range": [6.06, 5.99], "mult": "dd", "J": [10.3, 1.7], "integral": 1.0}, {"shift": 5.92, "range": [5.97, 5.88], "mult": "dd", "J": [10.3, 3.2], "integral": 1.02}, {"shift": 4.51, "range": [4.54, 4.49], "mult": "m", "J": [], "integral": 0.47}, {"shift": 3.54, "range": [3.57, 3.53], "mult": "m", "J": [], "integral": 0.16}, {"shift": 3.12, "range": [3.15, 3.08], "mult": "d", "J": [9.4], "integral": 0.74}, {"shift": 1.9, "range": [1.92, 1.9], "mult": "s", "J": [], "integral": 0.25}, {"shift": 1.54, "range": [1.56, 1.5], "mult": "m", "J": [], "integral": 0.15}, {"shift": 0.88, "range": [0.91, 0.86], "mult": "m", "J": [], "integral": 0.24}]}
```