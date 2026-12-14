## Processing

One `nmr_process` run did it: Advised Processing → FT, automatic phase (ph0 −4.8°, ph1 +2.8°), full-auto Whittaker baseline, then referenced on the sharp TMS singlet (S/N 24000) at 0.000 ppm. The solvent-based reference and the TMS reference agreed to 0.008 ppm, so the axis is solid.

Spectrum (500 MHz, CDCl₃):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211337/spectrum.png`
Mnova document (to touch up by hand): `.../processed.mnova`

Note on the solvent: the header says CDCl₃ and the ¹³C satellites of residual CHCl₃ were not resolved, so that line is unverified — but the rest of the spectrum is consistent with CDCl₃ (H₂O at 1.59, TMS at 0.00, no DMSO quintet at 2.50).

## Peak table

No structure was given, so integrals are relative; I set the clean dd at 7.80 ppm = 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 12.11 | 12.15–12.09 | s | – | 0.83 |
| 11.99 | 12.03–11.97 | s | – | 0.84 |
| 7.80 | 7.84–7.76 | dd | 7.6, 1.1 | 1.00 |
| 7.65 | 7.71–7.60 | m (2 overlapping signals) | – | 2.06 |
| 7.28 | 7.32–7.24 | m | – | 1.24 |
| 7.08 | 7.10–7.06 | m (probably td) | ≈7.5, 1 | 0.93 |
| 2.46 | 2.49–2.37 | s | – | 3.88 |

Not compound lines, removed from the table: 1.59 (H₂O in CDCl₃, 0.32), 1.25 (aliphatic grease/hydrocarbon, 0.63), 0.00 (TMS, reference).

Three things worth your eye:

- **7.28 is contaminated.** Residual CHCl₃ sits in that window, which is why the integral comes out at 1.24 rather than 1.00 and why Mnova's fitted J pair (1.7, 9.1 Hz) is not physically sensible for a benzene ring. Treat it as 1 H plus solvent; re-integrate by hand on the deconvoluted line if you need the J.
- **The two sharp singlets at 12.11 and 11.99** are 1:1 and each ≈0.8 H against the aromatic unit. Exchangeable protons routinely integrate low, but a 1:1 pair at this shift is equally consistent with two chelated species (two components, or two rotamers) rather than one molecule carrying two different acidic protons.
- **2.46 integrates to ~3.9 H, not 3.0**, over a 0.12 ppm window labelled a singlet. That is most likely an ArCH₃ with a second, nearly coincident methyl singlet underneath (consistent with the two-component reading above). Expanding that region will tell you whether it is one line or two.

```json
{"peaks": [{"shift": 12.11, "range": [12.15, 12.09], "mult": "s", "J": [], "integral": 0.83}, {"shift": 11.99, "range": [12.03, 11.97], "mult": "s", "J": [], "integral": 0.84}, {"shift": 7.80, "range": [7.84, 7.76], "mult": "dd", "J": [7.6, 1.1], "integral": 1.0}, {"shift": 7.65, "range": [7.71, 7.60], "mult": "m", "J": [], "integral": 2.06}, {"shift": 7.28, "range": [7.32, 7.24], "mult": "m", "J": [], "integral": 1.24}, {"shift": 7.08, "range": [7.10, 7.06], "mult": "m", "J": [], "integral": 0.93}, {"shift": 2.46, "range": [2.49, 2.37], "mult": "s", "J": [], "integral": 3.88}]}
```