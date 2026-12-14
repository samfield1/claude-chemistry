## Processing

One pass through MestReNova on `./bmse000835/1H`: Advised Processing (FT with digital-filter correction, exponential window, zero-fill), automatic phase (ph0 −4.7, ph1 +2.0), full-auto Whittaker baseline, reference by solvent then onto the TMS line (S/N 5892) at 0.000 ppm. Acquisition from `acqus`: 500 MHz (SFO1 499.8424), DMSO, `zgcppr` (presat), NS 8, TD 32768, 298 K.

Spectrum (Mnova render): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203311/spectrum.png`
Processed document: same folder, `processed.mnova`
My own overlay for checking (full + ×10 vertical): `spectrum_check.png` in the work directory.

I re-measured the peak table by hand because Mnova's automatic multiplet analysis listed the HDO peak as a compound signal, skipped two multiplets, and lumped 7.59–7.85 into one "m". Shifts from my reprocessing agree with Mnova's to ≤0.01 ppm (DMSO-d5 at 2.510 in both), and the integrals agree to ~3% on every region except the 7.4–7.9 envelope, where Mnova's baseline is the better one (1.84 H vs my 1.81 H).

Integrals are normalised to the 4.01 multiplet = 1.00 H. The compound is not identified, so these are relative, not absolute, H counts — no structural assignment is implied.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) |
|---|---|---|---|---|
| 7.86 | 7.92–7.835 | m | – | 0.16 |
| 7.81 | 7.835–7.780 | t | 5.5 | 0.55 |
| 7.75 | 7.780–7.715 | d | 7.8 | 0.66 |
| 7.66 | 7.715–7.590 | m | – | 0.49 |
| 7.44 | 7.48–7.40 | m | – | 0.07 |
| 4.01 | 4.085–3.92 | m (9 evenly spaced lines) | ≈6.6 | 1.00 |
| 3.24 | 3.305–3.15 | m (7 lines, fine 1.4 Hz splitting) | ≈7.2 | 2.06 |
| 1.09 | 1.17–1.00 | m, overlapping doublets (1.122, 1.096) | 6.5 | 9.40 |
| 0.97 | 1.00–0.94 | m (trace) | ≈6.5 | 0.07 |

Not compound: 3.36 (HDO, br s, 1.47 — presat was set at 4.75 ppm so the DMSO water line is unsuppressed), 2.510 (DMSO-d5, quintet, J = 1.8, 0.28), 0.000 (TMS, s, 0.08).

Things worth your eye, since they are judgement calls rather than measurements:

- The 1.09 envelope is not a single clean multiplet. A Lorentzian fit of the nine lines gives 1.4 : 1.4 : 2.1 : 2.6 H for the four strong lines (6.4–6.7 Hz spacings) plus ~2.0 H in weaker lines at 1.083–1.049. That is consistent with two 3H doublets (J 6.5, Δδ 13 Hz) plus a third CH3 doublet or a minor species/rotamer. I report it as one region because the components cannot be integrated separately with confidence.
- 4.01 spans 53.7 Hz in nine lines of equal 6.6 Hz spacing, but the outer-line intensities are too strong for a true nonet; it is likely a septet-of-doublets overlapped with something else. Calling it "m" with Δ = 6.6 Hz is the honest label.
- The 7.4–7.9 region is at least three overlapping multiplets (triplet J 5.5, doublet J 7.8, plus unresolved lines) totalling 1.8–1.9 H, with triplet/doublet pattern typical of amide NH–CH2 and NH–CH. The 7.86 and 7.44 lines are weak (14% and 11% of the tallest line in that region) but above noise (noise σ corresponds to ~0.005 H per point).
- I did not call the structure, so I have not checked integral sums against a molecular formula. Give me the SMILES and I will rescale the integrals to the H count and check consistency.

```json
{"peaks": [{"shift": 7.86, "range": [7.835, 7.92], "mult": "m", "J": [], "integral": 0.16}, {"shift": 7.81, "range": [7.78, 7.835], "mult": "t", "J": [5.5], "integral": 0.55}, {"shift": 7.75, "range": [7.715, 7.78], "mult": "d", "J": [7.8], "integral": 0.66}, {"shift": 7.66, "range": [7.59, 7.715], "mult": "m", "J": [], "integral": 0.49}, {"shift": 7.44, "range": [7.4, 7.48], "mult": "m", "J": [], "integral": 0.07}, {"shift": 4.01, "range": [3.92, 4.085], "mult": "m", "J": [6.6], "integral": 1.0}, {"shift": 3.24, "range": [3.15, 3.305], "mult": "m", "J": [7.2], "integral": 2.06}, {"shift": 1.09, "range": [1.0, 1.17], "mult": "m", "J": [6.5], "integral": 9.4}, {"shift": 0.97, "range": [0.94, 1.0], "mult": "m", "J": [], "integral": 0.07}]}
```