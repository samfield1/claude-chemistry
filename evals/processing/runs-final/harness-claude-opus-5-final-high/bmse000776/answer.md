## Processing

One pass in MestReNova on `./bmse000776/1H`: Advised Processing (FT with the acqus-driven window/zero-fill), automatic phase (ph0 −4.9, ph1 +2.2), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Referencing — checked, not assumed.** Header solvent D2O is confirmed (strong HDO line). The sharp singlet near 0 ppm is DSS, not TMS: its other two CH2 multiplets appear at 2.91 and 0.63 ppm once the axis is set from it, matching DSS (0.63 / 1.76 / 2.92). Two independent DSS lines agreeing is good evidence, so the spectrum is referenced to DSS = 0.000 (a −0.310 ppm shift off the HDO-based reference). HDO then sits at 4.50 ppm, which is normal for a warm/alkaline D2O sample and is not an error.

**Excluded from the compound table:** 0.00, 2.91, 1.75, 0.63 (DSS) and the HDO line at 4.50.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202948/spectrum.png` (processed document in the same folder).

## Peak table

Integrals are Mnova's relative areas normalised to 12 non-exchangeable H (NCH3 = 3H anchors the scale; all exchangeable NH/OH are gone in D2O).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.16 | 8.21–8.12 | s (br) | – | 1H | imidazole H-2 |
| 7.06 | 7.10–7.01 | d | 1.9 | 1H | imidazole H-5 |
| 4.48 | 4.53–4.43 | m (dd) | not resolved | 1H | α-CH |
| 3.76 | 3.79–3.72 | s | – | 3H | N–CH3 |
| 3.21 | 3.27–3.11 | m | 15.7, ~7 (composite) | 3H | CH2–NH2 (t) + one H of ArCH2 (dd) |
| 3.03 | 3.09–2.94 | dd | 15.7, 9.0 | 1H | other H of ArCH2 |
| 2.68 | 2.76–2.59 | m (app t) | ~6.6 | 2H | CH2–C=O |

Notes a reviewer would want:
- The 3.21 multiplet is an overlap of two spin systems, so the "ddd 4.2/7.3/9.4" Mnova printed is a composite, not a real three-bond pattern. The 15.7 Hz geminal partner of the 3.03 dd lies inside it.
- The α-CH at 4.48 sits on the edge of the HDO line (4.50); its integral is the least reliable number here (raw area reads ~0.8H) and its dd couplings are not cleanly extractable.
- 8.16 and 7.06 should both carry the same ~1.3–1.9 Hz 4J; it is resolved only on H-5, H-2 being broadened by imidazole exchange.
- The pattern (methylimidazole + α-CH + diastereotopic ArCH2 + an H2N-CH2-CH2-CO chain, 12 non-exchangeable H) matches **anserine**, β-alanyl-N(π)-methyl-L-histidine, C10H16N4O3, shown above. That is an inference from this spectrum, not a database identification.

```json
{"peaks": [{"shift": 8.16, "range": [8.21, 8.12], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.06, "range": [7.10, 7.01], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 4.48, "range": [4.53, 4.43], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.76, "range": [3.79, 3.72], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.21, "range": [3.27, 3.11], "mult": "m", "J": [], "integral": 3.0}, {"shift": 3.03, "range": [3.09, 2.94], "mult": "dd", "J": [15.7, 9.0], "integral": 1.0}, {"shift": 2.68, "range": [2.76, 2.59], "mult": "t", "J": [6.6], "integral": 2.0}]}
```