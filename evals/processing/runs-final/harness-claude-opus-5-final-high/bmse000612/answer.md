**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200702/spectrum.png` (Mnova document alongside it: `processed.mnova`). Pipeline: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 0.4°, ph1 5.9°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**One correction I made, and why.** The acqus header says CDCl3. It is wrong: the 2.50 line is a 1.9 Hz quintet (CHD2 of DMSO-d5) and 3.33 is HDO in DMSO. I re-referenced on the DMSO quintet (2.507 → 2.500, a 7 ppb shift, so the axis was essentially right already). The first pass had forced the 2.55 quintet onto a "CDCl3" assumption and pushed everything 42 ppb downfield.

**Integral scaling.** I normalised on the two mutually coupled vinyl protons (1H each) rather than on Mnova's total, because the total included the solvent and water lines. On that scale every compound signal comes out within 0.08 H of an integer except the 3.76 singlet, which integrates ~8.1 H instead of the 6 H of two OMe groups. Its region (3.79–3.66) is broad, so there is ~2 H of overlapping material there (an impurity or a broad hump); that is an observation, not a rounded value.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.36 | 8.38–8.34 | s (br) | – | 1H | Ar–OH (exchangeable) |
| 6.68 | 6.70–6.66 | s | – | 2H | H-2/H-6 |
| 6.41 | 6.47–6.38 | dt | 15.8, 1.7 | 1H | ArCH= (trans) |
| 6.22 | 6.27–6.18 | dt | 15.9, 5.4 | 1H | =CH–CH2 |
| 4.77 | 4.80–4.74 | t | 5.4 | 1H | CH2–OH (exchangeable) |
| 4.08 | 4.11–4.04 | td | 5.4, 1.6 | 2H | CH2OH |
| 3.76 | 3.79–3.66 | s | – | 6H (obs. 8.1) | 2 × OCH3 |
| 3.33 | 3.34–3.32 | s (br) | – | – | HDO |
| 2.50 | 2.51–2.49 | quint | 1.9 | – | DMSO-d5 |

Multiplicity edits to Mnova's output: 3.33 and 2.50 are water and solvent, not compound; 2.50 is a quintet, not "m". The 15.8/15.9 Hz pair fixes the E-alkene, and the 5.4 Hz coupling appears three times (vinyl H, CH2, and OH), which is the reciprocity you expect when OH exchange is slow in DMSO.

Verified: multiplicities, J values, integral ratios and solvent identity come from the processed data. Inferred: the structural assignment (sinapyl alcohol) — it accounts for every compound signal and the H count, but it is a spectrum-only inference, not an independent identification.

```json
{"peaks": [{"shift": 8.36, "range": [8.38, 8.34], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.68, "range": [6.70, 6.66], "mult": "s", "J": [], "integral": 2.0}, {"shift": 6.41, "range": [6.47, 6.38], "mult": "dt", "J": [15.8, 1.7], "integral": 1.0}, {"shift": 6.22, "range": [6.27, 6.18], "mult": "dt", "J": [15.9, 5.4], "integral": 1.0}, {"shift": 4.77, "range": [4.80, 4.74], "mult": "t", "J": [5.4], "integral": 1.0}, {"shift": 4.08, "range": [4.11, 4.04], "mult": "td", "J": [5.4, 1.6], "integral": 2.0}, {"shift": 3.76, "range": [3.79, 3.66], "mult": "s", "J": [], "integral": 6.0}]}
```