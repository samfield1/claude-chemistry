## Processing

One `nmr_process` run was enough (Bruker 1H, 400 MHz, D2O).

- Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −0.7°, ph1 0.2°), full-auto Whittaker baseline.
- Referencing: the header solvent D2O is confirmed by the strong HDO line at 4.84 ppm. HDO is temperature-dependent, so the axis was set on the sharp internal-standard singlet (DSS/TSP, S/N 94) at 0.000 ppm; this shifted the axis by +0.048 ppm relative to the HDO-based reference.
- Peak picking, classification and multiplet analysis: Mnova automatic (GSD).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190835/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190835/processed.mnova`

## Peak table

Only two compound resonances are present. Integrals normalized to the 7.64 singlet = 1.00 (raw ratio 0.94 : 2.82 = 1 : 3.00).

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.64 | 7.66–7.61 | s | – | 1.00 |
| 2.45 | 2.47–2.42 | s | – | 3.00 |

Not compound signals, removed from the table:

- 4.86–4.70, total ≈22 (relative): residual HDO. Mnova split this into three "multiplets" (4.84 m, 4.81 s, 4.73 s); they are one solvent line plus its baseline shoulders, not separate species.
- 0.000 s: DSS/TSP internal standard (reference line).

Notes and caveats:

- No couplings are resolved on either line; both are clean singlets at this digital resolution, so no J values are reportable.
- The 1 : 3 ratio of a lone downfield singlet to a 2.45 ppm methyl is what a methyl-substituted heteroaromatic (ArH + ArCH3) looks like. I did not try to identify the compound from the BMRB entry number, and I have no tool here to resolve bmse000288 to a structure, so that is an inference from two signals, not an assignment.
- Anything resonating between roughly 4.7 and 4.9 ppm would be buried under HDO and could not be detected in this experiment; if the molecule is expected to have a CH there, run with presaturation or at a different temperature.
- Integrals are scaled to the aromatic singlet rather than to a total H count, since the structure was not supplied.

```json
{"peaks": [{"shift": 7.64, "range": [7.61, 7.66], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.45, "range": [2.42, 2.47], "mult": "s", "J": [], "integral": 3.0}]}
```