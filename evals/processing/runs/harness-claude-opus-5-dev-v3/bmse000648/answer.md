**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163416/spectrum.png` (processed document alongside it as `processed.mnova`).

Processing: Mnova Advised Processing (FT with the acqus-driven window/zero-fill), automatic phase (ph0 −3.4°, ph1 0.3°), full-auto Whittaker baseline, then referenced on the residual solvent.

**Two corrections to what the header claimed**

- The acqus header says D2O. The spectrum shows a 1.7 Hz CHD2 quintet at 3.32 with S/N 1359 — that is CD3OD, not D2O (D2O has no CHD2 multiplet). I re-referenced that line to 3.310 ppm. The sharp singlet at 0.016 ppm (TMS) then sits 0.016 ppm off zero, i.e. the two references agree to within a linewidth; no further shift applied.
- The singlet at 4.91 ppm is HDO/exchanging OH, not a compound proton. It is excluded from the table.

**Integrals.** Mnova's auto-scaling divided by all 16 H of the structure, including 4 exchangeable OH/COOH that are not observed in CD3OD. Rescaling on the 11 observed CH protons (one unit = 1.40 raw) gives whole numbers cleanly.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | H |
|---|---------|-------------|------|--------|---|
| 1 | 7.55 | 7.59–7.51 | d | 15.9 | 1 |
| 2 | 7.04 | 7.07–7.02 | d | 2.1 | 1 |
| 3 | 6.95 | 6.99–6.92 | dd | 8.3, 2.1 | 1 |
| 4 | 6.77 | 6.81–6.73 | m (two overlapping d, ~8.1 and ~2.0) | – | 2 |
| 5 | 6.70 | 6.73–6.67 | d | 8.0 | 1 |
| 6 | 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1 |
| 7 | 6.27 | 6.31–6.22 | d | 15.9 | 1 |
| 8 | 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1 |
| 9 | 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1 |
| 10 | 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1 |

Not compound: 4.91 (s, HDO), 3.32 (p, J 1.7, CHD2OD), 0.02 (s, TMS).

**What the couplings say** (inferred, not from the file): the 15.9 Hz pair at 7.55/6.27 is a *trans* cinnamoyl double bond. Two independent 1,2,4-trisubstituted rings are present (each a d 8.0 / dd 8.2, 2.1 / d 2.1 set), i.e. two catechols. The 5.19 dd (8.3, 4.4) coupled to the diastereotopic pair at 3.10/3.01 (Jgem 14.3) is an O-acylated ArCH2–CH(O)–CO2H. That is the rosmarinic acid pattern, and BMSE000648 is consistent with it; I used that structure only to scale integrals and have not independently confirmed the entry's identity or its configuration — the spectrum carries no stereochemical information about C-8.

```json
{"peaks": [{"shift": 7.55, "range": [7.51, 7.59], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.04, "range": [7.02, 7.07], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.95, "range": [6.92, 6.99], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 6.77, "range": [6.73, 6.81], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.70, "range": [6.67, 6.73], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.61, "range": [6.58, 6.65], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 6.27, "range": [6.22, 6.31], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.19, "range": [5.15, 5.23], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0}, {"shift": 3.10, "range": [3.06, 3.15], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0}, {"shift": 3.01, "range": [2.96, 3.06], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}]}
```