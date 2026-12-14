## Processing

One pass in MestReNova: Advised Processing (FT with the acqus-derived parameters), automatic phase (ph0 −1.3, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

One correction was needed: the acquisition header says D2O, but the spectrum does not. The 2.50 ppm multiplet is the DMSO-d5 quintet and 3.34 ppm is H2O in DMSO, there is a sharp TMS singlet at 0.00, and the CH2 at 4.07 is a *td* with a 5.4 Hz partner at 4.76 — a CH2–OH coupling that cannot survive in D2O. So I re-referenced to DMSO-d6 at 2.500 (TMS lands at −0.002, i.e. the two references agree to 2 ppb).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200508/spectrum.png`
Processed document: same folder, `processed.mnova`

## Peak table

Integrals scaled to 12 H for (E)-coniferyl alcohol, C10H12O3.

| δ (ppm) | range | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.99 | 9.01–8.97 | s (br) | – | 0.8 (1 H) | Ar‑OH (partly exchanged) |
| 6.99 | 7.02–6.97 | d | 2.0 | 1.0 | H‑2 |
| 6.79 | 6.82–6.76 | dd | 8.1, 2.0 | 1.0 | H‑6 |
| 6.70 | 6.74–6.68 | d | 8.1 | 1.0 | H‑5 |
| 6.41 | 6.45–6.38 | d (dt) | 15.9, 1.6 | 1.0 | ArCH= |
| 6.18 | 6.22–6.13 | dt | 15.9, 5.4 | 1.0 | =CH‑CH2 |
| 4.76 | 4.77–4.75 | t (br) | 5.4 | 0.2 (1 H) | CH2‑OH (exchanging) |
| 4.07 | 4.11–4.04 | td | 5.4, 1.7 | 2.1 (2 H) | CH2O |
| 3.78 | 3.80–3.75 | s | – | 3.1 (3 H) | OCH3 |

Not compound: 3.34 (H2O), 2.50 (DMSO-d5), 0.00 (TMS).

Notes on the automated output I changed: Mnova labelled 4.76 and 2.50 as unanalysed "m" — 4.76 is the hydroxyl triplet (J 5.4, reciprocal with the 4.07 td) and 2.50 is solvent. The 6.41 signal is formally a dt (15.9, 1.6) but a chemist writes it as a d with the small allylic coupling noted. The two OH integrals (0.8 and 0.2 H) are low because of exchange with the 3.34 ppm water; the 9 protons on carbon integrate correctly to 1:1:1:1:1:2:3. J reciprocity checks out for all pairs (8.1, 2.0, 15.9, 5.4).

```json
{"peaks": [{"shift": 8.99, "range": [9.01, 8.97], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.99, "range": [7.02, 6.97], "mult": "d", "J": [2.0], "integral": 1.0}, {"shift": 6.79, "range": [6.82, 6.76], "mult": "dd", "J": [8.1, 2.0], "integral": 1.0}, {"shift": 6.70, "range": [6.74, 6.68], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 6.41, "range": [6.45, 6.38], "mult": "dt", "J": [15.9, 1.6], "integral": 1.0}, {"shift": 6.18, "range": [6.22, 6.13], "mult": "dt", "J": [15.9, 5.4], "integral": 1.0}, {"shift": 4.76, "range": [4.77, 4.75], "mult": "t", "J": [5.4], "integral": 1.0}, {"shift": 4.07, "range": [4.11, 4.04], "mult": "td", "J": [5.4, 1.7], "integral": 2.0}, {"shift": 3.78, "range": [3.80, 3.75], "mult": "s", "J": [], "integral": 3.0}]}
```