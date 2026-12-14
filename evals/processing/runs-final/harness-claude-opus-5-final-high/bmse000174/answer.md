## Processing

One `nmr_process` run in MestReNova did it: Advised Processing (zero-fill, exponential apodization, FT), automatic phase (ph0 −0.5, ph1 +0.2), full-auto Whittaker baseline, then referencing.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190437/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190437/processed.mnova`

Acquisition facts from `acqus`, not assumed: Bruker 400.13 MHz (SFO1 400.1319), `zg`, **NS = 1**, SW 12.02 ppm, D2O, 306 K.

Referencing: there is a sharp singlet at 0.00 (S/N 74), i.e. DSS/TSP, and a strong HDO line at 4.82. The axis is set on the silyl singlet (0.000), which is the right choice here because HDO drifts with temperature; the two references disagree by only 0.025 ppm, which is within that drift at 306 K.

## Peak table

Integrals are relative (no structure given), normalized so the 8.07 doublet = 2.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 8.07 | 8.10–8.01 | d | 9.0 | 2.00 |
| 7.57 | 7.68–7.46 | m (composite) | — | 4.27 |
| 2.18 | 2.21–2.14 | s | — | 6.15 |

Not compound: 4.82 (HDO), 0.00 (DSS/TSP internal standard).

What I verified versus what I infer:

- Verified: shifts, ranges, the 9.0 Hz splitting on the 8.07 line, and the relative areas, all from the processed data.
- Inferred: the 7.68–7.46 envelope is more than one multiplet. Its area is ~4.3 against 2.0 for the 8.07 doublet, and its width (88 Hz) is too large for a single aryl multiplet. With NS = 1 the GSD fit cannot split it reliably, so I left it as one region rather than invent two triplets. If you need it resolved, reacquire with 8–16 scans (and presaturation on HDO at 4.82, which sits close enough to pull the baseline under the aromatics).
- Caution on the 2.18 singlet: that is exactly where acetone falls in D2O (2.22). A 6H singlet at 2.18 with no other aliphatic signal is as consistent with residual acetone as with a gem-dimethyl or two equivalent acetyl groups. I kept it in the compound list because I cannot name it as a known contaminant from one scan; tell me the sample and I will reassign.
- The 9.0 Hz coupling reads as a *para*-disubstituted ring (ortho J 8–9), but then the 4.3H envelope at 7.57 does not belong to the same ring, so this looks like more than one species in the tube. I did not attempt a structure assignment.

```json
{"peaks": [{"shift": 8.07, "range": [8.01, 8.10], "mult": "d", "J": [9.0], "integral": 2.0}, {"shift": 7.57, "range": [7.46, 7.68], "mult": "m", "J": [], "integral": 4.27}, {"shift": 2.18, "range": [2.14, 2.21], "mult": "s", "J": [], "integral": 6.15}]}
```