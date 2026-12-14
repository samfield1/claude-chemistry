## Spectrum

Processed in MestReNova: Advised Processing (exponential apodization + zero-fill, FT), automatic phase (ph0 −1.4, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and multiplet analysis.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195720/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195720/processed.mnova`

Two processing decisions worth stating:

- **Solvent is D2O**, as the header says. Mnova's check flagged "CDCl3, singlet at 7.22 with 209 Hz satellites" — that is a false positive: it paired a trace line at 7.222 with two lines inside the crowded 7.57–7.66 multiplet. `acqus` gives `PULPROG = zgpr` with O1 = 2349.7 Hz = 4.70 ppm, i.e. presaturation on the water line, so the missing HDO resonance is suppressed, not absent.
- **Referencing**: there is no usable HDO line, so I referenced to the sharp internal silane singlet (DSS/TMS, S/N 3.5 × 10⁴, FWHM 1.3 Hz) at 0.000 ppm; this moved the axis by −0.084 ppm from Mnova's default.

Acquisition (from `acqus`): 499.84 MHz, 4 scans, 300 K, SW 14.01 ppm.

## Peak table

1H NMR (500 MHz, D2O, presat, ref. internal silane = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.68 | 8.62–8.72 | d | 8.1 | 1H |
| 7.88 | 7.85–7.92 | d | 7.8 | 1H |
| 7.73 | 7.70–7.76 | s | – | 1H |
| 7.64 | 7.615–7.685 | ddd | 8.2, 7.0, 1.3 | 1H |
| 7.59 | 7.555–7.615 | ddd | 8.1, 6.9, 1.1 | 1H |
| 0.00 | −0.07–0.03 | s | – | internal standard (not compound) |

Touch-ups I made to the automated output, and what they rest on:

- Mnova reported the 7.53–7.68 envelope as one "dddd, J = 1.4, 7.0, 8.1, 28.1". The 28.1 Hz is not a coupling; it is the separation of two overlapping 1H multiplets. The line positions resolve cleanly into two non-overlapping sets: 7.6600/7.6573/7.6460/7.6436/7.6298/7.6270 (ddd, 8.2, 6.9, 1.3 Hz, centre 7.6435) and 7.6027/7.6005/7.5869/7.5730/7.5711 (ddd, 8.0, 6.9, 1.1 Hz, centre 7.5869). In each case the inner ±1.2 and ±0.1 Hz lines merge at the centre, which is why only 5–6 of 8 lines are picked.
- The 7.73 line is a genuine isolated CH singlet: FWHM 1.66 Hz, narrower than the lines of the coupled protons (2.7–3.4 Hz).
- The 8.68 doublet is a d with unresolved small couplings (lines 3.0 Hz wide vs 1.7 Hz for the singlet). Honest caveat: its area comes out 1.25–1.36 relative to the other aromatic protons on three different baselines (Mnova Whittaker, local-linear, airPLS), so either the broad feet are being swept up or a minor coincident impurity sits under it. I rounded it to 1H.
- Non-compound lines removed from the compound list: 0.00 (DSS/TMS standard, 9–12H by definition, not scaled), 1.49 (trace, ~0.02H), 7.222 (trace, ~0.3% of the tallest aromatic line). Nothing else above 8σ anywhere in the 14 ppm window.

Together: 5 aromatic H — four contiguous CH on an ortho-disubstituted ring (8.68 d / 7.64 ddd / 7.59 ddd / 7.88 d) plus one isolated CH at 7.73. I did not attempt to identify the compound; the integrals are reported relative, normalized to that 5H aromatic count, since no structure was supplied.

```json
{"peaks": [{"shift": 8.68, "range": [8.62, 8.72], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 7.88, "range": [7.85, 7.92], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.73, "range": [7.70, 7.76], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.64, "range": [7.615, 7.685], "mult": "ddd", "J": [8.2, 7.0, 1.3], "integral": 1.0}, {"shift": 7.59, "range": [7.555, 7.615], "mult": "ddd", "J": [8.1, 6.9, 1.1], "integral": 1.0}]}
```