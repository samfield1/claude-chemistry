## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −0.5, ph1 +0.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz, D2O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190403/spectrum.png`
Mnova document (if you want to touch it up by hand): `.../1H-mnova-190403/processed.mnova`

**Two referencing/solvent decisions I made, so you can disagree:**

- The sample is D2O with a sharp singlet at 0.000 (S/N 95) = DSS/TSP. HDO drifts with temperature, so the axis is set on the internal standard, not on HDO (+0.025 ppm relative to the HDO-based reference). HDO sits at 4.79 and is excluded from the table.
- The tool flagged "CDCl3 at 7.194 with 13C satellites". I rejected that: CHCl3 in CDCl3 appears at 7.26, there is no reason for chloroform in a D2O/DSS metabolite sample, and that line is the downfield half of an AA′BB′ aromatic pattern whose outer components were misread as satellites. Solvent kept as D2O.
- Integrals scaled to 8 H, not 10: the pattern is four 2H environments, and the two OH protons of the structure below exchange with D2O.

The four signals (2H each at 7.18/6.86, mutually coupled aromatic pair; triplets at 3.78 and 2.77 with a common J = 6.7 Hz) are a para-substituted phenol with an ArCH2CH2O chain — i.e. tyrosol.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Assignment |
|---|---|---|---|---|---|
| 7.18 | 7.22–7.13 | d (AA′BB′) | ~8.5 | 2.0 | ArH ortho to CH2 |
| 6.86 | 6.90–6.82 | d (AA′BB′) | ~8.5 | 2.0 | ArH ortho to OH |
| 3.78 | 3.82–3.74 | t | 6.7 | 2.0 | CH2OH |
| 2.77 | 2.81–2.73 | t | 6.7 | 2.0 | ArCH2 |

Verified from the data: the shifts, ranges, integral ratios, and the 6.7 Hz triplet couplings (Mnova's fit). Inferred, not measured: the ~8.5 Hz aromatic ortho coupling — Mnova fit both aromatic signals as unresolved "m" (slightly second-order AA′BB′) and returned no J, and 8.5 Hz is the standard value for this pattern. If you need that number quantitatively, read it off the processed document.

Not present: no exchangeable OH signals (D2O), no impurity lines above the baseline noise other than HDO at 4.79.

```json
{"peaks": [{"shift": 7.18, "range": [7.13, 7.22], "mult": "d", "J": [8.5], "integral": 2.0}, {"shift": 6.86, "range": [6.82, 6.90], "mult": "d", "J": [8.5], "integral": 2.0}, {"shift": 3.78, "range": [3.74, 3.82], "mult": "t", "J": [6.7], "integral": 2.0}, {"shift": 2.77, "range": [2.73, 2.81], "mult": "t", "J": [6.7], "integral": 2.0}]}
```