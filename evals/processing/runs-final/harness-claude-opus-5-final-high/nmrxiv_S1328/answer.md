**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213144/spectrum.png` (Mnova document alongside it).

Processing: Advised Processing (apodisation/FT/zero-fill), automatic phase (ph0 2.1, ph1 0.1), full-auto Whittaker baseline, 400 MHz.

Two referencing points you should know about, because the first pass was wrong:

- The Bruker header says CDCl3, but there is no 7.26 line. The spectrum has a 1.8 Hz pentet at 2.51 (residual (CD3)(CHD2)SO) and a broad line at 3.32 (H2O in DMSO) — the solvent is **DMSO-d6**. The first pass had mis-referenced by +0.46 ppm by forcing an aromatic line to 7.26.
- There is a sharp TMS singlet (S/N 1113). The axis is referenced on TMS = 0.000, and the DMSO residual lands at 2.508, so the two references agree to 0.008 ppm.

Four compound singlets, 1:3:3:3, in a 10 H molecule — this is caffeine in DMSO-d6 (H-8 7.99; N7-CH3 3.87; N3-CH3 3.39; N1-CH3 3.20).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.99 | 8.02–7.95 | s | – | 1.00 | H-8 |
| 3.87 | 3.91–3.82 | s | – | 3.00 | N7-CH3 |
| 3.39 | 3.44–3.34 | s | – | 3.00 | N3-CH3 |
| 3.20 | 3.24–3.15 | s | – | 3.00 | N1-CH3 |

Removed from the compound list: 3.32 (H2O), 2.51 (quintet, J = 1.8 Hz, DMSO-d6 residual), 0.00 (TMS). Mnova labelled 7.99 an "m"; it is a narrow singlet (only the long-range 4J to N-CH3 broadens it), so I have written it as s. Integrals were renormalised over the four compound lines only (Mnova had spread 10 H across the solvent lines too); the raw ratio was 0.98 : 3.00 : 3.02 : 3.00.

```json
{"peaks": [{"shift": 7.99, "range": [7.95, 8.02], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.87, "range": [3.82, 3.91], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.39, "range": [3.34, 3.44], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.20, "range": [3.15, 3.24], "mult": "s", "J": [], "integral": 3.0}]}
```