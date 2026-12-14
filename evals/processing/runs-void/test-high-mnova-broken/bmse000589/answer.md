## Processing

One pass through MestReNova (Advised Processing → FT, autophase, full-auto Whittaker baseline, solvent reference):

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-175344/spectrum.png`
(processed document alongside it: `processed.mnova`)

500 MHz (SFO1 499.842 MHz), `zgpr` with presaturation set at 4.70 ppm, NS = 4, TD = 32768, AQ 2.34 s. Autophase applied ph0 −1.5°, ph1 0.1° on top of Advised Processing; baseline and reference re-applied afterwards.

**The header solvent is wrong.** `acqus` says D2O, but:
- there is no HDO line at 4.79;
- the 2.507 line is not a singlet — it is a 1:2:3:2:1 quintet, line spacing 1.8 Hz (CHD2, J(H–D) ≈ 1.8–1.9 Hz), which is residual DMSO-d5;
- the large sharp line at 3.332 is H2O in DMSO-d6;
- the 0.00 ppm reference line has no accompanying CH2 multiplets at 0.6/1.8/2.9, so it is TMS, not DSS/TSP — i.e. an organic solvent.

I re-ran with `solvent = DMSO-d6`. With TMS at 0.000 the DMSO quintet lands at 2.507 and water at 3.332, both within 0.007 ppm of their literature positions, so the axis needs no further shift. The 4.70 ppm presaturation offset is a leftover D2O parameter and suppressed nothing.

**One caveat on the automated table:** Mnova picked the ten lines correctly but its automatic multiplet analysis skipped every one of them and its integral ranges were only 0.01–0.03 ppm wide (peak tops only), so those integrals are not usable. I integrated the regions myself on the same processed data and did the multiplet analysis line-by-line. The two strongest lines (3.80, 3.71) sit on a broad ridge extending to ~4.2 ppm; depending on how aggressively that is baselined, the 3.802 integral moves between 5.2 and 6.4 H, so treat it as 6 ± 0.7. Everything else is stable to ±5%.

## Peak table

Integrals normalised to the trans-alkene doublet = 1.00 H (the one unambiguous 1:1 pair, J matched to 0.01 Hz).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 8.970 | 9.04–8.90 | s (br) | – | 0.6 | sub-stoichiometric; exchangeable (OH-type) |
| 7.571 | 7.64–7.50 | d | 15.9 | 1.00 | trans CH= |
| 7.038 | 7.09–6.98 | s | – | 2.1 | 2 equivalent ArH |
| 6.542 | 6.61–6.47 | d | 15.9 | 1.00 | trans =CH |
| 3.802 | 3.875–3.755 | s | – | 6.0 | 2 × OCH3; ±0.7 (baseline) |
| 3.709 | 3.755–3.69 | s | – | 3.0 | OCH3 |
| 3.655 | 3.69–3.60 | s | – | 0.4 | minor impurity |
| 3.332 | 3.405–3.255 | s (br) | – | 1.7 | H2O |
| 2.507 | 2.560–2.455 | quint | 1.8 | 0.8 | DMSO-d5 |
| 1.237 | 1.285–1.185 | s | – | 0.2 | impurity |
| 0.004 | 0.06–−0.06 | s | – | 0.1 | TMS, reference |

Inferred, not verified: the 15.9 Hz doublet pair, a 2H aromatic singlet, and 6H + 3H methoxy singlets are the pattern of a 3,4,5-trimethoxy-substituted *trans*-cinnamate (or a sinapate-type phenol, if the 8.97 line is its 4-OH and the 3.709 singlet belongs to a second component). I have not confirmed an identity, and the 8.97 integral of 0.6 H means that proton is partly exchanged.

```json
{"peaks": [{"shift": 8.970, "range": [8.90, 9.04], "mult": "br s", "J": [], "integral": 0.6}, {"shift": 7.571, "range": [7.50, 7.64], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.038, "range": [6.98, 7.09], "mult": "s", "J": [], "integral": 2.1}, {"shift": 6.542, "range": [6.47, 6.61], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 3.802, "range": [3.755, 3.875], "mult": "s", "J": [], "integral": 6.0}, {"shift": 3.709, "range": [3.69, 3.755], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.655, "range": [3.60, 3.69], "mult": "s", "J": [], "integral": 0.4}, {"shift": 3.332, "range": [3.255, 3.405], "mult": "br s", "J": [], "integral": 1.7}, {"shift": 2.507, "range": [2.455, 2.560], "mult": "quint", "J": [1.8], "integral": 0.8}, {"shift": 1.237, "range": [1.185, 1.285], "mult": "s", "J": [], "integral": 0.2}, {"shift": 0.004, "range": [-0.06, 0.06], "mult": "s", "J": [], "integral": 0.1}]}
```