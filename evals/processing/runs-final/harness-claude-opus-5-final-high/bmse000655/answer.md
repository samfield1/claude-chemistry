## Processing

One pass in MestReNova on `./bmse000655/1H`: Advised Processing (FT with the acqus parameters, apodization, zero-fill), automatic phase (ph0 1.6, ph1 2.4), full-auto Whittaker baseline, then referencing.

Referencing note, because it matters here: the solvent is D2O (strong HDO line), and there is a sharp singlet with S/N 2885 at −0.059 ppm whose partner lines at 2.91 / 1.75 / 0.63 identify it as **DSS**, not grease. HDO drifts with temperature, so I kept the axis on DSS = 0.000 (+0.059 ppm applied). On that axis the residual HDO sits at 4.85 (the broad "m", int 0.6), and the doublet at 4.72 is a compound signal, not water.

Spectrum (500 MHz, D2O): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201434/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201434/processed.mnova`

## Peak table

Integrals normalised to the smallest 1H multiplet (the raw relative value 1.75 = 1H). Eight CH protons total; any OH is exchanged in D2O.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.46 | 7.49–7.42 | dd | 7.1, 1.7 | 1 |
| 7.35 | 7.40–7.30 | m (2 overlapping td) | ~7.4, 1.6 | 2 |
| 7.23 | 7.26–7.20 | d (br) | 7.3 | 1 |
| 6.62 | 6.65–6.58 | dd | 9.7, 1.5 | 1 |
| 6.03 | 6.06–5.99 | dd | 9.8, 3.8 | 1 |
| 4.72 | 4.74–4.69 | d | 4.8 | 1 |
| 4.46 | 4.49–4.43 | ddd | 4.9, 3.9, 1.5 | 1 |

Removed from the compound list (named): 4.85 residual HDO; 2.91, 1.75, 0.63, 0.00 DSS. One unassigned trace at 1.27 (0.08 H relative) — too small to call, consistent with a lipid/grease impurity.

What I changed from Mnova's automatic output: the 7.23 line is a resolved broad doublet rather than "m"; 7.35 is genuinely two overlapped td and stays "m"; the water and DSS lines were moved out of the compound table; J values were made reciprocal (4.6/4.9 → 4.8 Hz for the H-1/H-2 pair).

Inferred, not verified independently: the coupling network (a cis-CH=CH with J = 9.7–9.8, one allylic 1.5 Hz, a CHOH–CHOH pair with J = 4.8, plus four ortho-fused aromatic H) is self-consistent with **cis-1,2-dihydroxy-1,2-dihydronaphthalene** (naphthalene cis-dihydrodiol). Treat that as a reading of the spectrum, not an identification from the BMRB entry.

```json
{"peaks": [{"shift": 7.46, "range": [7.49, 7.42], "mult": "dd", "J": [7.1, 1.7], "integral": 1.0}, {"shift": 7.35, "range": [7.40, 7.30], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.23, "range": [7.26, 7.20], "mult": "d", "J": [7.3], "integral": 1.0}, {"shift": 6.62, "range": [6.65, 6.58], "mult": "dd", "J": [9.7, 1.5], "integral": 1.0}, {"shift": 6.03, "range": [6.06, 5.99], "mult": "dd", "J": [9.8, 3.8], "integral": 1.0}, {"shift": 4.72, "range": [4.74, 4.69], "mult": "d", "J": [4.8], "integral": 1.0}, {"shift": 4.46, "range": [4.49, 4.43], "mult": "ddd", "J": [4.9, 3.9, 1.5], "integral": 1.0}]}
```