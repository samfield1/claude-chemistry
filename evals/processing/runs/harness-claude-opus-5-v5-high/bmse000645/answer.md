## Processing

One pass in MestReNova (Advised Processing → auto phase → auto Whittaker baseline → solvent/TMS reference), then GSD peak picking and automatic multiplet analysis.

- 400 MHz, DMSO-d6
- Phase applied: ph0 −3.1, ph1 0.2
- Referencing: solvent reference put DMSO at 2.500, which left the TMS line at −0.007; TMS (S/N 640) is the better internal standard, so the axis was shifted +0.007 to put TMS at 0.000. DMSO then sits at 2.507, which is correct within the usual spread.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184504/spectrum.png`
- Processed document (open to inspect/touch up): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184504/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I normalised to the clean, well-isolated dd at 8.10 ppm = 1.00 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) | Note |
|---|---|---|---|---|---|
| 9.94 | 9.97–9.92 | s | – | 0.87 (≈1H) | exchangeable or CHO; broadish |
| 8.29 | 8.32–8.26 | s | – | 1.17 (≈1H) | |
| 8.10 | 8.13–8.06 | dd | 7.2, 1.6 | 1.00 (1H) | ArH ortho to an EWG |
| 7.52 | 7.55–7.47 | m (ddd-like) | not resolved by the fit | 1.11 (≈1H) | |
| 7.24 | 7.31–7.18 | m (2 overlapped ArH) | ~7.2, ~1.3 apparent | 2.57 (≈2H) | |

Not compound peaks: 3.35 (H2O in DMSO-d6, 0.45 rel.), 2.51 (DMSO-d5 quintet residual, 0.31), 0.00 (TMS, 0.18).

Two corrections to Mnova's automatic output, which I made by hand:

- The 7.24 signal was fitted as a "dtd, J = 1.3, 7.2, 17.7". A 17.7 Hz coupling is not physical for an aromatic CH; this is two overlapping aromatic multiplets being fitted as one, which is also why its integral is ~2.5 rather than a clean 2.0. Treat it as an unresolved 2H envelope.
- 7.52 is a single resolved aromatic H (a ddd with two ortho and one meta coupling, by the pattern), but the couplings were not extracted reliably at this linewidth, so I left J blank rather than invent them.

Inferred, not verified: the 8.10 (dd, 7.2/1.6) + 7.52 + 2H at 7.24 set is the classic 4-spin pattern of a 1,2-disubstituted benzene bearing one strongly deshielding group, and the 9.94 and 8.29 singlets are a CHO/OH/NH-type pair. I am not naming the compound from a spectrum alone.

```json
{"peaks": [{"shift": 9.94, "range": [9.97, 9.92], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.29, "range": [8.32, 8.26], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.10, "range": [8.13, 8.06], "mult": "dd", "J": [7.2, 1.6], "integral": 1.0}, {"shift": 7.52, "range": [7.55, 7.47], "mult": "m", "J": [], "integral": 1.0}, {"shift": 7.24, "range": [7.31, 7.18], "mult": "m", "J": [], "integral": 2.0}]}
```