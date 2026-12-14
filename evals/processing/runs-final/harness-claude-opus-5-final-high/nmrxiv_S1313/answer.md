## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −0.2°, ph1 +0.2°), full-auto Whittaker baseline, referenced on the DMSO-d6 residual (2.501 → 2.500 ppm). 600 MHz, DMSO-d6. No referencing conflict was flagged (no TMS line, solvent residual where the header says it should be), so I kept the automatic solvent reference.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212850/spectrum.png`
Processed document: `.../processed.mnova`

## Peak table

Mnova's raw integrals are relative; the compound lines cluster tightly at 2.45 ± 0.12 units, so I normalised to that as 1 H. Everything then comes out integral, and the molecule accounts for 12 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.37 | 10.39–10.34 | s | – | 1.0 |
| 9.16 | 9.19–9.13 | s | – | 1.0 |
| 7.81 | 7.83–7.78 | d | 8.8 | 1.0 |
| 7.10 | 7.13–7.09 | d (br, ~1.7) | 1.7 | 1.0 |
| 6.56 | 6.59–6.54 | dd | 8.7, 2.4 | 1.0 |
| 6.36 | 6.38–6.34 | d | 2.4 | 1.0 |
| 6.32 | 6.34–6.30 | d | 1.7 | 1.0 |
| 5.66 | 5.69–5.62 | s | – | 1.0 |
| 4.46 | 4.49–4.43 | d | 11.7 | 1.0 |
| 4.01 | 4.04–3.97 | d | 11.7 | 1.0 |
| 2.85 | 2.90–2.80 | m | – | 2.0 |

What I changed from the automated output, and why:

- **Removed as solvent/water:** 3.32 (HDO, 22 units), 2.50 (DMSO-d6, 21.6 units), 2.61 and 2.38 (DMSO-d6 ¹³C satellites), 2.12/2.08 (acetone).
- **Removed as contaminant:** the 1.56, 1.26–1.09 and 0.94–0.75 cluster (Mnova's "tt, 7.4/20.2" at 0.82 is not a real multiplet — a 20 Hz vicinal coupling in a chain is impossible; this is an unresolved aliphatic grease/hydrocarbon envelope). Also the small 7.08 and 6.82 lines (0.13 and 0.16 H, and the 10.6 Hz "doublet" at 6.82 has no partner in the spectrum).
- **Multiplicity fixes:** 4.46/4.01 are a mutually coupled geminal pair (J = 11.7 Hz reciprocal, so one diastereotopic CH₂ or an AB CH₂–O), not two independent doublets. 7.81 (d, 8.8), 6.56 (dd, 8.7/2.4) and 6.36 (d, 2.4) form one consistent 1,2,4-trisubstituted ABX ring. That leaves 6.32 (d, 1.7) needing a 1.7 Hz partner, which must be the line Mnova called a singlet at 7.10 — I labelled it a broad doublet. If you want that confirmed, expand 7.10 with more digital resolution.

Two exchangeable singlets (10.37, 9.16) plus 5.66 are consistent with NH/OH in DMSO-d6; a D₂O shake would confirm which.

```json
{"peaks": [{"shift": 10.37, "range": [10.39, 10.34], "mult": "s", "J": [], "integral": 1.0}, {"shift": 9.16, "range": [9.19, 9.13], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.81, "range": [7.83, 7.78], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 7.10, "range": [7.13, 7.09], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 6.56, "range": [6.59, 6.54], "mult": "dd", "J": [8.7, 2.4], "integral": 1.0}, {"shift": 6.36, "range": [6.38, 6.34], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 6.32, "range": [6.34, 6.30], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 5.66, "range": [5.69, 5.62], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.46, "range": [4.49, 4.43], "mult": "d", "J": [11.7], "integral": 1.0}, {"shift": 4.01, "range": [4.04, 3.97], "mult": "d", "J": [11.7], "integral": 1.0}, {"shift": 2.85, "range": [2.90, 2.80], "mult": "m", "J": [], "integral": 2.0}]}
```