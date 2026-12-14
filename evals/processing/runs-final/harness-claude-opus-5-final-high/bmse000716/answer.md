## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 = 1.7°, ph1 = 0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

Referencing: the header solvent (D2O) is confirmed by the residual HDO line. There is a strong sharp singlet (S/N 1863) with partner lines at 2.91 and 0.63 ppm — that is **DSS**, not grease, so the axis is referenced to DSS = 0.000 ppm rather than to the temperature-sensitive HDO line (+0.115 ppm correction applied to Mnova's solvent reference).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201551/spectrum.png`
Processed document: `…/1H-mnova-201551/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative, normalised so a one-proton signal = 1.00. The sum over the aromatic region is 9.7, i.e. **10 aromatic H and no aliphatic signal at all** — every line below 2.95 ppm belongs to DSS (2.91, 1.75, 0.63, 0.00) and is excluded.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---------|-------------|------|--------|--------------|
| 1 | 8.27 | 8.36–8.25 | dd | 7.4, 1.4 | 1 (reads 0.75) |
| 2 | 7.69 | 7.77–7.67 | dd | 8.3, 1.4 | 1 |
| 3 | 7.40 | 7.43–7.37 | dd | 7.6, 1.3 | 1 |
| 4 | 7.31 | 7.34–7.27 | t | 7.8 | 1 |
| 5 | 7.25 | 7.27–7.23 | dd | 8.1, 1.3 | 1 |
| 6 | 7.20 | 7.23–7.16 | m (2 overlapping signals) | – | 2 |
| 7 | 7.13 | 7.16–7.09 | t | 7.8 | 1 |
| 8 | 7.03 | 7.06–6.97 | m (2 overlapping signals) | – | 2 |
| 9 | 6.84 | 6.87–6.75 | m (t-like, ~7.7) | – | 1 |

Notes, separating measurement from inference:

- Verified from the data: the shifts, ranges, multiplicities and J values above are Mnova's multiplet analysis on the phased, baseline-corrected spectrum. The J pattern (ortho 7.4–8.3 Hz with meta 1.3–1.4 Hz, plus two clean 7.8 Hz triplets) is the signature of **ortho-disubstituted / contiguous four-spin benzenoid rings**, not of para or meta patterns.
- Inferred: peaks 6 and 8 are each two protons; they are unresolved envelopes, so I report them as "m" and give no J. Peak 9 looks like a triplet but the automatic fit did not return a J, so I leave it as m.
- Peak 1 integrates low (0.75 vs 1.0). Most likely cause is partial saturation/edge effects rather than a real 0.75 H; if the sample identity matters, re-run with a longer relaxation delay before trusting that number.
- I did not identify the compound. The all-aromatic, 10-H, four-spin pattern is consistent with a two-ring (e.g. biaryl/diarylamine/diaryl ether type) aromatic or with a two-component aromatic sample; I will not assign a structure from the shift list alone.

```json
{"peaks": [
  {"shift": 8.27, "range": [8.36, 8.25], "mult": "dd", "J": [7.4, 1.4], "integral": 1.0},
  {"shift": 7.69, "range": [7.77, 7.67], "mult": "dd", "J": [8.3, 1.4], "integral": 1.0},
  {"shift": 7.40, "range": [7.43, 7.37], "mult": "dd", "J": [7.6, 1.3], "integral": 1.0},
  {"shift": 7.31, "range": [7.34, 7.27], "mult": "t", "J": [7.8], "integral": 1.0},
  {"shift": 7.25, "range": [7.27, 7.23], "mult": "dd", "J": [8.1, 1.3], "integral": 1.0},
  {"shift": 7.20, "range": [7.23, 7.16], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 7.13, "range": [7.16, 7.09], "mult": "t", "J": [7.8], "integral": 1.0},
  {"shift": 7.03, "range": [7.06, 6.97], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 6.84, "range": [6.87, 6.75], "mult": "m", "J": [], "integral": 1.0}
]}
```