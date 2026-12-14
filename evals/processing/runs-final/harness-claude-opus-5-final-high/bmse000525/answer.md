## Processing

One pass through MestReNova: Advised Processing (FT with the acquisition's apodisation/zero-fill), automatic phase (ph0 −1.5, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz.

Two things in the checks needed a decision:

- **The header solvent is wrong.** `acqus` says D2O, but the spectrum has a singlet at 7.304 ppm carrying 13C satellites at ±104.5 Hz (¹J = 209 Hz) — that is residual CHCl₃, not HDO. I re-ran with `solvent='CDCl3'`, which referenced that line to 7.260 ppm. The axis below is on that reference.
- **The sharp line near 0 ppm is not TMS.** On the satellite-confirmed CDCl₃ reference it sits at −0.011 ppm, i.e. the solvent reference is self-consistent and the 0 ppm line is 0.08 ppm off from where silicone grease would be. S/N 1530 with no other grease envelope; I left the reference on CDCl₃ and treated the line as an additive/TMS-like impurity rather than re-referencing to it.

Spectrum (processed, phased, baseline-corrected): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194212/spectrum.png`
Mnova document: `.../1H-mnova-194212/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I normalised the 0.95 ppm signal to 3.00 H, since it is a clean triplet-like methyl and the only sensible internal anchor; on that scale the total compound integral is ~20.8 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|
| 5.46 | 5.51–5.39 | dtt | 10.6, 7.3, 1.6 | 0.88 (1H) |
| 5.25 | 5.35–5.19 | dtt | 10.8, 7.5, 1.7 | 0.96 (1H) |
| 2.76 | 2.82–2.69 | m | – | 1.29 (1H) |
| 2.33 | 2.51–2.22 | m | – | 8.21 |
| 2.07 | 2.20–1.95 | m | – | 3.84 |
| 1.90 | 1.95–1.84 | m (app qt) | 10.5, 4.7 | 1.21 (1H) |
| 1.52 | 1.59–1.40 | m | 17.0, 11.3, 5.7 | 1.39 (1H) |
| 0.95 | 1.02–0.89 | t | 7.5 | 3.00 (3H) |

Changes I made to the automated output:

- Merged Mnova's 2.474 shoulder (0.10) into the 2.22–2.51 multiplet; it is the upfield edge of the same envelope, not a separate spin system.
- Relabelled 1.90 and 1.52: Mnova's "qt" and "tdt" are fits to overlapped diastereotopic ring/chain CH₂ protons. The 17.0 Hz in the 1.52 multiplet is a geminal coupling, so "tdt" is not a real multiplicity — a chemist would write m and quote the resolved J's.
- 0.95 is written as a triplet (J ≈ 7.5, the CH₃ of an ethyl adjacent to a cis-alkene); Mnova called the 1.02–0.89 block "m" because of overlap on its upfield side.
- Removed as non-compound: 7.260 (residual CHCl₃), 1.243 (0.20, aliphatic/grease), 0.866 (0.13, alkane impurity), −0.011 (0.07, TMS/grease-type additive).

Two caveats on the numbers, not hedges on the whole spectrum:

- The 2.5–1.84 region is one continuous envelope. The split of intensity between the 8.21 and 3.84 blocks is soft by roughly ±1 H; the region boundaries, not the peaks, set it.
- The 1.59–1.40 integral may carry a little residual H₂O (1.56 in CDCl₃) on top of the 1H multiplet.

The pattern itself (one cis-disubstituted alkene as two dtt's with ³J ≈ 10.7 Hz, a bis-allylic-type 1H at 2.76, a large 2.2–2.5 envelope, allylic 2H at 2.07, and a CH₃CH₂–CH= triplet at 0.95) is consistent with a *cis*-pent-2-enyl chain on a saturated carbocycle. I did not try to pin the structure down — that would need the 13C or the BMRB entry metadata, and I will not assert an identity from the proton spectrum alone.

```json
{"peaks": [{"shift": 5.46, "range": [5.39, 5.51], "mult": "dtt", "J": [10.6, 7.3, 1.6], "integral": 0.88}, {"shift": 5.25, "range": [5.19, 5.35], "mult": "dtt", "J": [10.8, 7.5, 1.7], "integral": 0.96}, {"shift": 2.76, "range": [2.69, 2.82], "mult": "m", "J": [], "integral": 1.29}, {"shift": 2.33, "range": [2.22, 2.51], "mult": "m", "J": [], "integral": 8.21}, {"shift": 2.07, "range": [1.95, 2.20], "mult": "m", "J": [], "integral": 3.84}, {"shift": 1.90, "range": [1.84, 1.95], "mult": "m", "J": [10.5, 4.7], "integral": 1.21}, {"shift": 1.52, "range": [1.40, 1.59], "mult": "m", "J": [17.0, 11.3, 5.7], "integral": 1.39}, {"shift": 0.95, "range": [0.89, 1.02], "mult": "t", "J": [7.5], "integral": 3.00}]}
```