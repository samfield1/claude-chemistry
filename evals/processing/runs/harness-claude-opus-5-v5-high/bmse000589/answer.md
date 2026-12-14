## Processing

One pass in MestReNova (Advised Processing → FT with the acquisition's advised window/zero-fill, automatic phase ph0 −1.5/ph1 0.1, full-auto Whittaker baseline), then GSD peak picking and automatic multiplet analysis.

**One correction was needed:** the acqus header says D2O, but there is no HDO line at 4.79. The spectrum instead shows a 1.8 Hz quintet at 2.50 (the CHD2 of DMSO-d6) and the DMSO water line at 3.33, so I re-ran it as DMSO-d6. TMS is present and sharp; referencing on TMS (0.000) and on DMSO (2.500) agree to within 3 ppb, so the axis is solid either way.

Spectrum (500 MHz, DMSO-d6):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184306/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184306/processed.mnova`

## Peak table

Integrals are Mnova's relative values rescaled so that the two 15.9 Hz doublets (unambiguously 1H each) are 1.00; that scale factor is 1.41 units/H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.96 | 8.98–8.94 | br s | – | 0.6 |
| 7.56 | 7.60–7.53 | d | 15.9 | 1.00 |
| 7.03 | 7.05–7.01 | s | – | 2.2 (2H) |
| 6.54 | 6.57–6.50 | d | 15.9 | 1.00 |
| 3.80 | 3.82–3.77 | s | – | 6.4 (6H) |
| 3.70 | 3.73–3.68 | s | – | 2.9 (3H) |
| *3.33* | *3.35–3.31* | *s* | *–* | *1.3 (H2O)* |
| *2.50* | *2.53–2.48* | *quint* | *1.8* | *– (DMSO-d6)* |

Notes on the touch-up: Mnova called 2.50 an "m" on the second pass; it is the residual DMSO CHD2 quintet (J = 1.8 Hz) and 3.33 is water, so both are out of the compound list. The 8.96 line is better written br s than s — it is weak and broad, consistent with a partially exchanged acidic/exchangeable proton rather than a CH.

What the data say about the structure (inferred, not verified against an authentic sample): a *trans*-cinnamic acid (15.9 Hz pair at 7.56/6.54) on a symmetric ring that gives a single 2H aromatic singlet, with 6H + 3H methoxy singlets summing to 9H — i.e. (E)-3,4,5-trimethoxycinnamic acid, C12H14O5. The nmrshiftdb2 analogs for that structure (r = 4–5) put the vinyl pair at 7.64/6.47 and the ArH at 6.89, matching within 0.15 ppm. On that reading the 8.96 line is the CO2H, broadened and shifted upfield by exchange with the 1.3H of water, rather than appearing near 12.5.

```json
{"peaks": [{"shift": 8.96, "range": [8.94, 8.98], "mult": "br s", "J": [], "integral": 0.6}, {"shift": 7.56, "range": [7.53, 7.60], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.03, "range": [7.01, 7.05], "mult": "s", "J": [], "integral": 2.0}, {"shift": 6.54, "range": [6.50, 6.57], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.80, "range": [3.77, 3.82], "mult": "s", "J": [], "integral": 6.0}, {"shift": 3.70, "range": [3.68, 3.73], "mult": "s", "J": [], "integral": 3.0}]}
```