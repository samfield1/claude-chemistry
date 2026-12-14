## Processing

One pass in MestReNova on `./bmse000666/1H` (Bruker, 500 MHz, acquisition solvent = acetone): Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −1.1, ph1 +0.5), full-auto Whittaker baseline, then referencing.

Referencing: Mnova first locked the acetone-d6 residual (2.067 → 2.050). There is a sharp, very strong singlet at 0.013 ppm (S/N 926) — TMS, not grease (grease would sit at 0.13 in acetone-d6, which would require a −0.117 ppm shift and would put the solvent line in the wrong place). I applied a −0.013 ppm correction so TMS = 0.000; everything below is on that axis. The correction is cosmetic at this size but makes the aromatic shifts directly comparable to literature.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163501/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163501/processed.mnova`

## Peak table

Five signals belong to the compound; TMS (0.00), acetone-d6 (2.05) and HDO are excluded.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.36 | 10.38–10.34 | br s (exchangeable) | – | ~0.4 (nominally 1) |
| 8.10 | 8.13–8.08 | d (ddd, fine couplings unresolved) | 7.8 | 2.0 |
| 7.50 | 7.52–7.47 | d-like m | not resolved (ortho ≈ 8) | 2.0 |
| 7.37 | 7.41–7.33 | ddd (t-like) | not resolved | 2.0 |
| 7.16 | 7.20–7.12 | ddd (t-like) | not resolved | 2.0 |

Notes on what is measured and what is inferred:

- The four aromatic multiplets integrate equally (Mnova raw: 0.86 : 0.88 : 0.89 : 0.88, i.e. 1:1:1:1). Only the 8.10 signal was resolved well enough for the automatic multiplet analysis to extract a J (7.8 Hz). For the other three I am **not** quoting J values, because the automated analysis did not resolve them and a second, hand-rolled FID pass I tried (nmrglue) phased badly and gave line positions I do not trust — I discarded it rather than report numbers from it. If you want the small ortho/meta/para couplings, the fix is resolution enhancement (Gaussian/LB −0.3, GM) on the saved .mnova document, or a resolved expansion of each region.
- The 10.36 singlet integrates to only ~0.2 of one aromatic signal. That is the behaviour of a partially exchanged, broadened NH/OH, not of a CH.

Identity (inferred, not asked for but it constrains the integrals): 4 aromatic CH environments of equal intensity plus one exchangeable proton, no aliphatic signals, is the pattern of a symmetric dibenzo system — carbazole fits well (nmrshiftdb2 medians for carbazole CH: 7.35, 7.18, 7.87, 7.81, r = 4–5; NH 10.2–10.4 in acetone-d6 vs 11.8 in DMSO-d6). On that basis the aromatic integrals are 2H each (8 aromatic H total) and the 10.36 signal is the NH. I have scaled the table that way. If the sample is something else with four 1H aromatic environments, divide all integrals by two; the ratios are unaffected.

```json
{"peaks": [{"shift": 10.36, "range": [10.38, 10.34], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 8.10, "range": [8.13, 8.08], "mult": "d", "J": [7.8], "integral": 2.0}, {"shift": 7.50, "range": [7.52, 7.47], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.37, "range": [7.41, 7.33], "mult": "ddd", "J": [], "integral": 2.0}, {"shift": 7.16, "range": [7.20, 7.12], "mult": "ddd", "J": [], "integral": 2.0}]}
```