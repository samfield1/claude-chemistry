**Spectrum** (500 MHz, acetone‑d6, TMS‑referenced): /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183751/spectrum.png

Processing: Advised Processing (FT + window), autophase (ph0 −1.1, ph1 0.5), full‑auto Whittaker baseline, referenced on the TMS singlet at 0.00 ppm (acetone residual then falls at 2.05). Peak picking/multiplets by GSD.

Peaks (integrals normalized so each aromatic CH = 1H; structure not given, so absolute H counts are unscaled):

| shift (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.38 | 10.44–10.31 | br s (exchangeable, NH/OH) | – | 0.4 |
| 8.11 | 8.15–8.09 | d | 7.8 | 1.0 |
| 7.51 | 7.54–7.48 | m (≈d, 8) | ~8 | 1.0 |
| 7.38 | 7.43–7.34 | m (≈t) | ~7.5 | 1.0 |
| 7.17 | 7.22–7.13 | m (≈t) | ~7.5 | 1.0 |
| 2.96 | 2.99–2.91 | s | – | 1.9 |

Not compound peaks: 2.05 (acetone‑d6, CHD2 quintet region), 2.48 and 8.53/8.06 (trace impurities, <0.03), −0.00 (TMS).

Caveats: the 10.38 signal is broad and exchange‑attenuated, so its integral is unreliable. The 2.96 singlet is 1.9× an aromatic CH — consistent with 2H (CH2) if the aromatics are 1H each, or 6H (NMe2) if the aromatic signals are 3H each; give me the structure and I will rescale.

```json
{"peaks": [{"shift": 10.38, "range": [10.44, 10.31], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 8.11, "range": [8.15, 8.09], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.51, "range": [7.54, 7.48], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 7.38, "range": [7.43, 7.34], "mult": "t", "J": [7.5], "integral": 1.0}, {"shift": 7.17, "range": [7.22, 7.13], "mult": "t", "J": [7.5], "integral": 1.0}, {"shift": 2.96, "range": [2.99, 2.91], "mult": "s", "J": [], "integral": 1.9}]}
```