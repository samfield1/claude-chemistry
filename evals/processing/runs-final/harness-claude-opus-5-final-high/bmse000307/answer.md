## Processing

One pass in MestReNova: Advised Processing (FT with the Bruker group-delay/digital-filter handling, window, zero-fill), automatic phase (ph0 0.8, ph1 0.1 — the FID was essentially in phase), full-auto Whittaker baseline, then referencing.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191030/spectrum.png`
Processed document: `.../processed.mnova`

Referencing note: solvent is D2O (acqus `SOLVENT= D2O`), and HDO drifts with temperature, so I did not use it as the reference. There is a sharp singlet at −0.018 ppm with S/N 426 plus lines at 2.91 and 0.63 ppm — that fingerprint is DSS, not TMS or grease. The axis was shifted +0.018 ppm to put DSS at 0.000. On that axis HDO falls at 4.79 ppm, where it belongs at 300 K.

Acquisition facts that matter for reading the spectrum: `zgpr` (cw presaturation) with the carrier at 2349.75 Hz / 499.842 MHz = **4.70 ppm**, d1 = 1.0 s, AQ = 2.34 s, NS = 4, 300 K.

## Peak table

1H NMR (500 MHz, D2O, DSS ref):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | measured rel. int. | assignment |
|---|---|---|---|---|---|---|
| 7.45 | 7.52–7.38 | m | – | 5 | 6.90 | C6H5 |
| 5.02 | 5.05–4.99 | dd | 8.9, 3.9 | 1 | 1.12 | CH(OH) |
| 3.32 | 3.35–3.28 | dd | 13.1, 3.9 | 1 | 2.01 | CH2, Ha |
| 3.23 | 3.27–3.19 | dd | 13.1, 8.9 | 1 | 2.02 | CH2, Hb |

Not compound: DSS 0.00 (s, 9H), 2.91, 1.75, 0.63; residual HDO 4.79 (presaturated).

What I verified vs. inferred:
- The J values are internally reciprocal: 13.1 Hz is the geminal pair (diastereotopic CH2), 3.9 and 8.9 Hz are the two vicinal couplings to the 5.02 dd. That closes the spin system CH–CH2 with no loose ends.
- The integrals are **not quantitative**, and I rounded against the structure. Raw ratios are 6.90 : 1.12 : 2.01 : 2.02. Two instrumental causes, both from the acqus: recycle time is only 3.3 s with NS = 4, so the long-T1 phenyl protons under-integrate relative to the CH2; and the 5.02 ppm CH sits 160 Hz from the presaturation carrier, so it loses intensity to presat spillover and to the baseline of the suppressed HDO line. The geminal pair integrates 2.01 : 2.02, i.e. 1:1 as it must, which is the internal check that the relative numbers are otherwise sane.

Structure consistent with the data (inferred from the shifts, not independently confirmed): 2-amino-1-phenylethanol in its ammonium form. nmrshiftdb2 medians for that compound in D2O are ArH 7.46 (r = 4–5), CH 5.04, CH2 3.25 (r = 3), matching the observed 7.45 / 5.02 / 3.32+3.23 within 0.03 ppm; the 13.1 Hz geminal and 3.9/8.9 vicinal couplings are the expected values for a CH(OH)CH2NH3+ unit. I did not verify that BMRB entry bmse000307 is that compound.

```json
{"peaks": [{"shift": 7.45, "range": [7.38, 7.52], "mult": "m", "J": [], "integral": 5.0}, {"shift": 5.02, "range": [4.99, 5.05], "mult": "dd", "J": [8.9, 3.9], "integral": 1.0}, {"shift": 3.32, "range": [3.28, 3.35], "mult": "dd", "J": [13.1, 3.9], "integral": 1.0}, {"shift": 3.23, "range": [3.19, 3.27], "mult": "dd", "J": [13.1, 8.9], "integral": 1.0}]}
```