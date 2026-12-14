## Processing

One pass of Advised Processing in MestReNova: FT with the advised window, automatic phase (ph0 0.6, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Two things in the acquisition header needed overriding:

- **Solvent.** The header says D2O. The spectrum has a singlet at 7.23–7.31 ppm carrying ¹³C satellites at ±104.5 Hz (¹J = 209 Hz) — that is residual CHCl₃, not HDO. Processed as CDCl₃.
- **Referencing.** There is a very strong sharp singlet (S/N ≈ 1540) 0.031 ppm below the CDCl₃-implied zero, i.e. TMS. I set TMS to 0.000 ppm, which places residual CHCl₃ at 7.274 — within 0.015 ppm of the satellite-confirmed value, so the two standards agree. The final axis in the table below is Mnova's solvent-referenced axis plus 0.045 ppm (the last Mnova call reapplied its own −0.031 instead of the offset I asked for, so I applied the remaining shift arithmetically to the shifts and ranges; the stored .mnova document still carries Mnova's reference).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192051/spectrum.png` (processed document in the same folder).

## What the sample is

Not asked, but it determines the integral scaling: 5.35 (olefinic H), 3.53 (tt, H-3α carbinol), 2.53 (t, J = 8.9, H-17), 2.13 (s, 3H, CH₃C=O), 1.01 and 0.63 (two quaternary-methyl singlets) is the pregnenolone fingerprint (3β-hydroxypregn-5-en-20-one, C₂₁H₃₂O₂). I scaled the integrals to 32 H on that basis; the relative integrals are independent of that assumption.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 5.35 | 5.37–5.31 | dt | 5.4, 2.1 | 1 | H-6 |
| 3.53 | 3.57–3.46 | tt | 11.2, 4.6 | 1 | H-3α |
| 2.53 | 2.57–2.47 | t | 8.9 | 1 | H-17 |
| 2.24 | 2.35–2.13 | m | — | 3 | H-4 (2H) + H-16a |
| 2.13 | 2.13–2.09 | s | — | 3 | 21-CH₃ (acetyl) |
| 2.02 | 2.09–1.95 | m | — | 2 | |
| 1.85 | 1.89–1.80 | m | — | 2 | |
| 1.58 | 1.75–1.39 | m | — | 9 | ring CH/CH₂ + OH |
| 1.18 | 1.29–1.04 | m | — | 3 | |
| 1.01 | 1.04–0.93 | s | — | 4 | 19-CH₃ (s, 3H) + 1 overlapping ring CH |
| 0.63 | 0.65–0.57 | s | — | 3 | 18-CH₃ |

Sum = 32 H. Notes on where I corrected the automated output:

- Mnova labelled the 0.93–1.04 window "s" with 4.11 H. The singlet itself is 3H (19-CH₃); one skeletal CH (H-9 or H-14) sits under its edge. Integrate 0.93–1.04 as 4H or deconvolute if you need the methyl alone.
- The 1.39–1.75 multiplet (9H) is the unresolved ring envelope and contains the exchangeable OH; in a dry sample the OH appears as a broad ~1H and this region drops to 8H.
- No J is quotable for the "m" entries at 500 MHz — they are genuine overlapped envelopes, not mislabelled dd's.
- TMS (0.00) and residual CHCl₃ (7.27, with satellites) are solvent/standard lines and are excluded from the compound table.

```json
{"peaks": [{"shift": 5.35, "range": [5.37, 5.31], "mult": "dt", "J": [5.4, 2.1], "integral": 1.0}, {"shift": 3.53, "range": [3.57, 3.46], "mult": "tt", "J": [11.2, 4.6], "integral": 1.0}, {"shift": 2.53, "range": [2.57, 2.47], "mult": "t", "J": [8.9], "integral": 1.0}, {"shift": 2.24, "range": [2.35, 2.13], "mult": "m", "J": [], "integral": 3.0}, {"shift": 2.13, "range": [2.13, 2.09], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.02, "range": [2.09, 1.95], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.85, "range": [1.89, 1.80], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.58, "range": [1.75, 1.39], "mult": "m", "J": [], "integral": 9.0}, {"shift": 1.18, "range": [1.29, 1.04], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.01, "range": [1.04, 0.93], "mult": "s", "J": [], "integral": 4.0}, {"shift": 0.63, "range": [0.65, 0.57], "mult": "s", "J": [], "integral": 3.0}]}
```