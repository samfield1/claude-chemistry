## Processing

One pass in MestReNova: Advised Processing (FT + window + zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, solvent reference, then GSD peak picking and automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171005/spectrum.png`
Processed document: `.../1H-mnova-171005/processed.mnova`

Two referencing flags, and what I did with them:

- The line the solvent reference was placed on (7.26) has no 13C satellites, so it is a compound aromatic H, not residual CHCl3 — residual CHCl3 is underneath it, which is why that region over-integrates.
- A sharp singlet at 0.095 ppm. Read as TMS it would mean the axis is +0.095 ppm high. I did **not** apply that: the shift set is a textbook cinchona alkaloid pattern (BMRB bmse000511 is in that family), and shifting everything by −0.095 would put H2′ at 8.54 and OCH3 at 3.84, both ~0.1 ppm below the literature values for quinidine in CDCl3, whereas the current axis matches them. I treat 0.095 as silicone grease (expected 0.07, i.e. axis off by only +0.025, within normal error). This is a judgement call, not a measurement.

The data are consistent with **quinidine/quinine-type** structure: ArH ×5, OCH3 s 3H, CHOH d, vinyl CH + =CH2, quinuclidine envelope. The small 0.95 t (3H-worth at ~0.35 scaled) and part of the 1.21 m are a dihydro (ethyl) congener impurity, not the main compound.

## Peak table

Integrals scaled so OCH3 = 3H (Mnova normalisation to 24 H). The five aromatic lines come out 0.6–0.8 rather than 1.0 — a baseline/relaxation artefact in that window; I round them to 1H each.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.63 | 8.66–8.56 | d | 4.5 | 1 |
| 8.01 | 8.05–7.94 | d | 9.2 | 1 |
| 7.59 | 7.62–7.52 | d | 4.5 | 1 |
| 7.37 | 7.40–7.29 | m (dd) | — (ortho 9.2 + meta, unresolved) | 1 |
| 7.26 | 7.29–7.19 | m | — | 1 + residual CHCl3 |
| 6.13 | 6.19–6.03 | m (ddd, vinyl CH) | — | 1 |
| 5.65 | 5.71–5.57 | d | 4.3 | 1 |
| 5.13 | 5.19–5.05 | m (=CH2) | — | 2 |
| 4.78 | 4.85–4.71 | br s (OH) | — | 1 |
| 3.94 | 4.01–3.87 | s (OCH3) | — | 3 |
| 3.41 | 3.48–3.34 | ddd | 13.7, 7.8, 2.3 | 1 |
| 3.11 | 3.18–3.04 | tt | 10.8, 5.4 | 1 |
| 2.89 | 3.04–2.70 | m | — | 4 |
| 2.31 | 2.37–2.22 | m (q-like) | ~8.4 | 1 |
| 2.13 | 2.20–2.07 | m | — | 1 |
| 1.84 | 1.90–1.78 | m | — | 1 |
| 1.57 | 1.71–1.43 | m | — | 2 (+ H2O) |
| 1.21 | 1.27–1.13 | m | — | ~1 (incl. impurity) |
| 0.95 | 1.01–0.90 | t | 7.2 | ~0.4 (impurity CH3) |

Changes I made to Mnova's automatic output: 3.94 relabelled s (OCH3 — Mnova's "d, 4.2" is an artefact of an overlapping neighbour); 7.26 and 4.78 relabelled m / br s; the stray 1.761 entry (0.06 H) merged into the 1.43–1.71 envelope; 1.84's "dq 2.2, 4.5" dropped as unreliable; water and grease excluded from the compound list.

```json
{"peaks": [
 {"shift": 8.63, "range": [8.56, 8.66], "mult": "d", "J": [4.5], "integral": 1.0},
 {"shift": 8.01, "range": [7.94, 8.05], "mult": "d", "J": [9.2], "integral": 1.0},
 {"shift": 7.59, "range": [7.52, 7.62], "mult": "d", "J": [4.5], "integral": 1.0},
 {"shift": 7.37, "range": [7.29, 7.40], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 7.26, "range": [7.19, 7.29], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 6.13, "range": [6.03, 6.19], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 5.65, "range": [5.57, 5.71], "mult": "d", "J": [4.3], "integral": 1.0},
 {"shift": 5.13, "range": [5.05, 5.19], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 4.78, "range": [4.71, 4.85], "mult": "br s", "J": [], "integral": 1.0},
 {"shift": 3.94, "range": [3.87, 4.01], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 3.41, "range": [3.34, 3.48], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0},
 {"shift": 3.11, "range": [3.04, 3.18], "mult": "tt", "J": [10.8, 5.4], "integral": 1.0},
 {"shift": 2.89, "range": [2.70, 3.04], "mult": "m", "J": [], "integral": 4.0},
 {"shift": 2.31, "range": [2.22, 2.37], "mult": "m", "J": [8.4], "integral": 1.0},
 {"shift": 2.13, "range": [2.07, 2.20], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.84, "range": [1.78, 1.90], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.57, "range": [1.43, 1.71], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 1.21, "range": [1.13, 1.27], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 0.95, "range": [0.90, 1.01], "mult": "t", "J": [7.2], "integral": 0.4}
]}
```