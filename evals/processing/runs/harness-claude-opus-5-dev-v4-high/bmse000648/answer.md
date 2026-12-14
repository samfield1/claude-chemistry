**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171857/spectrum.png` (Mnova document alongside it, if you want to touch up by hand).

Processing: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −3.4, ph1 +0.3), full-auto Whittaker baseline, then referencing.

Two things I changed from the automated first pass, both worth knowing:

- **The acquisition header is wrong about the solvent.** It says D2O, but the residual peak at 3.31 is a quintet with J = 1.7 Hz — the CHD2 signature of CD3OD, not HDO (a singlet). I re-referenced on CD3OD = 3.31 ppm. The sharp line at 0.018 ppm in the first pass was TMS, and it lands at 0.000 after the methanol referencing, so the two references agree to 18 ppb; no further correction needed.
- **Integral scaling is to 11 H, not 16.** The molecule has 16 H, but the 4 phenol OH and the CO2H exchange with CD3OD and appear as the broad HDO/OH line at 4.91. I scaled the observed protons to 11.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 7.55 | 7.60–7.51 | d | 15.9 | 1H | caffeoyl =CH–Ar (H-7) |
| 7.04 | 7.07–7.01 | d | 2.1 | 1H | caffeoyl H-2 |
| 6.95 | 6.99–6.91 | dd | 8.3, 2.1 | 1H | caffeoyl H-6 |
| 6.77 | 6.81–6.73 | m (overlapping d, 8.2 + d, ~2) | — | 2H | caffeoyl H-5 + ring-B H-2′ |
| 6.70 | 6.73–6.66 | d | 8.0 | 1H | ring-B H-5′ |
| 6.61 | 6.65–6.58 | dd | 8.1, 2.1 | 1H | ring-B H-6′ |
| 6.27 | 6.31–6.22 | d | 15.9 | 1H | caffeoyl =CH–CO (H-8) |
| 5.19 | 5.23–5.15 | dd | 8.3, 4.4 | 1H | OCH (H-8′) |
| 3.10 | 3.15–3.06 | dd | 14.3, 4.4 | 1H | CH2, H-7′a |
| 3.01 | 3.06–2.96 | dd | 14.3, 8.3 | 1H | CH2, H-7′b |

Not compound peaks, excluded from the table: 4.91 (br, HDO + exchanged OH/CO2H), 3.31 (quintet, J 1.7, CHD2OD), 0.00 (TMS).

Notes on the table. The 15.9 Hz pair is a clean trans-cinnamate AB and reciprocates exactly. The CH2 protons are diastereotopic (the adjacent CH is a stereocentre), giving two 1H dd with a common geminal J = 14.3 Hz; each shares one vicinal J (4.4 and 8.3) with the 5.19 dd, so that three-spin system closes. The 6.77 multiplet is a genuine overlap of two different rings' protons — I report it as 2H rather than inventing two separate entries, since the 8.2 Hz doublet and the meta doublet are not resolved at 400 MHz here.

```json
{"peaks": [{"shift": 7.55, "range": [7.51, 7.60], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.04, "range": [7.01, 7.07], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.95, "range": [6.91, 6.99], "mult": "dd", "J": [8.3, 2.1], "integral": 1.0}, {"shift": 6.77, "range": [6.73, 6.81], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.70, "range": [6.66, 6.73], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.61, "range": [6.58, 6.65], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 6.27, "range": [6.22, 6.31], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.19, "range": [5.15, 5.23], "mult": "dd", "J": [8.3, 4.4], "integral": 1.0}, {"shift": 3.10, "range": [3.06, 3.15], "mult": "dd", "J": [14.3, 4.4], "integral": 1.0}, {"shift": 3.01, "range": [2.96, 3.06], "mult": "dd", "J": [14.3, 8.3], "integral": 1.0}]}
```