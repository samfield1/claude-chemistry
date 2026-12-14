**Processed.** 500 MHz, DMSO‑d6. Advised Processing (FT + window), automatic phase (ph0 1.1, ph1 2.1), full‑auto Whittaker baseline, then referencing. Mnova's solvent reference put DMSO at 2.500; the sharp, very intense singlet at −0.011 (S/N 5100) is TMS, so I re‑referenced it to 0.000 (+0.011 ppm on the whole axis). Both readings agree to 11 ppb, so nothing in the table moves meaningfully.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172651/spectrum.png`
Mnova document (carries the solvent reference, not the TMS tweak): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172651/processed.mnova`

Peak table (integrals relative, normalised to the 7.60 doublet = 1.00; no structure was given, so they are not scaled to an H count):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.08 | 9.11–9.05 | t | 1.5 | 1.78 |
| 7.75 | 7.77–7.73 | d | 2.1 | 1.00 |
| 7.68 | 7.72–7.64 | m (overlapped) | — | 3.38 |
| 7.60 | 7.62–7.57 | d | 1.7 | 1.00 |
| 7.55 | 7.57–7.52 | dd | 2.1, 8.4 | 1.60 |
| 7.43 | 7.47–7.40 | m | — | 5.25 |
| 5.21 | 5.25–5.18 | dd | 3.6, 7.8 | 1.87 |
| 4.54 | 4.62–4.47 | m (AB of a diastereotopic CH2) | — | 2.49 |
| 4.46 | 4.47–4.43 | s | — | 2.91 |

Touch-ups I made to the automated output, and caveats:

- Mnova called 7.68 a "dt, 1.7, 11.8 Hz". An 11.8 Hz coupling is not an aromatic coupling; that region is two or more overlapping signals and the 11.8 Hz is a false fit. Reported as m.
- 2.511 ppm (int 0.68) is the DMSO‑d6 residual quintet and −0.011 is TMS; both removed from the compound list. There will also be an HDO peak around 3.3 ppm that the automatic analysis did not flag as a multiplet.
- The integrals do not reduce to small whole numbers (1.78, 3.38, 5.25, 1.87, 2.49, 2.91). With this much overlap between 7.4 and 7.8 the region boundaries are arbitrary, and the 4.4–4.6 pair is one envelope split in two by the automatic picker. If you tell me the structure I will re-run with `smiles` so the integrals are scaled to the proton count and the 4.4–4.6 region integrated as one block.
- Aromatic pattern (d 2.1; dd 2.1, 8.4; d 1.7) is consistent with a 1,2,4-trisubstituted ring plus additional mono/other aromatic protons under the 7.43 envelope; the 9.08 "t, 1.5" is most likely an exchangeable or heteroaromatic H.

```json
{"peaks": [{"shift": 9.08, "range": [9.11, 9.05], "mult": "t", "J": [1.5], "integral": 1.78}, {"shift": 7.75, "range": [7.77, 7.73], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.68, "range": [7.72, 7.64], "mult": "m", "J": [], "integral": 3.38}, {"shift": 7.6, "range": [7.62, 7.57], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 7.55, "range": [7.57, 7.52], "mult": "dd", "J": [8.4, 2.1], "integral": 1.6}, {"shift": 7.43, "range": [7.47, 7.4], "mult": "m", "J": [], "integral": 5.25}, {"shift": 5.21, "range": [5.25, 5.18], "mult": "dd", "J": [7.8, 3.6], "integral": 1.87}, {"shift": 4.54, "range": [4.62, 4.47], "mult": "m", "J": [], "integral": 2.49}, {"shift": 4.46, "range": [4.47, 4.43], "mult": "s", "J": [], "integral": 2.91}]}
```