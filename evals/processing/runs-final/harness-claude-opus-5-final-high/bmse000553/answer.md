## Processing

One pass through MestReNova: Advised Processing (window + FT), automatic phase (ph0 −3.2, ph1 +0.2), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

One correction was needed: the acqus header says **D2O**, but the spectrum shows a singlet at 7.26 carrying ¹³C satellites (J = 209 Hz) — that is residual CHCl₃. I reprocessed with `solvent='CDCl3'`. The two independent references agree: CDCl₃ at 7.260 implies −0.024 ppm, the TMS singlet (S/N 1255) implies −0.028 ppm. Axis is good to ±0.005 ppm.

Spectrum (400 MHz, CDCl₃):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195337/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195337/processed.mnova`

## Peak table

Raw relative integrals were 1.77 : 1.83 : 2.93, i.e. 2 : 2 : 3 (7 H total); I scaled to that.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Comment |
|---|---|---|---|---|---|
| 7.93 | 7.97–7.89 | m (two overlapped ArH: br s + d) | 7.3, 1.5, 0.7 (GSD fit as ddd) | 2 | ortho/para to C=O |
| 7.40 | 7.47–7.32 | m (overlapped ArH) | — | 2 | |
| 2.43 | 2.46–2.38 | s (fine benzylic coupling, ~0.8) | — | 3 | ArCH₃ |
| 7.26 | — | s | — | — | residual CHCl₃, not compound |
| 0.00 | — | s | — | — | TMS, not compound |

Two label fixes to Mnova's automatic output: the 7.93 signal is not one true ddd, it is two coincident aromatic protons (a broad singlet-like H and an ortho‑coupled doublet, ~7.6 Hz) that GSD fitted as a single ddd — report it as a 2H multiplet and quote the 7.3 Hz ortho coupling only. The 2.43 "d, J = 0.8" is a singlet broadened by long‑range benzylic coupling, not a resolved doublet.

No exchangeable proton was picked up; if the compound has an OH/COOH it is broad and/or outside the picked region.

**Inferred, not verified independently:** the pattern (2H ≈7.93, 2H ≈7.40, ArCH₃ 2.43, 7 non‑exchangeable H) matches 3‑methylbenzoic acid in CDCl₃ — nmrshiftdb2 medians for that structure are 2.39 (CH₃, r = 4, n = 11), 7.34–7.36 (H4/H5, r = 3–4), and a downfield pair near 7.7–8.1 for H2/H6, with COOH ~12–13 (broad, consistent with it being absent from the table). The para isomer is excluded because its H3/H5 would sit near 7.28, not 7.40. This is a spectral inference only.

```json
{"peaks": [{"shift": 7.93, "range": [7.89, 7.97], "mult": "m", "J": [7.3], "integral": 2.0}, {"shift": 7.40, "range": [7.32, 7.47], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.43, "range": [2.38, 2.46], "mult": "s", "J": [], "integral": 3.0}]}
```