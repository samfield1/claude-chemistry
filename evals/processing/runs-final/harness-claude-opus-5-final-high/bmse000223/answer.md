## Processing

One pass through MestReNova (Advised Processing → autophase → full‑auto Whittaker baseline → solvent reference), then GSD peak picking and automatic multiplets:

- 16384 complex points, SW 4807.7 Hz, SFO1 400.1319 MHz → **1H, 400 MHz, D2O**
- autophase ph0 −0.7, ph1 +0.2; baseline auto (Whittaker)
- Referencing: the header solvent (D2O) is confirmed by the strong HDO line at 4.83. HDO drifts with temperature, so the axis is set on the sharp singlet at 0.000 ppm (S/N 48, no accompanying CH2 multiplets at 0.6/1.8/2.9 → **TSP** rather than DSS).

Spectra:
- full spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190527/spectrum.png`
- same data with expansions of the two multiplets (so you can see the line structure): `./spectrum_annotated.png`
- Mnova document for hand touch‑up: `.../1H-mnova-190527/processed.mnova`

Only four signals rise above 8σ noise across −0.5 to 14 ppm: 8.06, 6.68, 4.83 (HDO), 0.00 (TSP). No aliphatic compound resonances at all.

## Peak table

Mnova labelled both compound signals "m" with no J, so I measured the line positions. Each half is a strong doublet, N = 9.3 Hz (8.0588→8.0355 ppm = 9.32 Hz; 6.6894→6.6661 ppm = 9.32 Hz), with weaker satellite lines at 2.1–4.7 Hz offsets — the second‑order fine structure of an **AA′BB′** pair, not a true first‑order dd. Δν/J ≈ 59, so the apparent 9.3 Hz is J(ortho) + J(para).

| δ (ppm) | range (ppm) | multiplicity | J (Hz) | integral (rel.) | assignment |
|---|---|---|---|---|---|
| 8.06 | 8.11–8.00 | d (AA′BB′, A half) | 9.3 | 1.00 (2H) | para‑disubst. ring CH |
| 6.68 | 6.73–6.64 | d (AA′BB′, B half) | 9.3 | 0.99 (2H) | para‑disubst. ring CH |
| 4.83 | 4.90–4.75 | s (br) | – | 7.6 | HDO, solvent — not compound |
| 0.00 | 0.05–−0.05 | s | – | 0.04 | TSP reference — not compound |

Verified: integral ratio of the two aromatic multiplets is 0.987 : 1.000 (trapezoidal integration of the baseline‑corrected real spectrum), i.e. clean 1:1.

Inferred, not verified: a single para‑disubstituted benzene with one strongly deshielding and one strongly shielding substituent (Δδ 1.38 ppm, e.g. a 4‑nitroaniline/4‑nitrophenolate type ring). Two 2H sets is the natural reading of a 1:1 AA′BB′ pattern, so the integrals are scaled to 2H + 2H; if you give me the structure I will rescale to the real H count. I did not confirm the compound identity — nothing in the spectrum fixes the substituents, and there are no exchangeable NH/OH signals in D2O.

```json
{"peaks": [{"shift": 8.06, "range": [8.00, 8.11], "mult": "d", "J": [9.3], "integral": 2.0}, {"shift": 6.68, "range": [6.64, 6.73], "mult": "d", "J": [9.3], "integral": 2.0}]}
```