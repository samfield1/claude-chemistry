## Processing

One `nmr_process` run, plus one corrective re-reference.

- **FT/phase/baseline:** Mnova Advised Processing (1H), automatic phase (ph0 1.2, ph1 2.0), full-auto Whittaker baseline.
- **Referencing:** the automatic solvent reference had locked onto the wrong line (it took a compound multiplet at 7.261 for CHCl₃). The real residual CHCl₃ is identifiable from its ±104.5 Hz ¹³C satellites, and there is a very intense sharp singlet (S/N 14 000) at 0.032 ppm, i.e. deliberately added TMS — expected for a BMRB reference-compound deposit, and the smaller of the two corrections. I referenced on **TMS = 0.000**. After that CHCl₃ falls at 7.304 (0.044 high of the nominal 7.26, a normal concentration/temperature effect for a strongly referenced TMS sample). If you prefer the solvent convention, shift the whole axis −0.044 ppm.
- **Spectrum (plot):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203536/spectrum.png`; editable document `.../processed.mnova` (note: the saved document keeps Mnova's solvent reference, not the TMS re-reference).
- 500 MHz, CDCl₃.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.31 | 7.34–7.28 | m | – | 4 |
| 7.25 | 7.28–7.21 | m | – | 6 |
| 6.29 | 6.32–6.27 | d (broad) | 8.0 | 1 |
| 4.55 | 4.57–4.51 | d | 8.1 | 1 |

Not compound: TMS 0.00 (s), H₂O 1.56 (s), residual CHCl₃ 7.30 (s, satellite-confirmed) — the last one lies *inside* the 7.34–7.28 multiplet.

What I measured vs. what I rounded: Mnova's relative areas were 3.10 / 3.73 / 0.84 / 0.63. Taking the aromatic envelope (7.34–7.21) as 10 H gives 0.68 area/H, which makes the two doublets 1.2 H and 0.9 H — a 1:1 pair within integration error, so 1 H each. Subtracting the CHCl₃ singlet from the 7.34–7.28 region leaves 4 H there and 6 H at 7.28–7.21, i.e. a clean 4 H + 6 H aromatic pattern typical of two monosubstituted phenyls. The 7.34–7.28 integral is the one soft number in the table because of the CHCl₃ overlap; cut that region at 7.34–7.315 or deconvolute the singlet if you need it quantitative.

Inferred, not verified: the 6.29/4.55 pair has matched J (8.0/8.1) and must be mutually coupled; 8 Hz to an sp³ CH rules out an aromatic partner, so 6.29 is an exchangeable NH (its broadening fits) and 4.55 the adjacent CH. Total 12 H. I did not identify the compound — you didn't ask, and I won't name one from memory; a D₂O shake would confirm the 6.29 assignment.

```json
{"peaks": [{"shift": 7.31, "range": [7.34, 7.28], "mult": "m", "J": [], "integral": 4.0}, {"shift": 7.25, "range": [7.28, 7.21], "mult": "m", "J": [], "integral": 6.0}, {"shift": 6.29, "range": [6.32, 6.27], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 4.55, "range": [4.57, 4.51], "mult": "d", "J": [8.1], "integral": 1.0}]}
```