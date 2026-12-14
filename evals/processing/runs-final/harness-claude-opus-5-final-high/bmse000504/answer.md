## Processing

One `nmr_process` run (Advised Processing → FT, autophase ph0 −3.5/ph1 +0.2, full-auto Whittaker baseline), plus one corrective call for the reference.

**Spectrum (plot):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193218/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193218/processed.mnova` (carries Mnova's solvent reference, not my −0.085 ppm re-reference)

Acquisition, read from `acqus`: 400.13 MHz (BF1), 1H, `zgpr` (water presaturation), NS = 4, TD = 32768, SW 12.02 ppm, TE 306 K, 5 mm QNP probe.

### The referencing decision
Mnova's first pass referenced on the residual HDO line (4.730 → 4.790) and left a very sharp singlet at 0.085 ppm (S/N ~1400). In a D2O sample that singlet is the internal standard (DSS/TSP), and HDO is a bad reference here because it is both temperature-dependent (4.70 at 306 K, not 4.79) and distorted by the presaturation pulse. I re-referenced the standard to 0.000, which moved the whole axis −0.085 ppm. All shifts below are on that axis.

The tool's second check claimed the solvent is CDCl3 (singlet at 7.259 with an apparent 209 Hz satellite pair). I did not accept that: `SOLVENT= <D2O>` and a `zgpr` presaturation experiment only make sense for an aqueous sample, so the 7.26 line is a trace aromatic/CHCl3 contaminant and the satellite fit is on two small neighbouring lines. It does not matter for the axis — referencing CHCl3 to 7.260 and the standard to 0.000 agree to 1 ppb.

### Integrals
No structure was given, so the integrals are **relative**. I normalised to the clean triplet at 2.32 ppm = 2.00 H; on that scale the signals sum to ~16 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.26 | 7.25–7.26 | s (trace) | – | 0.13 |
| 5.37 | 5.32–5.42 | m (app. tt, ~3.1, 1.6) | 3.1, 1.6 | 0.80 |
| 2.74 | 2.67–2.78 | br m | – | 1.88 |
| 2.32 | 2.23–2.38 | t | 6.5 | 2.00 |
| 2.00 | 1.90–2.10 | t | 6.7 | 2.12 |
| 1.73 | 1.60–1.84 | m (envelope) | – | 8.45 |
| 1.56 | 1.55–1.60 | m | – | 0.37 |
| 1.33 | 1.32–1.39 | m | – | 0.22 |
| 0.99 | 0.95–1.02 | m | – | 0.20 |

Touch-ups I made to the automated table: Mnova's "qt (1.6, 3.1)" at 5.37 is better written as an unresolved multiplet (apparent tt) — a qt would need four equivalent partners that this olefinic/methine proton does not have; its "s" at 2.74 is a broad 2H multiplet, not a singlet; and the four signals it had skipped (7.26, 1.56, 1.33, 0.99) are reported as plain multiplets. The 1.55–1.84 region is one continuous envelope, so the 1.73/1.56 split is operator-chosen, not resolved; together they are ~8.8 relative H. Nothing was removed as solvent: with presaturation the HDO line is suppressed, and the 0.000 standard is excluded as the reference.

Inferred, not verified: the 2.32 (t, 6.5) / ~1.73 / 2.00 (t, 6.7) set is a –CH2CH2CH2– chain with a carboxyl-type group on one end and an allylic position on the other, with one olefinic/methine H at 5.37. The 1.33 and 0.99 lines are at trace level and look like lactate/branched-amino-acid impurities. I did not identify the compound.

```json
{"peaks": [{"shift": 7.26, "range": [7.25, 7.26], "mult": "s", "J": [], "integral": 0.13}, {"shift": 5.37, "range": [5.32, 5.42], "mult": "m", "J": [3.1, 1.6], "integral": 0.8}, {"shift": 2.74, "range": [2.67, 2.78], "mult": "m", "J": [], "integral": 1.88}, {"shift": 2.32, "range": [2.23, 2.38], "mult": "t", "J": [6.5], "integral": 2.0}, {"shift": 2.0, "range": [1.9, 2.1], "mult": "t", "J": [6.7], "integral": 2.12}, {"shift": 1.73, "range": [1.6, 1.84], "mult": "m", "J": [], "integral": 8.45}, {"shift": 1.56, "range": [1.55, 1.6], "mult": "m", "J": [], "integral": 0.37}, {"shift": 1.33, "range": [1.32, 1.39], "mult": "m", "J": [], "integral": 0.22}, {"shift": 0.99, "range": [0.95, 1.02], "mult": "m", "J": [], "integral": 0.2}]}
```