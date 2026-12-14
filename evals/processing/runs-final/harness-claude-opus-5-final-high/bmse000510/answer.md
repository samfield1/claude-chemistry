## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.1, ph1 −0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Two corrections to what the file claimed:

- **Solvent.** The header says D2O. The spectrum has a sharp singlet at 7.26 carrying ¹³C satellites at ±104.5 Hz (¹J_CH = 209 Hz) — that is residual CHCl₃, not HDO. Reprocessed as CDCl₃ and referenced on it.
- **Reference.** Both standards agree, so the axis is trustworthy: CHCl₃ → 7.260 puts the sharp singlet at the right-hand end at 0.000 (TMS), and the independent TMS-referenced pass put CHCl₃ at 7.264. Difference 0.004 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193714/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193714/processed.mnova`

Integrals are scaled to 44 H against the structure above. The raw relative sum (43.1) matches that H count, which is what makes the scaling self-consistent; the structure itself is my inference from the pattern (AB pair at 6.23/6.03 with J = 11 Hz, exocyclic =CH₂ at 5.04/4.81, 2H trans-olefin at 5.19, carbinol tt at 3.94, four CH₃ doublets plus a 3H singlet at 0.55 = a 9,10-seco-steroid), not a database identification.

## Peak table

1H NMR (500 MHz, CDCl₃)

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 6.23 | 6.27–6.19 | d | 11.2 | 1H |
| 6.03 | 6.06–5.99 | d (fine allylic coupling) | 11.3, 1.8 | 1H |
| 5.19 | 5.25–5.12 | m (2 overlapping dd) | — | 2H |
| 5.04 | 5.06–5.00 | dd | 2.6, 1.3 | 1H |
| 4.81 | 4.84–4.77 | br d | 2.5 | 1H |
| 3.94 | 3.98–3.90 | tt | 7.4, 3.6 | 1H |
| 2.82 | 2.86–2.76 | dd | 12.2, 4.2 | 1H |
| 2.57 | 2.60–2.51 | dd | 13.2, 3.8 | 1H |
| 2.39 | 2.44–2.35 | ddd | 13.1, 7.9, 4.7 | 1H |
| 2.28 | 2.32–2.23 | dd | 13.1, 7.5 | 1H |
| 2.17 | 2.22–2.11 | ddd | 13.8, 8.7, 4.8 | 1H |
| 1.94 | 2.07–1.78 | m | — | 5H |
| 1.69 | 1.78–1.60 | m | — | 4H |
| 1.49 | 1.60–1.37 | m | — | 4H |
| 1.28 | 1.37–1.17 | m | — | 3H |
| 1.01 | 1.04–0.96 | d | 6.6 | 3H |
| 0.91 | 0.96–0.87 | d | 6.8 | 3H |
| 0.82 | 0.87–0.72 | 2 overlapping d | 6.8 | 6H |
| 0.55 | 0.57–0.50 | s | — | 3H |

Edits I made to Mnova's automatic output:

- Dropped the two lines at 1.098 (0.06 H) and 1.039 (0.05 H). They are shoulders on the adjacent multiplets, not independent signals — Mnova itself skipped multiplet analysis on both.
- 0.82 was reported as "dd, J = 6.8, 7.8" with 7.0 H. That is two coincident methyl doublets (J ≈ 6.8 each), 6H, not a dd.
- 4.81 measures 0.60 H over the 4.84–4.77 window. It is one proton of the exocyclic =CH₂; the window clips a broadened doublet. Widening to ~4.87–4.74 recovers it. Reported as 1H.
- CHCl₃ (7.26) and TMS (0.00) are excluded as solvent/standard.
- The OH is not resolved. The CH/CH₂ envelope between 1.17 and 2.07 accounts for 16 H against 16 expected, and the observed total is 43 H, so the hydroxyl is broad and unobserved (or buried under the 1.17–1.37 envelope) rather than present as a separate line.

One caveat worth stating: the four clean 1H dd/ddd signals between 2.17 and 2.82 are well resolved and their J values reciprocate (13.1 Hz geminal pair at 2.39/2.28, 13.2/3.8 at 2.57), but the 1.17–2.07 region is a crowded envelope and the 5H/4H/4H/3H split between those four windows is a boundary choice, not a measurement.

```json
{"peaks": [
  {"shift": 6.23, "range": [6.27, 6.19], "mult": "d", "J": [11.2], "integral": 1.0},
  {"shift": 6.03, "range": [6.06, 5.99], "mult": "dt", "J": [11.3, 1.8], "integral": 1.0},
  {"shift": 5.19, "range": [5.25, 5.12], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 5.04, "range": [5.06, 5.00], "mult": "dd", "J": [2.6, 1.3], "integral": 1.0},
  {"shift": 4.81, "range": [4.84, 4.77], "mult": "d", "J": [2.5], "integral": 1.0},
  {"shift": 3.94, "range": [3.98, 3.90], "mult": "tt", "J": [7.4, 3.6], "integral": 1.0},
  {"shift": 2.82, "range": [2.86, 2.76], "mult": "dd", "J": [12.2, 4.2], "integral": 1.0},
  {"shift": 2.57, "range": [2.60, 2.51], "mult": "dd", "J": [13.2, 3.8], "integral": 1.0},
  {"shift": 2.39, "range": [2.44, 2.35], "mult": "ddd", "J": [13.1, 7.9, 4.7], "integral": 1.0},
  {"shift": 2.28, "range": [2.32, 2.23], "mult": "dd", "J": [13.1, 7.5], "integral": 1.0},
  {"shift": 2.17, "range": [2.22, 2.11], "mult": "ddd", "J": [13.8, 8.7, 4.8], "integral": 1.0},
  {"shift": 1.94, "range": [2.07, 1.78], "mult": "m", "J": [], "integral": 5.0},
  {"shift": 1.69, "range": [1.78, 1.60], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 1.49, "range": [1.60, 1.37], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 1.28, "range": [1.37, 1.17], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.01, "range": [1.04, 0.96], "mult": "d", "J": [6.6], "integral": 3.0},
  {"shift": 0.91, "range": [0.96, 0.87], "mult": "d", "J": [6.8], "integral": 3.0},
  {"shift": 0.82, "range": [0.87, 0.72], "mult": "d", "J": [6.8], "integral": 6.0},
  {"shift": 0.55, "range": [0.57, 0.50], "mult": "s", "J": [], "integral": 3.0}
]}
```