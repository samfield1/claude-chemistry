## Processing

One pass in MestReNova on `./bmse000707/1H`: Advised Processing (exponential apodization, zero-fill, FT), automatic phase (ph0 −4.7, ph1 +2.3), full-auto Whittaker baseline, then referencing. 500 MHz, D2O, 298 K, `zgcppr` (water presaturation), NS 16, d1 2 s, AQ 1.5 s.

Referencing note: the sharp singlet originally at 0.336 ppm is the internal standard — its satellite CH2 multiplets at 2.91 and 0.63 ppm identify it as **DSS**, not TMS. HDO drifts with temperature, so the axis is set from DSS = 0.000 ppm (−0.336 ppm applied to the HDO-referenced axis). HDO then falls at 4.70.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201608/spectrum.png`
Processed document (carries Mnova's own solvent reference, not the DSS re-reference): `.../processed.mnova`

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 8.05 | 8.11–7.99 | d | 1.3 | 1 (measured 0.7) |
| 7.05 | 7.13–7.01 | d | 1.3 | 1 |
| 4.44 | 4.51–4.35 | dd | 8.6, 4.8 | 1 |
| 3.16 | 3.22–3.09 | dd | 15.1, 4.8 | 1 |
| 2.99 | 3.06–2.93 | dd | 15.1, 8.6 | 1 |
| 1.97 | 2.05–1.88 | s | – | 3 (measured 2.1–2.5) |

Excluded as non-compound: 0.00 (s, DSS), 2.91 and 0.63 (DSS CH2 envelopes), 4.70 (HDO, presaturated).

What I changed from the automated output, and why:

- Mnova labelled the 3.16 line "ddd, J = 15.1, 4.8, 0.8". The 0.8 Hz is a long-range coupling to the heteroaromatic ring; a chemist writes this as a dd.
- Mnova's GSD-derived areas for the two 3.1/3.0 doublets of doublets are inflated (they give CH3 : one CH2 proton = 2.5 : 1 and aromatics at 0.4–0.5 H). I re-integrated the regions directly off the phased, baseline-corrected spectrum: on that basis δ 7.05, 4.44, 3.16 and 2.99 are equal within 15–20%, i.e. 1 H each, so the table is normalized to those.
- Two integrals are genuinely off the integer and I am not smoothing that over: **δ 8.05 integrates to 0.65–0.71 H** relative to δ 7.05, and the acetyl singlet to 2.1–2.5 H rather than 3. The low 8.05 line is the expected behaviour of an imidazole C2–H, which exchanges with D2O on the timescale of sample storage; the low methyl is most likely incomplete relaxation (3.5 s recycle, long methyl T1) plus baseline uncertainty under the tallest line in the spectrum. Verified: the deficit at 8.05 reproduces in both integration methods (0.67 and 0.65), so it is in the data, not in the processing.

Inferred, not verified: the coupling pattern — two mutually 1.3 Hz-coupled aromatic singlet-like doublets at 8.05/7.05, an ABX with δ 4.44 (dd, 8.6, 4.8) and diastereotopic 3.16/2.99 (Jgem 15.1), plus a 3H acetyl singlet at 1.97 — is that of an N-acetylated histidine (BMRB bmse000707 is catalogued as N-acetyl-L-histidine). I did not confirm the identity independently; nothing in a 1H spectrum alone fixes it.

```json
{"peaks": [{"shift": 8.05, "range": [7.99, 8.11], "mult": "d", "J": [1.3], "integral": 1.0}, {"shift": 7.05, "range": [7.01, 7.13], "mult": "d", "J": [1.3], "integral": 1.0}, {"shift": 4.44, "range": [4.35, 4.51], "mult": "dd", "J": [8.6, 4.8], "integral": 1.0}, {"shift": 3.16, "range": [3.09, 3.22], "mult": "dd", "J": [15.1, 4.8], "integral": 1.0}, {"shift": 2.99, "range": [2.93, 3.06], "mult": "dd", "J": [15.1, 8.6], "integral": 1.0}, {"shift": 1.97, "range": [1.88, 2.05], "mult": "s", "J": [], "integral": 3.0}]}
```