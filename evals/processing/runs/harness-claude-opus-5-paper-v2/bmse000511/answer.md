# Processed spectrum

**1H NMR, 500 MHz, CDCl3.** Pipeline: Advised Processing (window + FT + zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, referenced on residual CHCl3 → 7.26 ppm, then GSD peak picking and automatic multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-143427/spectrum.png`
Processed document: `.../1H-mnova-143427/processed.mnova`

**Referencing decision.** There is a sharp singlet at 0.091 ppm (S/N 1594). Read as TMS it would demand a −0.091 ppm shift of the whole axis; read as silicone grease (0.07 in CDCl3) it is off by only +0.021. The CDCl3 satellites were not found, but the water line lands at 1.564 (lit. 1.56) on the current axis, so I kept the solvent reference and treat the 0.09 singlet as grease. If you know TMS was added, subtract 0.09 ppm from every shift below.

**What the spectrum is.** The 6-methoxyquinoline set (8.63 d 4.5; 8.01 d 9.2; 7.59 d 4.5; 7.37; 7.25; OMe 3.94), a vinyl group (6.13 CH, 5.13 =CH2), an ArCH(OH) doublet at 5.65 and 11 quinuclidine protons between 3.4 and 1.2 are the cinchona alkaloid skeleton, C20H24N2O2 (24 H, verified). Inferred, not proven by this data alone: the vinyl CH at 6.13 and CH–OH at 5.65 fit quinidine better than quinine (quinine's vinyl CH sits near 5.8); distinguishing the C8/C9 diastereomers properly needs the 13C or an authentic comparison.

# Peak table

Integrals are Mnova's, scaled to 24 H; the "H" column is the rounded value the structure requires. Narrow integration windows under-count the broad aromatic lines, which is why the raw aromatic values sit near 0.6–0.8.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (scaled) | H | assignment |
|---|---|---|---|---|---|---|
| 8.63 | 8.65–8.61 | d | 4.5 | 0.63 | 1 | H2′ (quinoline α-CH) |
| 8.01 | 8.04–7.99 | d | 9.2 | 0.62 | 1 | H8′ |
| 7.59 | 7.61–7.56 | d (br) | 4.5 | 0.83 | 1 | H3′ |
| 7.37 | 7.40–7.34 | m (dd-like) | ≈9.2, 2.6 (inferred from pattern) | 0.69 | 1 | H7′ |
| 7.25 | 7.27–7.24 | d (br) | ≈2.6 | 1.02 | 1 + CHCl3 | H5′ overlapped with residual CHCl3 |
| 6.13 | 6.18–6.07 | m (ddd-like) | not resolved by auto-fit | 0.69 | 1 | CH=CH2 |
| 5.65 | 5.67–5.62 | d | 4.3 | 1.13 | 1 | ArCH(OH) |
| 5.13 | 5.16–5.10 | m | — | 1.46 | 2 | =CH2 |
| 4.78 | 4.80–4.76 | br s | — | 0.51 | 1 | OH (exchangeable, under-integrated) |
| 3.94 | 3.96–3.92 | s | — | 2.93 | 3 | OCH3 (Mnova's "d, 4.2" is a GSD artifact) |
| 3.41 | 3.46–3.37 | ddd | 13.7, 7.8, 2.3 | 1.05 | 1 | quinuclidine NCH2 (H6a) |
| 3.12 | 3.16–3.05 | m (tt-like) | 10.8, 5.4 | 1.26 | 1 | H8 (NCH next to carbinol) |
| 2.89 | 3.02–2.75 | m | — | 3.98 | 3 | NCH2 (H2, H6b, H7a) |
| 2.31 | 2.35–2.26 | m (q-like) | ≈8.4 | 0.88 | 1 | H3 (allylic CH) |
| 2.13 | 2.17–2.08 | m | — | 1.07 | 1 | CH2 |
| 1.84 | 1.87–1.81 | m | — | 0.86 | 1 | H4 (bridge CH) |
| 1.56 | 1.66–1.43 | m | — | 2.84 | 2 + H2O | CH2 overlapped with water (1.564) |
| 1.21 | 1.27–1.13 | m | — | 1.18 | 1 | CH2 |

Not compound: 1.56 (H2O, partly under the CH2 multiplet), 7.25 (CHCl3, under H5′), 0.09 (silicone grease/TMS), and 0.95 (t, 7.2, 0.36 H) — an ethyl-bearing impurity, most likely the dihydro alkaloid that accompanies these alkaloids commercially.

```json
{"peaks": [
 {"shift": 8.63, "range": [8.65, 8.61], "mult": "d", "J": [4.5], "integral": 1.0},
 {"shift": 8.01, "range": [8.04, 7.99], "mult": "d", "J": [9.2], "integral": 1.0},
 {"shift": 7.59, "range": [7.61, 7.56], "mult": "d", "J": [4.5], "integral": 1.0},
 {"shift": 7.37, "range": [7.40, 7.34], "mult": "dd", "J": [9.2, 2.6], "integral": 1.0},
 {"shift": 7.25, "range": [7.27, 7.24], "mult": "d", "J": [2.6], "integral": 1.0},
 {"shift": 6.13, "range": [6.18, 6.07], "mult": "ddd", "J": [], "integral": 1.0},
 {"shift": 5.65, "range": [5.67, 5.62], "mult": "d", "J": [4.3], "integral": 1.0},
 {"shift": 5.13, "range": [5.16, 5.10], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 4.78, "range": [4.80, 4.76], "mult": "br s", "J": [], "integral": 1.0},
 {"shift": 3.94, "range": [3.96, 3.92], "mult": "s", "J": [], "integral": 3.0},
 {"shift": 3.41, "range": [3.46, 3.37], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0},
 {"shift": 3.12, "range": [3.16, 3.05], "mult": "m", "J": [10.8, 5.4], "integral": 1.0},
 {"shift": 2.89, "range": [3.02, 2.75], "mult": "m", "J": [], "integral": 3.0},
 {"shift": 2.31, "range": [2.35, 2.26], "mult": "m", "J": [8.4], "integral": 1.0},
 {"shift": 2.13, "range": [2.17, 2.08], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.84, "range": [1.87, 1.81], "mult": "m", "J": [], "integral": 1.0},
 {"shift": 1.56, "range": [1.66, 1.43], "mult": "m", "J": [], "integral": 2.0},
 {"shift": 1.21, "range": [1.27, 1.13], "mult": "m", "J": [], "integral": 1.0}
]}
```