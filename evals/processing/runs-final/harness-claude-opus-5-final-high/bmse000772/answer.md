## Processing

One pass in MestReNova: Advised Processing (apodization, FT, zero-fill), automatic phase (ph0 1.4°, ph1 2.2°), full-auto Whittaker baseline, then referencing on the residual solvent line (3.309 → 3.310 ppm, CD₃OD). GSD peak picking + automatic multiplet analysis. Spectrum: 500 MHz, CD₃OD.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202827/spectrum.png`
Processed document: `.../1H-mnova-202827/processed.mnova`

Checks: the header solvent (methanol-d₄) agrees with what the spectrum shows — residual CHD₂OD at 3.31 and HDO at 4.95. No TMS line, so the solvent reference stands.

## Peak table

Only three signals belong to the compound; the other two are solvent and water. Integrals are relative (Mnova normalisation) scaled so the three compound signals sum to 4 H, which is what their 0.88 : 0.90 : 1.76 ratio asks for.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.65 | 7.72–7.62 | dd | 8.0, 1.7 | 1.0 |
| 7.37 | 7.42–7.33 | m (ddd, J not resolved by the fit) | — | 1.0 |
| 6.89 | 6.96–6.84 | m (2 coincident ArH) | — | 2.0 |
| 4.95 | 4.97–4.92 | br s | — | HDO, not compound |
| 3.31 | 3.34–3.29 | quint | ~1.7 (CHD₂) | CD₃OD residual, not compound |

Notes, separating measurement from inference:

- Verified from the data: four aromatic H in a 1:1:2 pattern, no aliphatic compound signals anywhere; the 7.65 line carries one ortho (8.0 Hz) and one meta (1.7 Hz) coupling.
- Inferred, not established: that pattern is the signature of a 1,2-disubstituted benzene with an ortho-oxygen substituent — salicylic acid / salicylate fits (lit. CD₃OD: 7.85 dd, 7.46 ddd, 6.90 m 2H; the observed 0.2 ppm upfield offset is what partial ionisation does). I did not confirm the identity; there is no ¹³C or mass data here, and the exchangeable OH/CO₂H protons are invisible in CD₃OD.
- The 7.37 multiplet is almost certainly a ddd (expected ≈ 8.4, 7.2, 1.7 Hz for H4 of such a ring), but Mnova's fit did not return resolved J values, so I am not printing numbers I did not measure.

```json
{"peaks": [{"shift": 7.65, "range": [7.62, 7.72], "mult": "dd", "J": [8.0, 1.7], "integral": 1.0}, {"shift": 7.37, "range": [7.33, 7.42], "mult": "m", "J": [], "integral": 1.0}, {"shift": 6.89, "range": [6.84, 6.96], "mult": "m", "J": [], "integral": 2.0}]}
```