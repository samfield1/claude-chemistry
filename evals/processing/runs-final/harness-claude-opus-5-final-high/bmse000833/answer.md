Processed. One pass was enough: Advised Processing → autophase (ph0 −4.8, ph1 +2.7) → full-auto Whittaker baseline → reference. TMS is present (S/N 30 000) and the axis is set on it; the CD3OD CHD2 quintet at 3.304 (J = 1.7 Hz) confirms the header solvent, so no corrective re-reference was needed.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203224/spectrum.png`
(processed document: `.../processed.mnova`)

1H NMR (500 MHz, CD3OD, TMS ref)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.95 | 3.98–3.89 | m (br, W½ ≈ 7 Hz) | – | 1 |
| 3.52 | 3.57–3.45 | tt | 11.1, 4.6 | 1 |
| 2.34 | 2.40–2.29 | ddd | 15.2, 9.9, 5.1 | 1 |
| 2.20 | 2.26–2.15 | ddd | 15.6, 9.5, 6.7 | 1 |
| 1.84 | 1.99–1.73 | m | – | 7 |
| 1.43 | 1.69–1.23 | m | – | 13 |
| 1.13 | 1.23–1.03 | m | – | 2 |
| 0.97 | 1.03–0.91 | m (overlapping s + d, J ≈ 6.5) | – | 6 |
| 0.71 | 0.74–0.69 | s | – | 3 |

Removed from the compound list: 3.304 (CD3OD residual CHD2 quintet) and 0.000 (TMS).

What I verified vs. inferred:
- Verified by the tool: shifts, ranges, Mnova's automatic multiplets and the J values above; the 2.34/2.20 pair has reciprocal geminal J (15.2/15.6 Hz), as expected for one diastereotopic CH2 adjacent to a carbonyl.
- Inferred: integrals are relative (no structure was supplied), normalized so each of the two oxymethine signals at 3.95 and 3.52 is 1 H. On that scale the methyl singlet at 0.71 comes out 2.7 → 3 H and the 1.03–0.91 envelope 6.4 → 6 H, and the whole aliphatic region sums to ~35 H. The crowded 1.99–0.91 envelopes are the least reliable integrals (±1 H) because the region is continuous and the region boundaries are arbitrary; 1.13 and 1.43 in particular are one continuous envelope cut in two.
- Also inferred, not checked against a reference: the pattern (two oxymethines, one a 3.52 tt with two ~11 Hz axial couplings, one broad at 3.95; a 19-H aliphatic envelope; a 0.71 methyl singlet; a second methyl singlet plus a methyl doublet near 0.95; an isolated diastereotopic CH2 α to a carbonyl) is that of a 3,12-dihydroxy-5β-cholan-24-oic acid, i.e. deoxycholic acid. Treat that as a suggestion; confirm with 13C/HSQC or an authentic sample.

```json
{"peaks": [
  {"shift": 3.95, "range": [3.89, 3.98], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 3.52, "range": [3.45, 3.57], "mult": "tt", "J": [11.1, 4.6], "integral": 1.0},
  {"shift": 2.34, "range": [2.29, 2.40], "mult": "ddd", "J": [15.2, 9.9, 5.1], "integral": 1.0},
  {"shift": 2.20, "range": [2.15, 2.26], "mult": "ddd", "J": [15.6, 9.5, 6.7], "integral": 1.0},
  {"shift": 1.84, "range": [1.73, 1.99], "mult": "m", "J": [], "integral": 7.0},
  {"shift": 1.43, "range": [1.23, 1.69], "mult": "m", "J": [], "integral": 13.0},
  {"shift": 1.13, "range": [1.03, 1.23], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 0.97, "range": [0.91, 1.03], "mult": "m", "J": [], "integral": 6.0},
  {"shift": 0.71, "range": [0.69, 0.74], "mult": "s", "J": [], "integral": 3.0}
]}
```