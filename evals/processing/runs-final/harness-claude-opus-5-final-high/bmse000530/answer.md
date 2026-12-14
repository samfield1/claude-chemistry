## Processing

One pass in MestReNova (Advised Processing → FT with the advised window/zero-fill, automatic phase, full-auto Whittaker baseline, GSD peak picking + automatic multiplet analysis). 500 MHz (SFO1 499.842 MHz), 4 scans, pulse program `zgpr` (1D with f1 presaturation), solvent D2O, 300 K.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-194418/spectrum.png`
Processed document (openable in Mnova): `…/1H-mnova-194418/processed.mnova`

**Two referencing/solvent points, resolved:**
- The check flagged "header says D2O but no residual 4.79 line". The pulse program is `zgpr`, i.e. water presaturation, so HDO is deliberately suppressed. The D2O header is right, and the 4.6–4.8 ppm window is blanked — anything that resonates there is not observable in this experiment.
- The very intense sharp singlet originally at 0.072 ppm (S/N 3×10⁴) is the internal standard (DSS/TSP, not TMS, in D2O), which is defined as 0.000. I re-referenced by −0.072 ppm. All shifts below are on that corrected axis; add 0.072 to get the as-acquired values (7.137, 2.839, 1.865). The presat carrier sits at 4.701 ppm on the corrected axis, ~0.05–0.07 ppm below where HDO at 300 K would be expected, so the two referencing estimates disagree by about that much; I trusted the standard, which is the sharp, direct measurement.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.07 | 7.11–6.98 | m | not resolved (Mnova fit 5.2) | 2.0 |
| 2.77 | 2.81–2.69 | m (t-like) | ≈6.6 | 3.0 |
| 1.79 | 1.84–1.71 | m (quintet-like) | ≈6.6 (unresolved) | 2.9 |
| 0.00 | 0.03–(−0.07) | s | — | 2.9 (DSS/TSP standard, not compound) |

What I changed from the automated output: Mnova's labels "q (5.2)", "dq (2.9, 6.6)" and "p (3.2)" are GSD fits to overlapped envelopes, not patterns a chemist would write. Each signal spans ~60–65 Hz, far wider than those J values allow, so all three are second-order multiplets (AA'BB'-type). Only the ≈6.6 Hz vicinal coupling in the 2.77 signal is worth quoting.

Integrals are relative (no structure given), normalized so the aromatic signal = 2.0; the measured ratio is 1.88 : 2.86 : 2.74 ≈ 2 : 3 : 3. Broad overlapped envelopes like the 7.07 multiplet are the ones GSD most often under-integrates, so if you have a candidate structure in mind, send me the SMILES and I will scale the integrals to its H count and tell you whether the ratio holds.

I did not attempt a structure assignment from three multiplets in D2O; nothing in the data forces one, and the presat-blanked region could be hiding a signal.

```json
{"peaks": [{"shift": 7.07, "range": [6.98, 7.11], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.77, "range": [2.69, 2.81], "mult": "m", "J": [6.6], "integral": 3.0}, {"shift": 1.79, "range": [1.71, 1.84], "mult": "m", "J": [], "integral": 2.9}, {"shift": 0.0, "range": [-0.07, 0.03], "mult": "s", "J": [], "integral": 2.9}]}
```