## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.2, ph1 1.9), full-auto Whittaker baseline, referenced on the TMS singlet (S/N 9150) at 0.000 ppm — the DMSO residual then falls at 2.507, consistent with the header solvent DMSO-d6, 500 MHz.

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184150/spectrum.png)

## Peak table (touched up)

Integrals scaled so each methyl = 3H.

| δ (ppm) | range | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 11.05 | 11.11–10.98 | br s (exchangeable, NH/OH) | – | 0.5 |
| 7.98 | 8.02–7.94 | m (AA′BB′-type, app d) | ~7.5, 1.4 | 2 |
| 7.81 | 7.87–7.75 | m (AA′BB′-type) | ~7.4, 1.4 | 2 |
| 5.12 | 5.16–5.09 | tq | 7.2, 1.4 | 1 |
| 3.16 | 3.24–3.12 | d | 7.2 | 2 |
| 1.72 | 1.75–1.70 | s (fine d, allylic) | 1.3 | 3 |
| 1.63 | 1.68–1.61 | s (fine d, allylic) | 1.5 | 3 |

Not compound: 2.51 (DMSO-d6 residual, quintet), 0.00 (TMS).

Notes: the 7.98/7.81 pair is a para-type aromatic AA′BB′, not the literal ddd/dtd Mnova printed (the 10.3 and 24.7 Hz "couplings" are artefacts of overlapping lines). The 5.12/3.16/1.72/1.63 set is a prenyl (3-methylbut-2-enyl) group: CH2–CH=C(CH3)2. The 11.05 signal integrates low because of exchange, so treat it as 1H.

```json
{"peaks": [{"shift": 11.05, "range": [10.98, 11.11], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.98, "range": [7.94, 8.02], "mult": "m", "J": [7.5, 1.4], "integral": 2.0}, {"shift": 7.81, "range": [7.75, 7.87], "mult": "m", "J": [7.4, 1.4], "integral": 2.0}, {"shift": 5.12, "range": [5.09, 5.16], "mult": "tq", "J": [7.2, 1.4], "integral": 1.0}, {"shift": 3.16, "range": [3.12, 3.24], "mult": "d", "J": [7.2], "integral": 2.0}, {"shift": 1.72, "range": [1.70, 1.75], "mult": "s", "J": [1.3], "integral": 3.0}, {"shift": 1.63, "range": [1.61, 1.68], "mult": "s", "J": [1.5], "integral": 3.0}]}
```