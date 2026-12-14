**Spectrum** (400 MHz, DMSO‑d₆): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170934/spectrum.png`

Processing: Advised Processing (FT + window), automatic phase (ph0 −3.1, ph1 0.2), full‑auto Whittaker baseline, referenced on the DMSO‑d₆ residual at 2.50 ppm. The sharp singlet at −0.007 ppm is TMS/grease and implies only a 0.007 ppm offset, so I left the solvent referencing as is. DMSO (2.50) and H₂O (3.34) are solvent, not compound.

Compound peaks (integrals relative, normalised to the 8.09 dd = 1H):

| δ (ppm) | range | mult | J (Hz) | int |
|---|---|---|---|---|
| 9.94 | 9.96–9.91 | s (br, exchangeable) | – | 0.9 |
| 8.29 | 8.32–8.25 | s (br, exchangeable) | – | 1.1 |
| 8.09 | 8.13–8.06 | dd | 7.2, 1.6 | 1.0 |
| 7.51 | 7.55–7.47 | m (ddd) | ~7.9, 7.2, 1.6 | 1.1 |
| 7.24 | 7.30–7.17 | m (2 overlapping) | ~7.5 | 2.5 |

Notes: the 7.24 envelope is two protons that overlap (Mnova's "dtd, 17.7 Hz" is an artefact of fitting two multiplets as one); its integral runs high because of that overlap. The two broad singlets at 9.94/8.29 are exchangeable (NH/OH-type) and their integrals are unreliable. No structure was supplied, so integrals are not scaled to an H count.

```json
{"peaks": [{"shift": 9.94, "range": [9.91, 9.96], "mult": "s", "J": [], "integral": 0.9}, {"shift": 8.29, "range": [8.25, 8.32], "mult": "s", "J": [], "integral": 1.1}, {"shift": 8.09, "range": [8.06, 8.13], "mult": "dd", "J": [7.2, 1.6], "integral": 1.0}, {"shift": 7.51, "range": [7.47, 7.55], "mult": "ddd", "J": [7.9, 7.2, 1.6], "integral": 1.1}, {"shift": 7.24, "range": [7.17, 7.30], "mult": "m", "J": [], "integral": 2.5}]}
```