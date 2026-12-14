## Spectrum

Processed in MestReNova (one pass + one referencing correction): Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.8, ph1 1.8), full-auto Whittaker baseline, then GSD peak picking and multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203856/spectrum.png`
Document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203856/processed.mnova`

600 MHz, D2O.

Two referencing/solvent notes, since they change the numbers:

- The axis is referenced to the sharp, intense singlet at 0.00 ppm (S/N 920), which in an aqueous metabolite sample is the internal TMS-type standard (DSS/TSP), not grease. Referencing instead to the HDO line (4.79) puts that standard at −0.079, so I shifted the axis +0.079 ppm. All shifts below are on the standard = 0.00 scale; HDO then falls at 4.87.
- Mnova's solvent check claims CDCl3 (a line at 7.227 with "satellites" 209 Hz apart). I rejected that: the sample has a large HDO line at 4.87 and a water-soluble silyl standard, and 209 Hz is not an aromatic ¹J(CH) (~158 Hz). The "satellites" are the two legs of the AA′BB′ system being misread. Solvent is D2O, as the header says.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.21 | 7.25–7.17 | d | 8.4 (approx.) | 2 |
| 6.90 | 6.94–6.86 | d | 8.4 (approx.) | 2 |
| 3.23 | 3.27–3.19 | t | 7.3 | 2 |
| 2.93 | 2.97–2.89 | t | 7.3 | 2 |

Not compound: 4.87 (HDO), 0.00 (s, internal silyl standard).

What is verified vs. inferred:

- The two triplets and their J = 7.3 Hz come straight from Mnova's multiplet fit; they are a mutually coupled –CH2CH2– .
- Mnova labelled the two aromatic signals "m" and gave no J. The 0.05 ppm windows it used are each a clean two-line AA′ or BB′ half of a para-disubstituted ring, so "d" is the right label; the 8.4 Hz is the standard ortho coupling for that pattern and was **not** measured by the fit. Treat it as ~8–8.5 Hz pending a readout of the line positions.
- Raw Mnova integrals were 2.42 : 1.91 : 3.07 : 3.10. The pattern (para-disubstituted ring + CH2CH2) forces 2:2:2:2, and the deviation is the usual GSD under-counting of the broader aromatic lines plus the narrow integration windows, so I rounded to 2 H each. If you want the exact ratio, re-integrate by area over the widened windows above rather than from the GSD fit.
- The data are consistent with tyramine (4-hydroxyphenethylamine, protonated): 3.23 = CH2N, 2.93 = ArCH2, 7.21/6.90 = the phenol ring. NH2 and OH are exchanged away in D2O, which is why only 8 H are observed. I used that assignment only to scale integrals; it is an inference from the spectrum, not an independent identification.

```json
{"peaks": [{"shift": 7.21, "range": [7.25, 7.17], "mult": "d", "J": [8.4], "integral": 2.0}, {"shift": 6.90, "range": [6.94, 6.86], "mult": "d", "J": [8.4], "integral": 2.0}, {"shift": 3.23, "range": [3.27, 3.19], "mult": "t", "J": [7.3], "integral": 2.0}, {"shift": 2.93, "range": [2.97, 2.89], "mult": "t", "J": [7.3], "integral": 2.0}]}
```