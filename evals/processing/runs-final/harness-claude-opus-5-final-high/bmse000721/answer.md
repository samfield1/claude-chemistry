## Processing

One pass through MestReNova (Advised Processing → autophase → auto Whittaker baseline → reference), plus one corrective re-reference:

- FT: exponential apodization + zero-fill + FT (Advised Processing, 1H), 500 MHz (SFO1 499.842), CDCl3, zg, 16 scans, AQ 1.5 s.
- Phase: automatic, ph0 −1.3, ph1 +0.9.
- Baseline: full-auto Whittaker.
- Reference: Mnova's solvent autoreference landed on the wrong line in the crowded aromatic envelope. The spectrum contains a very intense sharp singlet (S/N 6.0 × 10⁴) which the TMS/grease check identifies as TMS, so I re-referenced on it (TMS = 0.000). Residual CHCl₃, confirmed by its ¹³C satellites (J = 209 Hz), then sits at 7.243, i.e. 0.017 ppm off the nominal 7.26 — an acceptable concentration-dependent offset, and the reason I kept TMS rather than the solvent as reference.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202300/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202300/processed.mnova`

Only three regions carry signal: 7.41–7.22, 5.05, and TMS at 0.00. Nothing between 0.1 and 4.9 ppm, and nothing downfield of 7.5.

## Peak table

1H NMR (500 MHz, CDCl₃, TMS = 0.00 ppm)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.30 | 7.41–7.22 | m | not resolvable (see note) | 10.0 |
| 5.05 | 5.09–5.01 | s | – | 1.00 |
| 0.00 | 0.07–−0.02 | s | – | (TMS, 2.9 rel.) |

Notes on what is verified vs inferred:

- The integral ratio is measured twice and agrees: Mnova gives aromatic/methine = 10.1, my independent nmrglue re-processing (with the Bruker spectrum reversal applied) gives 9.81. I rounded to 10 : 1.
- The aromatic envelope is not a reportable multiplet. It is dominated by two overlapping lines at 7.332 and 7.323 (4.3 Hz apart) with a weaker ~4.3 Hz progression running down to 7.24; the whole thing is one accidental-overlap envelope, so "m" is the honest label and no J should be quoted. ¹³C satellites at ±78 Hz (¹J_CH ≈ 157 Hz, aromatic CH) confirm this envelope is compound, not solvent.
- Residual CHCl₃ (7.243) lies inside that integration region. It is a minor line, but it means the 10.0 H is a slight upper bound on the aromatic count.
- The 5.047 singlet is sharp (FWHM 1.7 Hz), no resolved coupling.
- TMS is a reference, not analyte; its integral is given only for completeness.
- Inference, not verified: a 10 H aromatic envelope with a single 1 H singlet at 5.05 and no other aliphatic signals fits an Ar₂CH–X methine (e.g. a diarylacetonitrile-type CH). There is no title file in the dataset, so I cannot confirm the compound; the acqus comment only gives the sample code CQ-12866-CDCl3.

```json
{"peaks": [{"shift": 7.30, "range": [7.22, 7.41], "mult": "m", "J": [], "integral": 10.0}, {"shift": 5.05, "range": [5.01, 5.09], "mult": "s", "J": [], "integral": 1.0}, {"shift": 0.00, "range": [-0.02, 0.07], "mult": "s", "J": [], "integral": 2.9, "note": "TMS reference, not compound"}]}
```