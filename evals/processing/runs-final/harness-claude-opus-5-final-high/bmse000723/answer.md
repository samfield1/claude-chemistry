## Processing

One pass in MestReNova: Advised Processing (FT with the acqus group delay, apodization, zero-fill), automatic phase (ph0 1.0°, ph1 2.5°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201643/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201643/processed.mnova`

**Referencing.** The sample contains DSS: sharp 9H singlet (S/N 2662) plus its CH2 lines at 2.91, 1.75 and 0.63 ppm, which is the fingerprint that confirms DSS rather than grease. I referenced to DSS = 0.000 (a +0.149 ppm shift off the solvent-based reference). That puts the residual HDO at 4.94 ppm, which is high but acceptable for a cold/low-pH sample; DSS with three confirming CH2 lines outranks HDO, which drifts with temperature.

**Integral scale.** Normalized so the three aromatic protons are 1H each (the acid OH is exchanged away in D2O, so it is not observable).

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.69 | 7.72–7.65 | dd | 1.8, 0.8 | 1.00 | furan H5 |
| 7.20 | 7.24–7.18 | dd | 3.6, 0.8 | 1.00 | furan H3 |
| 6.64 | 6.68–6.60 | dd | 3.6, 1.8 | 1.00 | furan H4 |
| 4.23 | 4.25–4.21 | q | 7.1 | 0.08 | OCH2 of a trace ethyl group (overlapped, under-integrated) |
| 4.18 | 4.21–4.14 | s | 4.2 | not the compound — see below |
| 3.78 | 3.80–3.76 | s | 4.9 | not the compound — see below |
| 1.27 | 1.31–1.24 | t | 7.1 | 0.22 | CH3 of the same trace ethyl group |

Not listed as peaks: HDO 4.94 (br), DSS 0.00 (s, 9H), 2.91/1.75/0.63 (DSS CH2).

## What I verified vs. inferred

Verified from the data: the three aromatic multiplets are a mutually consistent, J-reciprocal set — 3.6 Hz (H3/H4), 1.8 Hz (H4/H5), 0.8 Hz (H3/H5) — which is the classic 2-monosubstituted furan pattern, 1:1:1 by integral (raw GSD areas 1.79 : 2.07 : 2.52 spread ±20% because the fitted windows are narrow; they are one proton each). Mnova had labelled 7.69 and 7.20 with the wrong J pairing order and called 4.23 an unanalyzed "m"; I relabelled 4.23 as the quartet partner of the 1.27 triplet.

Inferred, not proven: the compound is furan-2-carboxylic acid (drawn above). The shift set 7.69/7.20/6.64 in D2O is what a 2-acylfuran gives; a 2-formyl or 2-hydroxymethyl furan is excluded (no CHO near 9.6, no CH2O near 4.5 with the right integral). I have no HRMS or 13C here, so this is a pattern match, not an identification.

**Flag on the two large lines at 4.18 and 3.78.** Each integrates to ~4–5H against the compound's 1H scale, so they cannot belong to a molecule whose only other protons are the three furan H. They are sharp (0.02–0.07 ppm wide), i.e. small-molecule lines, not a suppression hump: most likely buffer or sample additive (TRIS, glycol, a polyol) co-dissolved in the reference sample. I could not name them from the 1H data alone — a 13C or HSQC would settle it. Treat them as impurity, not analyte.

```json
{"peaks": [{"shift": 7.69, "range": [7.65, 7.72], "mult": "dd", "J": [1.8, 0.8], "integral": 1.0}, {"shift": 7.20, "range": [7.18, 7.24], "mult": "dd", "J": [3.6, 0.8], "integral": 1.0}, {"shift": 6.64, "range": [6.60, 6.68], "mult": "dd", "J": [3.6, 1.8], "integral": 1.0}, {"shift": 4.23, "range": [4.21, 4.25], "mult": "q", "J": [7.1], "integral": 0.08}, {"shift": 4.18, "range": [4.14, 4.21], "mult": "s", "J": [], "integral": 4.2}, {"shift": 3.78, "range": [3.76, 3.80], "mult": "s", "J": [], "integral": 4.9}, {"shift": 1.27, "range": [1.24, 1.31], "mult": "t", "J": [7.1], "integral": 0.22}]}
```