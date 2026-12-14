**Spectrum** (500 MHz, CDCl₃; CDCl₃ confirmed by its ¹³C satellites, reference good to <0.01 ppm — I left the −0.011 ppm singlet alone since the satellite-referenced solvent line already agrees):

![plot] /home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185334/spectrum.png

Processing: Advised Processing (FT + window), automatic phase (ph0 −5.0, ph1 2.2), full-auto Whittaker baseline, solvent reference 7.287 → 7.260.

| δ (ppm) | range | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 2.70 | 2.75–2.66 | dt | 15.4, 4.4 | 1 |
| 2.48 | 2.53–2.44 | ddd | 14.7, 3.8, 2.2 | 1 |
| 2.24 | 2.30–2.18 | dddd | 19.0, 13.6, 3.6, 1.8 | 1 |
| 1.97 | 2.05–1.90 | m | – | 4.5 |
| 1.86 | 1.90–1.81 | m | – | 1 |
| 1.77 | 1.79–1.75 | d (br, allylic) | 1.4 | 3 |
| 1.67 | 1.67–1.66 | m | – | 0.2 (shoulder on the 1.77 line; not an independent signal) |
| 1.32 | 1.39–1.26 | dddd | 13.0, 12.0, 10.5, 4.7 | 1 |
| 0.99 | 1.03–0.95 | d | 6.2 | 3 |

Notes, separated from the measured numbers: integrals are Mnova-normalised (no structure given), summing to ~15.5 H. The 2.05–1.90 "m" is clearly an overlapped envelope of ~4–5 protons and would need expansion to split. The 1.67 entry is a shoulder, not a separate multiplet. Diagnostic features: one CH₃ doublet (6.2 Hz), one allylic/vinylic CH₃ (J 1.4 Hz) with no olefinic CH — i.e. a trisubstituted-free, tetrasubstituted alkene or an enol ether/enone-type methyl — plus a ketone-α CH₂ pattern (geminal 15.4/14.7 Hz, one with a 19 Hz coupling typical of α,α′ long-range). I did not try to assign a structure.

```json
{"peaks": [{"shift": 2.70, "range": [2.66, 2.75], "mult": "dt", "J": [15.4, 4.4], "integral": 1.0}, {"shift": 2.48, "range": [2.44, 2.53], "mult": "ddd", "J": [14.7, 3.8, 2.2], "integral": 1.0}, {"shift": 2.24, "range": [2.18, 2.30], "mult": "dddd", "J": [19.0, 13.6, 3.6, 1.8], "integral": 1.0}, {"shift": 1.97, "range": [1.90, 2.05], "mult": "m", "J": [], "integral": 4.5}, {"shift": 1.86, "range": [1.81, 1.90], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.77, "range": [1.75, 1.79], "mult": "d", "J": [1.4], "integral": 3.0}, {"shift": 1.32, "range": [1.26, 1.39], "mult": "dddd", "J": [13.0, 12.0, 10.5, 4.7], "integral": 1.0}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.2], "integral": 3.0}]}
```