## Processing

One pass in MestReNova: Advised Processing (FT with group-delay/apodization defaults), automatic phase (ph0 −1.6, ph1 +0.1), full-auto Whittaker baseline, referenced on the DMSO-d6 quintet (2.508 → 2.500 ppm). 500 MHz, DMSO-d6. No second corrective call was needed — the residual peaks (2.50 quintet, HDO ~3.33) agree with the header solvent.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170837/spectrum.png`
(processed document: `.../processed.mnova`)

## Peak table (touched up from the automatic multiplet analysis)

Integrals are Mnova-relative; the OCH3 singlet sits at 2.90, so the scale is already ≈1 H per unit and I have rounded to whole H where the multiplet is clean. Exchangeable signals are left at their observed (partly attenuated) values.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 7.06 | 7.08–7.04 | d | 2.0 | 1 |
| 7.01 | 7.04–6.98 | d | 8.4 | 1 |
| 6.89 | 6.92–6.86 | dd | 8.4, 2.0 | 1 |
| 6.47 | 6.50–6.43 | d (fine dt) | 15.8 (1.6) | 1 |
| 6.28 | 6.32–6.23 | dt | 15.8, 5.2 | 1 |
| 5.21 | 5.23–5.19 | d (OH) | 5.0 | 0.9 |
| 5.06 | 5.09–5.02 | d (OH) | 4.5 | 0.9 |
| 5.00 | 5.02–4.97 | d (OH) | 5.2 | 0.9 |
| 4.89 | 4.91–4.85 | d | 7.2 | 1 |
| 4.81 | 4.84–4.78 | t (OH) | 5.4 | 0.4 |
| 4.52 | 4.55–4.49 | t (OH) | 5.8 | 0.7 |
| 4.09 | 4.12–4.06 | m (dd-like) | ~5.3, 1.6 | 2 |
| 3.78 | 3.80–3.76 | s | – | 3 |
| 3.66 | 3.70–3.62 | ddd | 11.8, 5.2, 2.0 | 1 |
| 3.44 | 3.48–3.40 | dt | 11.8, 6.0 | 1 |
| 3.26 | 3.32–3.19 | m (overlapping) | – | 3 |
| 3.15 | 3.19–3.11 | td | 8.8, 5.2 | 1 |

Not compound peaks: 2.50 (m, residual DMSO-d5), ~3.33 (br s, HDO — it overlaps the sugar envelope, so the 3.19–3.32 integral is the least reliable in the table), 1.23 (m, 0.09 H, grease/alkane impurity).

What the data says, inferred rather than verified: a 1,2,4-trisubstituted aryl ring with an OCH3 (3.78), a *trans* CH=CH (J = 15.8) bearing an allylic CH2–OH (4.09 / OH 4.52), and a β-pyranoside (anomeric d, J = 7.2 Hz, axial–axial) with three CH–OH doublets and a CH2–OH triplet — i.e. consistent with coniferin (coniferyl alcohol 4-O-β-D-glucoside). I did not confirm the identity against a reference spectrum or 13C data.

```json
{"peaks": [
{"shift": 7.056, "range": [7.04, 7.08], "mult": "d", "J": [2.0], "integral": 1.0},
{"shift": 7.013, "range": [6.98, 7.04], "mult": "d", "J": [8.4], "integral": 1.0},
{"shift": 6.887, "range": [6.86, 6.92], "mult": "dd", "J": [8.4, 2.0], "integral": 1.0},
{"shift": 6.467, "range": [6.43, 6.50], "mult": "d", "J": [15.8], "integral": 1.0},
{"shift": 6.279, "range": [6.23, 6.32], "mult": "dt", "J": [15.8, 5.2], "integral": 1.0},
{"shift": 5.210, "range": [5.19, 5.23], "mult": "d", "J": [5.0], "integral": 0.9},
{"shift": 5.063, "range": [5.02, 5.09], "mult": "d", "J": [4.5], "integral": 0.9},
{"shift": 4.996, "range": [4.97, 5.02], "mult": "d", "J": [5.2], "integral": 0.9},
{"shift": 4.885, "range": [4.85, 4.91], "mult": "d", "J": [7.2], "integral": 1.0},
{"shift": 4.810, "range": [4.78, 4.84], "mult": "t", "J": [5.4], "integral": 0.4},
{"shift": 4.523, "range": [4.49, 4.55], "mult": "t", "J": [5.8], "integral": 0.7},
{"shift": 4.092, "range": [4.06, 4.12], "mult": "m", "J": [5.3, 1.6], "integral": 2.0},
{"shift": 3.779, "range": [3.76, 3.80], "mult": "s", "J": [], "integral": 3.0},
{"shift": 3.660, "range": [3.62, 3.70], "mult": "ddd", "J": [11.8, 5.2, 2.0], "integral": 1.0},
{"shift": 3.443, "range": [3.40, 3.48], "mult": "dt", "J": [11.8, 6.0], "integral": 1.0},
{"shift": 3.263, "range": [3.19, 3.32], "mult": "m", "J": [], "integral": 3.0},
{"shift": 3.150, "range": [3.11, 3.19], "mult": "td", "J": [8.8, 5.2], "integral": 1.0}
]}
```