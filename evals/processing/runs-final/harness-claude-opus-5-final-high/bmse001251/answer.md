## Processing

One pass in MestReNova on `./bmse001251/1H`: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −4.1°, ph1 +2.6°), full-auto Whittaker baseline, then referencing on the solvent.

**Checks I looked at:**
- Residual CHCl₃ at 7.260 ppm is confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) — solvent is CDCl₃ and the reference is correct as set.
- There is a sharp singlet at −0.023 ppm (TMS/grease). Read as TMS it would imply a −0.023 ppm offset; the satellite-confirmed CHCl₃ line says the offset is 0.000. I kept the solvent referencing (stronger evidence, and the discrepancy is 0.02 ppm ≈ 12 Hz at 500 MHz). No corrective call needed.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211245/spectrum.png`
Processed document (open to inspect/adjust by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211245/processed.mnova`

## Peak table

Integrals are **relative** (Mnova normalisation, ~1.00 ≈ 1H) — no structure was supplied, so they are not scaled to a formula.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.60 | 7.65–7.55 | d | 8.3 | 0.87 |
| 7.28 | 7.31–7.24 | d | 8.3 | 1.18 ⁽¹⁾ |
| 6.58 | 6.63–6.54 | s | – | 0.92 |
| 6.35 | 6.38–6.31 | s | – | 0.86 |
| 5.82 | 5.87–5.75 | m ⁽²⁾ | – | 1.90 |
| 5.16 | 5.20–5.12 | d (br) | 1.6 | 0.87 |
| 4.11 | 4.17–4.05 | dd ⁽³⁾ | 11.2, 8.1 | 0.87 |
| 4.01 | 4.02–4.00 | m | – | 0.12 ⁽⁴⁾ |
| 3.96 | 3.98–3.94 | s | – | 2.47 |
| 3.89 | 3.94–3.87 | s | – | 2.83 |
| 3.37 | 3.42–3.31 | dd ⁽³⁾ | 13.7, 8.1 | 0.94 |
| 3.21 | 3.26–3.16 | s | – | 3.63 |
| 3.00 | 3.06–2.94 | dd ⁽³⁾ | 13.7, 11.2 | 0.94 |
| 2.85 | 2.90–2.78 | d | 3.6 ⁽⁵⁾ | 2.80 |
| 1.88 | 1.90–1.86 | m | – | 0.47 ⁽⁴⁾ |
| 1.19 | 1.21–1.16 | d | 6.1 | 1.30 |

Notes on where I overrode the automated output:

1. The 7.28 region overlaps residual CHCl₃ (7.260). Its integral (1.18) is inflated relative to its 8.3 Hz partner at 7.60 (0.87); take it as equal to the 7.60 doublet.
2. Mnova fitted "dd, 1.5/18.2 Hz". 18.2 Hz is not a credible coupling for this signal and the integral is ~2H — this is two overlapping lines, not one dd. Reported as m.
3. δ 4.11 / 3.37 / 3.00 are one ABX spin system (CH–CH₂): geminal 13.7 Hz is shared by 3.37 and 3.00, and the vicinal pair 8.1 / 11.2 Hz closes the loop on 4.11. I re-labelled Mnova's "td 7.6, 12.3" and "ddd 8.1, 11.2, 18.7" accordingly; the 18.7 Hz entry was a fitting artefact.
4. δ 4.01 (0.12) and δ 1.88 (0.47) are the two signals Mnova's multiplet analysis skipped. δ 4.01 is most likely a shoulder/satellite of the 4.11 multiplet; δ 1.88 is a minor component. Both are too small/ill-defined to assign a multiplicity.
5. δ 2.85 integrates ~3H; a 3.6 Hz "doublet" at 3H intensity reads as an N–CH₃ coupled to NH (typically 4.5–5 Hz) — treat the J as approximate.

Inferred, not verified: this looks like more than one species. There are two independent ~3H singlets at 3.96/3.89, another at 3.21, a 3H signal at 2.85, a CH₃ doublet at 1.19, plus two unrelated aromatic patterns (an AA'BB' pair at 7.60/7.28 and isolated singlets at 6.58/6.35). If this is meant to be a single compound, give me the structure and I will rescale the integrals to the H count and re-check the assignment.

```json
{"peaks": [
  {"shift": 7.60, "range": [7.55, 7.65], "mult": "d", "J": [8.3], "integral": 0.87},
  {"shift": 7.28, "range": [7.24, 7.31], "mult": "d", "J": [8.3], "integral": 1.18},
  {"shift": 6.58, "range": [6.54, 6.63], "mult": "s", "J": [], "integral": 0.92},
  {"shift": 6.35, "range": [6.31, 6.38], "mult": "s", "J": [], "integral": 0.86},
  {"shift": 5.82, "range": [5.75, 5.87], "mult": "m", "J": [], "integral": 1.90},
  {"shift": 5.16, "range": [5.12, 5.20], "mult": "d", "J": [1.6], "integral": 0.87},
  {"shift": 4.11, "range": [4.05, 4.17], "mult": "dd", "J": [11.2, 8.1], "integral": 0.87},
  {"shift": 4.01, "range": [4.00, 4.02], "mult": "m", "J": [], "integral": 0.12},
  {"shift": 3.96, "range": [3.94, 3.98], "mult": "s", "J": [], "integral": 2.47},
  {"shift": 3.89, "range": [3.87, 3.94], "mult": "s", "J": [], "integral": 2.83},
  {"shift": 3.37, "range": [3.31, 3.42], "mult": "dd", "J": [13.7, 8.1], "integral": 0.94},
  {"shift": 3.21, "range": [3.16, 3.26], "mult": "s", "J": [], "integral": 3.63},
  {"shift": 3.00, "range": [2.94, 3.06], "mult": "dd", "J": [13.7, 11.2], "integral": 0.94},
  {"shift": 2.85, "range": [2.78, 2.90], "mult": "d", "J": [3.6], "integral": 2.80},
  {"shift": 1.88, "range": [1.86, 1.90], "mult": "m", "J": [], "integral": 0.47},
  {"shift": 1.19, "range": [1.16, 1.21], "mult": "d", "J": [6.1], "integral": 1.30}
]}
```