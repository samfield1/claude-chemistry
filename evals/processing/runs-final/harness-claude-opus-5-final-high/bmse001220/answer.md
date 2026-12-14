## Processing

One pass in MestReNova was enough: Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 1.4°, ph1 3.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Referencing checks all agree, so I left the axis alone:
- Residual CHCl₃ at 7.260 ppm, confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) → solvent is CDCl₃, header is right.
- TMS present at −0.001 ppm (S/N 31787), i.e. the solvent reference and the internal standard land on the same scale.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210918/spectrum.png`
Processed document (open to inspect/adjust by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210918/processed.mnova`

## Peak table

500 MHz, CDCl₃. Integrals are relative, normalised so that the cleanest one-proton multiplets (3.32, 3.09) come out at 1.00 — no structure was supplied, so they are not scaled to a molecular H count.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.70 | 7.77–7.63 | m | – | 0.95 |
| 7.56 | 7.63–7.54 | m | – | 0.69 |
| 7.32 | 7.37–7.27 | d | 8.5 | 0.94 |
| 6.76 | 6.86–6.71 | m | – | 1.73 |
| 4.50 | 4.56–4.45 | dq | 10.0, 6.2 | 0.59 |
| 3.83 | 3.89–3.81 | s | – | 2.90 |
| 3.75 | 3.81–3.72 | s | – | 2.72 |
| 3.32 | 3.40–3.28 | dt | 11.6, 2.6 | 0.98 |
| 3.09 | 3.17–3.05 | dd | 12.3, 2.0 | 1.01 |
| 2.90 | 3.02–2.84 | m | – | 2.02 |
| 2.74 | 2.84–2.69 | m | – | 2.04 |
| 2.65 | 2.69–2.61 | m | – | 0.97 |
| 2.50 | 2.61–2.43 | m | – | 1.97 |
| 1.70 | 1.78–1.63 | m | – | 1.22 |
| 1.62 | 1.63–1.60 | m | – | 0.64 |
| 1.52 | 1.60–1.46 | q (app) | 12.1 | 1.14 |
| 1.40 | 1.46–1.36 | d | 6.2 | 2.93 |

Removed from the compound list: 7.26 (residual CHCl₃, 0.40) and −0.00 (TMS, 0.83).

Where I overrode Mnova's automatic labels:
- 7.70 and 7.56 were called singlets, but over 0.14 and 0.09 ppm windows (70 and 45 Hz at 500 MHz) — too wide for a singlet. They are overlapped/unresolved; reported as m.
- 1.70 was called "dd, 4.8, 10.4" on 1.22 H — that is two overlapping signals, not a dd; reported as m.
- 1.52 "q, 12.1" is the usual appearance of an axial ring proton (td/qd with three large couplings ≈ 12 Hz); kept the J but flagged it as apparent.
- J values ordered large-to-small.

Two things worth your attention before you use this as characterisation data:

1. **J reciprocity is good** where it matters: the 6.2 Hz in the 4.50 dq matches the 1.40 doublet (3H), so there is a clean CH₃–CH fragment, and the 10.0 Hz partner of that CH is a vicinal CH.
2. **The integrals are not self-consistent for one compound.** The whole-number set (3.83, 3.75, 1.40 ≈ 3H; 3.32, 3.09, 2.65 ≈ 1H; 2.90, 2.74, 2.50 ≈ 2H) sits alongside a fractional set at 7.70/7.56/4.50/1.70/1.62/1.52 (0.6–1.2 relative). That pattern — a sub-stoichiometric family of signals, including aromatic ones at 7.70/7.56/7.32 — reads as a second component at roughly 0.6–0.7 of the major species, not as one molecule. If you tell me the intended structure I can split the table into major and minor and scale each to its own H count.

```json
{"peaks": [
  {"shift": 7.70, "range": [7.77, 7.63], "mult": "m", "J": [], "integral": 0.95},
  {"shift": 7.56, "range": [7.63, 7.54], "mult": "m", "J": [], "integral": 0.69},
  {"shift": 7.32, "range": [7.37, 7.27], "mult": "d", "J": [8.5], "integral": 0.94},
  {"shift": 6.76, "range": [6.86, 6.71], "mult": "m", "J": [], "integral": 1.73},
  {"shift": 4.50, "range": [4.56, 4.45], "mult": "dq", "J": [10.0, 6.2], "integral": 0.59},
  {"shift": 3.83, "range": [3.89, 3.81], "mult": "s", "J": [], "integral": 2.90},
  {"shift": 3.75, "range": [3.81, 3.72], "mult": "s", "J": [], "integral": 2.72},
  {"shift": 3.32, "range": [3.40, 3.28], "mult": "dt", "J": [11.6, 2.6], "integral": 0.98},
  {"shift": 3.09, "range": [3.17, 3.05], "mult": "dd", "J": [12.3, 2.0], "integral": 1.01},
  {"shift": 2.90, "range": [3.02, 2.84], "mult": "m", "J": [], "integral": 2.02},
  {"shift": 2.74, "range": [2.84, 2.69], "mult": "m", "J": [], "integral": 2.04},
  {"shift": 2.65, "range": [2.69, 2.61], "mult": "m", "J": [], "integral": 0.97},
  {"shift": 2.50, "range": [2.61, 2.43], "mult": "m", "J": [], "integral": 1.97},
  {"shift": 1.70, "range": [1.78, 1.63], "mult": "m", "J": [], "integral": 1.22},
  {"shift": 1.62, "range": [1.63, 1.60], "mult": "m", "J": [], "integral": 0.64},
  {"shift": 1.52, "range": [1.60, 1.46], "mult": "q", "J": [12.1], "integral": 1.14},
  {"shift": 1.40, "range": [1.46, 1.36], "mult": "d", "J": [6.2], "integral": 2.93}
]}
```