Processed in MestReNova — one pass was enough.

**Processing:** Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 −2.5°, ph1 −0.1°), full-auto Whittaker baseline, referenced on the CD3OD line (3.329 → 3.310 ppm). 800 MHz, methanol‑d4.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213207/spectrum.png`
(processed document: `.../1H-mnova-213207/processed.mnova`)

**Referencing decision:** there is a sharp singlet at 0.090 ppm (S/N 205). Against the solvent-referenced axis it sits exactly where silicone grease appears in CD3OD (0.10), whereas calling it TMS would require shifting everything by −0.09 ppm and would move the CD3OD quintet off 3.31. I kept the solvent reference and treat 0.09 as grease.

**Non-compound lines removed from the table:** 3.31 (int 23, residual CHD2OD quintet) and 0.09 (grease). No HDO line was picked (it would be near 4.85, under the suppressed/flat region).

Integrals are relative (no structure supplied); they happen to scale sensibly if the 1.435 singlet is taken as 9H (a *tert*-butyl/Boc), which puts most one-proton multiplets at 0.8–1.0.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 7.30 | 7.37–7.23 | m | – | 4.8 (≈5H, mono-sub. aryl) |
| 2 | 5.81 | 5.84–5.79 | dd | 15.6, 10.2 | 0.9 (1H) |
| 3 | 5.51 | 5.54–5.48 | m | – | 1.6 |
| 4 | 5.35 | 5.37–5.33 | d | 10.4 | 0.8 (1H) |
| 5 | 4.17 | 4.20–4.15 | s (br) | – | 1.0 |
| 6 | 4.13 | 4.15–4.11 | d | 16.6 | 0.9 (1H) |
| 7 | 3.96 | 3.98–3.92 | d | 16.7 | 0.9 (1H) |
| 8 | 3.64 | 3.70–3.59 | m | – | 12.5 |
| 9 | 3.51 | 3.54–3.49 | m | – | 3.0 |
| 10 | 3.36 | 3.40–3.34 | m | – | 1.4 |
| 11 | 3.24 | 3.30–3.18 | m | – | 4.6 |
| 12 | 3.04 | 3.06–3.02 | dd | 13.3, 6.1 | 0.9 (1H) |
| 13 | 2.88 | 2.91–2.86 | m | – | 1.8 |
| 14 | 2.57 | 2.60–2.55 | t | 10.3 | 0.8 (1H) |
| 15 | 2.40 | 2.46–2.36 | td | 12.3, 10.0 | 1.2 |
| 16 | 2.00 | 2.02–1.97 | m | – | 0.9 (1H) |
| 17 | 1.65 | 1.79–1.62 | m | – | 0.8 |
| 18 | 1.52 | 1.54–1.51 | s | – | 2.8 (3H) |
| 19 | 1.47 | 1.49–1.46 | m | – | 3.5 |
| 20 | 1.435 | 1.46–1.41 | s | – | 9.0 |
| 21 | 1.29 | 1.32–1.27 | s (br) | – | 0.7 |
| 22 | 1.19 | 1.20–1.17 | s | – | 2.7 (3H) |
| 23 | 1.14 | 1.17–1.11 | d | 6.4 | 3.5 |

Edits I made to Mnova's automatic output, so you can judge them:

- Merged the "skipped" sub-peaks into their parents: 4.187 into the 4.17 signal, 3.925 into the 3.96 doublet, 2.449 into the 2.40 td, 1.792 and 1.629 into one 1.62–1.79 multiplet, 1.378/1.314 into the 1.29 line, 0.959 left out (int 0.05, noise-level).
- 1.29 was labelled "d, J = 2.2": 2.2 Hz is not a real vicinal coupling here; it is the GSD splitting a broad singlet/shoulder. Relabelled br s.
- 1.14 was labelled "dd, J = 6.4, 17.7". The 17.7 Hz "coupling" is the spacing between two overlapping lines, not a geminal J (the integral is 3.5, i.e. a methyl). Relabelled d, J = 6.4.
- Peaks 6 and 7 are a mutually coupled AB pair (16.6/16.7 Hz) — one diastereotopic CH2, probably N–CH2 or O–CH2 next to a carbonyl/aryl.

Two things to be aware of before you use these numbers:

- δ 3.59–3.70 (12.5) and 3.18–3.30 (4.6) are much larger than any other signal and sit exactly where PEG/glycerol/ethylene-glycol and residual methanol-derived material appear. With no structure given I left them in the compound list, but if the molecule has no polyether chain these are contamination, and the 3.4–3.5 lines are likely the same impurity.
- The region 3.30–3.40 is on the flank of the solvent quintet, so integrals 10 and the baseline there are the least reliable in the table.

Sum of the listed integrals is 65.8 on the scale where the *tert*-butyl is 9H; excluding items 8–11 it is 44.1, which is a more plausible proton count for one molecule.

```json
{"peaks": [
 {"shift": 7.30, "range": [7.23, 7.37], "mult": "m", "J": [], "integral": 4.8},
 {"shift": 5.81, "range": [5.79, 5.84], "mult": "dd", "J": [15.6, 10.2], "integral": 0.9},
 {"shift": 5.51, "range": [5.48, 5.54], "mult": "m", "J": [], "integral": 1.6},
 {"shift": 5.35, "range": [5.33, 5.37], "mult": "d", "J": [10.4], "integral": 0.8},
 {"shift": 4.17, "range": [4.15, 4.20], "mult": "br s", "J": [], "integral": 1.0},
 {"shift": 4.13, "range": [4.11, 4.15], "mult": "d", "J": [16.6], "integral": 0.9},
 {"shift": 3.96, "range": [3.92, 3.98], "mult": "d", "J": [16.7], "integral": 0.9},
 {"shift": 3.64, "range": [3.59, 3.70], "mult": "m", "J": [], "integral": 12.5},
 {"shift": 3.51, "range": [3.49, 3.54], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 3.36, "range": [3.34, 3.40], "mult": "m", "J": [], "integral": 1.4},
 {"shift": 3.24, "range": [3.18, 3.30], "mult": "m", "J": [], "integral": 4.6},
 {"shift": 3.04, "range": [3.02, 3.06], "mult": "dd", "J": [13.3, 6.1], "integral": 0.9},
 {"shift": 2.88, "range": [2.86, 2.91], "mult": "m", "J": [], "integral": 1.8},
 {"shift": 2.57, "range": [2.55, 2.60], "mult": "t", "J": [10.3], "integral": 0.8},
 {"shift": 2.40, "range": [2.36, 2.46], "mult": "td", "J": [12.3, 10.0], "integral": 1.2},
 {"shift": 2.00, "range": [1.97, 2.02], "mult": "m", "J": [], "integral": 0.9},
 {"shift": 1.65, "range": [1.62, 1.79], "mult": "m", "J": [], "integral": 0.8},
 {"shift": 1.52, "range": [1.51, 1.54], "mult": "s", "J": [], "integral": 2.8},
 {"shift": 1.47, "range": [1.46, 1.49], "mult": "m", "J": [], "integral": 3.5},
 {"shift": 1.435, "range": [1.41, 1.46], "mult": "s", "J": [], "integral": 9.0},
 {"shift": 1.29, "range": [1.27, 1.32], "mult": "br s", "J": [], "integral": 0.7},
 {"shift": 1.19, "range": [1.17, 1.20], "mult": "s", "J": [], "integral": 2.7},
 {"shift": 1.14, "range": [1.11, 1.17], "mult": "d", "J": [6.4], "integral": 3.5}
]}
```