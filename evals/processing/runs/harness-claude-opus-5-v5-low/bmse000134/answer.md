**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183155/spectrum.png`

Processing: Advised Processing (FT, window, zero-fill), autophase (ph0 −0.7, ph1 +0.2), full-auto Whittaker baseline, then referenced to the sharp DSS/TSP singlet at 0.000 ppm (correct choice here — HDO drifts with temperature). The check flagging "CDCl3 at 7.251" is a misread: in a D2O/DSS sample the 7.26 line is an aromatic doublet of the analyte, not residual CHCl3, and it is part of a 1:1:1:1 set with 6.91/6.08/5.70. I kept the D2O/DSS reference.

The 4.76–4.84 "singlet" (int 21.6) is residual HDO and is excluded. 4.62 is likely an exchangeable/OH-region artifact at the HDO foot, listed but not counted.

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.26 | 7.30–7.23 | d (fine d, 0.9) | 8.5 | 1 |
| 6.91 | 6.94–6.88 | d (fine d, 0.9) | 8.8 | 1 |
| 6.08 | 6.10–6.05 | d | 1.4 | 1 |
| 5.70 | 5.72–5.67 | d | 1.1 | 1 |
| 2.37 | 2.42–2.32 | q | 7.5 | 2 |
| 1.07 | 1.11–1.02 | t | 7.4 | 3 |

Not compound: 4.82 (HDO), 0.00 (DSS/TSP), 4.62 (exchange shoulder).

```json
{"peaks": [{"shift": 7.263, "range": [7.23, 7.30], "mult": "d", "J": [8.5], "integral": 1.0}, {"shift": 6.910, "range": [6.88, 6.94], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 6.079, "range": [6.05, 6.10], "mult": "d", "J": [1.4], "integral": 1.0}, {"shift": 5.697, "range": [5.67, 5.72], "mult": "d", "J": [1.1], "integral": 1.0}, {"shift": 2.366, "range": [2.32, 2.42], "mult": "q", "J": [7.5], "integral": 2.0}, {"shift": 1.066, "range": [1.02, 1.11], "mult": "t", "J": [7.4], "integral": 3.0}]}
```