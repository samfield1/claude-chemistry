Processed in MestReNova: FT with Advised Processing, automatic phase (ph0 −1.1, ph1 +0.5), full-auto Whittaker baseline, referenced on the acetone-d6 residual (2.067 → 2.050 ppm). 500 MHz, acetone-d6.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171224/spectrum.png`
(Mnova doc: `.../processed.mnova`)

Non-compound signals I removed from the list: 2.05 (acetone-d6 CHD2), 2.48 and 8.53/8.06 (trace impurities, <0.03 H), −0.00 (TMS/grease).

Compound peaks, integrals normalised so each aromatic CH = 1H:

| shift (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.38 | 10.44–10.31 | br s (exchangeable NH/OH) | – | 0.4 |
| 8.11 | 8.15–8.09 | d | 7.8 | 1.0 |
| 7.51 | 7.54–7.48 | m | – | 1.0 |
| 7.38 | 7.43–7.34 | m | – | 1.0 |
| 7.17 | 7.22–7.13 | m | – | 1.0 |
| 2.96 | 2.99–2.91 | m (≈s, 2H) | – | 1.9 |

Caveats: the 10.38 signal integrates low (≈0.4 H), as expected for a partially exchanged NH/OH in acetone-d6. The three multiplets at 7.17–7.51 are an overlapped aromatic set; I did not deconvolute individual J values from them, and the 2.96 envelope is resolved only as a 2H multiplet.

```json
{"peaks": [{"shift": 10.38, "range": [10.31, 10.44], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 8.11, "range": [8.09, 8.15], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.51, "range": [7.48, 7.54], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.38, "range": [7.34, 7.43], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.17, "range": [7.13, 7.22], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.96, "range": [2.91, 2.99], "mult": "m", "J": [], "integral": 1.9}]}
```