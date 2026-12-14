**Processing (one pass, nothing to touch up):** Advised Processing → autophase (ph0 −0.9, ph1 +0.1) → full-auto Whittaker baseline → solvent reference, 500 MHz, header solvent D2O.

One check to resolve: the HDO line at 4.79 is absent. No other solvent's fine structure is present, and the shape of the aliphatic/aromatic envelope is normal, so this is almost certainly **water presaturation** on a D2O sample rather than a wrong header. I left the referencing as-is (the axis is already consistent: no spurious peak near 0 other than the 0.91 line, which is a real CH₃, not TMS). Note that presaturation also means any exchangeable/near-water resonance is attenuated or bleached, so integrals in the 4–5 ppm region cannot be trusted (none were picked).

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170600/spectrum.png`
Processed document: `.../1H-mnova-170600/processed.mnova`

**Peak table.** Integrals are relative (no structure given, so no absolute H scaling); I normalized to the 7.12 aromatic doublet = 1.00 H. I merged Mnova's two "skipped" slivers (1.486, 1.305) into the neighbouring 1.49–1.35 region, where they belong.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.97 | 7.99–7.95 | s | – | 0.7 |
| 7.12 | 7.15–7.09 | d (dd) | 8.5, 1.1 | 1.00 |
| 6.62 | 6.65–6.59 | dd | 8.4, 2.7 | 0.8 |
| 6.56 | 6.58–6.54 | d (t, unresolved meta) | 1.8 | 0.8 |
| 2.83 | 2.90–2.76 | m | – | 3.7 |
| 2.41 | 2.50–2.33 | m | – | 2.2 |
| 2.22 | 2.26–2.18 | t | 10.6 | 1.0 |
| 2.05 | 2.14–1.97 | m (overlapped) | – | 11.4 |
| 1.84 | 1.88–1.80 | m | – | 1.0 |
| 1.60 | 1.73–1.49 | m | – | 3.2 |
| 1.42 | 1.49–1.35 | m | – | 3.2 |
| 0.91 | 0.93–0.89 | s | – | 3.1 |

Reading of the data, separate from the processing: the aromatic set (d 8.5; dd 8.4, 2.7; d ~2) is a classic **1,2,4-trisubstituted benzene** with one lone 1H singlet at 7.97 well downfield (formate or an aromatic/heteroaromatic CH of a second species). The 2.05 multiplet at ~11 relative H is too large to be a single environment — expect acetate/acetone or overlapping ring CH₂ plus an impurity. The 0.91 "s" is a methyl whose coupling is not resolved at this linewidth; treat it as s/d ambiguous.

```json
{"peaks": [{"shift": 7.97, "range": [7.95, 7.99], "mult": "s", "J": [], "integral": 0.7}, {"shift": 7.12, "range": [7.09, 7.15], "mult": "dd", "J": [8.5, 1.1], "integral": 1.0}, {"shift": 6.62, "range": [6.59, 6.65], "mult": "dd", "J": [8.4, 2.7], "integral": 0.8}, {"shift": 6.56, "range": [6.54, 6.58], "mult": "d", "J": [1.8], "integral": 0.8}, {"shift": 2.83, "range": [2.76, 2.90], "mult": "m", "J": [], "integral": 3.7}, {"shift": 2.41, "range": [2.33, 2.50], "mult": "m", "J": [], "integral": 2.2}, {"shift": 2.22, "range": [2.18, 2.26], "mult": "t", "J": [10.6], "integral": 1.0}, {"shift": 2.05, "range": [1.97, 2.14], "mult": "m", "J": [], "integral": 11.4}, {"shift": 1.84, "range": [1.80, 1.88], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.60, "range": [1.49, 1.73], "mult": "m", "J": [], "integral": 3.2}, {"shift": 1.42, "range": [1.35, 1.49], "mult": "m", "J": [], "integral": 3.2}, {"shift": 0.91, "range": [0.89, 0.93], "mult": "s", "J": [], "integral": 3.1}]}
```