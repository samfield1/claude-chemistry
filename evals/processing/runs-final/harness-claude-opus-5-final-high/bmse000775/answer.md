## Processing

One pass in MestReNova on `./bmse000775/1H`: Advised Processing (FT with the acquisition's group delay/apodisation defaults), automatic phase (ph0 1.1°, ph1 2.3°), full-auto Whittaker baseline, then solvent referencing. 500 MHz, solvent CD3OD from the header; the residual peaks confirm it (CHD2 line referenced 3.183 → 3.310 ppm, a +0.127 ppm shift applied to the whole axis). Peak picking by GSD, multiplets by Mnova's automatic analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202910/spectrum.png`
Processed document (open to inspect/touch up): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202910/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I normalised to the 7.10 ddd = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) | note |
|---|---|---|---|---|---|
| 7.44 | 7.49–7.40 | m (2 overlapping ArH) | ~7.8, ~2 (unresolved) | 1.92 | |
| 7.36 | 7.40–7.33 | t | 8.0 | 1.08 | |
| 7.10 | 7.15–7.07 | ddd | 8.2, 2.6, 1.1 | 1.00 | |
| 3.84 | 3.87–3.82 | s | – | 3.89 | OCH3-type |
| 4.94 | 4.95–4.93 | s (br) | – | (2.27 rel.) | HDO — not compound |
| 3.31 | 3.32–3.30 | quint | 1.7 | (0.69 rel.) | CD3OD residual (reference) |
| 2.14 | 2.20–2.10 | s | – | (0.31 rel.) | acetone impurity |

Changes I made to Mnova's automatic output: moved 4.94, 3.31 and 2.14 out of the compound list (water, residual methanol, acetone — the two "skipped" multiplets were the solvent lines); relabelled 7.36 as a clean triplet, J 8.0 (reciprocal with the 8.2 Hz ortho coupling of the 7.10 ddd); kept 7.44 as m because it is two coincident ring protons.

What I verified vs inferred: the shifts, J values and integral areas come from the processed data. The 7.10 ddd (8.2, 2.6, 1.1), the 8.0 Hz triplet and the 2H multiplet at 7.44 are the signature of a 1,3-disubstituted benzene (H4/H5/H2+H6), with one OCH3 at 3.84 — that assignment is inference, not a confirmed identification, and I did not try to name the compound from the BMRB accession. One caveat worth a manual look: the 3.84 singlet integrates ~3.9 H against 4 aromatic H, i.e. ~0.9 H high for a single methoxy. Either the baseline under the aromatic multiplets is slightly over-subtracted or there is a second small singlet buried under 3.84.

```json
{"peaks": [{"shift": 7.44, "range": [7.40, 7.49], "mult": "m", "J": [], "integral": 1.92}, {"shift": 7.36, "range": [7.33, 7.40], "mult": "t", "J": [8.0], "integral": 1.08}, {"shift": 7.10, "range": [7.07, 7.15], "mult": "ddd", "J": [8.2, 2.6, 1.1], "integral": 1.0}, {"shift": 3.84, "range": [3.82, 3.87], "mult": "s", "J": [], "integral": 3.89}]}
```