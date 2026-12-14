## Processing

One pass in MestReNova on `./bmse000735/1H`: Advised Processing (window + FT), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, then reference. Header solvent CD₃OD is confirmed by the residual peaks (CHD₂OD quintet at 3.33, HDO at ~4.90). A sharp singlet with S/N 4910 sits at 0.005 ppm — that is TMS, not grease, so the axis was set on it (−0.005 ppm shift); the CD₃OD line lands at 3.310 as it should, so the two references agree.

Peak picking, classification and multiplet analysis: Mnova GSD, automatic.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184642/spectrum.png` (processed document `processed.mnova` in the same folder).

## Peak table

No structure was given, so Mnova's integrals are relative. I scaled them to the two 3H methyl singlets (factor 1.145), which makes every other integral land within 0.05 of a whole number — a good internal consistency check. Total = 29 H (exchangeable OH/NH are not observed in CD₃OD).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.91 | 5.93–5.88 | m (br, fine coupling ~1.9) | — | 1 |
| 4.98 | 5.02–4.94 | dd | 18.4, 1.8 | 1 |
| 4.05 | 4.09–4.01 | m (app quint, ~2.8) | — | 1 |
| 3.39 | 3.43–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | — | 1 |
| 1.94 | 2.04–1.84 | m | — | 4 |
| 1.76 | 1.84–1.68 | m | — | 4 |
| 1.63 | 1.68–1.56 | m | — | 3 |
| 1.51 | 1.56–1.43 | m | — | 3 |
| 1.29 | 1.40–1.19 | m | — | 4 |
| 0.97 | 1.03–0.93 | s | — | 3 |
| 0.78 | 0.84–0.74 | s | — | 3 |

Not compound: 4.90 (HDO), 3.33 (CHD₂OD, quintet), 0.00 (TMS).

Things I changed from the automated output and why:
- 1.63 and 1.51: Mnova printed "ddt 6.3, 7.9, 12.1" and "qt 3.2, 5.7". At 3H each in a crowded envelope these are overlapped methylene multiplets; the fitted J values are not reportable. Relabelled m.
- 0.97 and 0.78 are genuine 3H singlets (quaternary methyls); keep as s.
- The 5.91/4.98 pair: the 18.4 Hz coupling at 4.98 has no partner inside its own multiplet, and the second half of that pattern would fall under the HDO peak at 4.90. This is most simply a terminal vinyl (CH= at 5.91, =CH₂ at 4.98/≈4.93), with the ~1.8 Hz being the geminal coupling and the 5.91 multiplet fit poorly because of overlap. Treat 5.91's "d, 1.9" as unreliable, and note that any =CH proton near 4.90 is partly obscured by residual water — integrals in that window carry maybe ±0.2 H.
- 3.39 (dd, 11.9, 4.2) is an axial carbinol CH; it sits on the rising edge of the CD₃OD peak, which is the other place where the integral is soft.

Verified: referencing, phase, baseline, multiplet fits, integral self-consistency. Not verified: the identity of the compound (none supplied), hence the vinyl assignment above is inference from the J pattern, not an assignment.

```json
{"peaks": [{"shift": 5.91, "range": [5.88, 5.93], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.98, "range": [4.94, 5.02], "mult": "dd", "J": [18.4, 1.8], "integral": 1.0}, {"shift": 4.05, "range": [4.01, 4.09], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.39, "range": [3.36, 3.43], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.15, "range": [2.08, 2.21], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.94, "range": [1.84, 2.04], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.76, "range": [1.68, 1.84], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.63, "range": [1.56, 1.68], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.51, "range": [1.43, 1.56], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.29, "range": [1.19, 1.40], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.97, "range": [0.93, 1.03], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.78, "range": [0.74, 0.84], "mult": "s", "J": [], "integral": 3.0}]}
```