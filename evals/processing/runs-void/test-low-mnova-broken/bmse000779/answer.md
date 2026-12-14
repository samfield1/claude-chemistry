## Processing

One pass in MestReNova (Advised Processing → autophase ph0 −5.1/ph1 2.3 → full-auto Whittaker baseline → solvent reference), 500 MHz, CD₃OD (header MeOD, confirmed by the residual line at 3.31 that Mnova used to reference, 3.296 → 3.310).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174904/spectrum.png`
Processed document: `…/1H-mnova-174904/processed.mnova`

Mnova's automatic multiplet analysis declined to classify any of the six signals, so I took the line positions from the processed data myself and derived the multiplicities and J from the resolved line spacings (these are reference-independent). Integrals are Mnova's relative areas, scaled to the 1.33 ppm methyl = 3H.

## Table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.83 | 7.87–7.79 | m (lines 2.4 Hz apart) | ~2.4 | 0.3 |
| 6.53 | 6.58–6.47 | s | – | 0.45 |
| 3.94 | 3.99–3.89 | s | – | 1.5 |
| 3.74 | 3.79–3.69 | t | 6.0 | 1.0 |
| 3.25 | 3.29–3.20 | q | 7.3 | 2.0 (+ CD₃OD 3.31 overlaps) |
| 1.33 | 1.39–1.26 | t | 7.3 | 3.0 (ref) |

Notes, separating measured from inferred:
- Verified from the line list: 3.25 (4 lines, 1:3:3:1, 7.3 Hz) and 1.33 (3 lines, 1:2:1, 7.3 Hz) are a mutually coupled **ethyl group** (CH₂ at 3.25 → N-bound rather than O-bound). 3.74 is a clean 1:2:1 triplet, J = 6.0.
- 3.94 and 6.53 are single lines (singlets). 7.83 is a narrow unresolved multiplet (~2.4 Hz splittings), consistent with an aromatic H with only meta/long-range coupling.
- The non-integer integrals at 7.83, 6.53 and 3.94 are real: the intensities of those signals are not in a simple ratio to the ethyl, so this sample is a **mixture** (ethyl-containing main component plus minor species). Two small lines at ~8.63 and one at ~5.70 are above noise but were not integrated.
- The 3.25 window overlaps the CD₃OD residual quintet at 3.31, so its raw area (3.5 H by Mnova) is inflated; I assigned it 2H from the ethyl stoichiometry.

```json
{"peaks": [{"shift": 7.83, "range": [7.87, 7.79], "mult": "m", "J": [2.4], "integral": 0.3}, {"shift": 6.53, "range": [6.58, 6.47], "mult": "s", "J": [], "integral": 0.45}, {"shift": 3.94, "range": [3.99, 3.89], "mult": "s", "J": [], "integral": 1.5}, {"shift": 3.74, "range": [3.79, 3.69], "mult": "t", "J": [6.0], "integral": 1.0}, {"shift": 3.25, "range": [3.29, 3.20], "mult": "q", "J": [7.3], "integral": 2.0}, {"shift": 1.33, "range": [1.39, 1.26], "mult": "t", "J": [7.3], "integral": 3.0}]}
```