## Processing

One `nmr_process` call did the FT/phase/baseline/reference. Its automatic multiplet analysis came back empty, which cannot be right, so I re-processed the FID myself in nmrglue to get a peak table (stating this because the automated route failed on the picking step, not the processing).

Processing applied: no group delay to remove (analog data, `GRPDLY` absent), 0.3 Hz exponential apodization, zero-fill 16k → 64k, FT, ACME automatic phase, Whittaker/polynomial baseline, axis referenced to the sharp DSS singlet at 0.000 ppm (HDO then falls at 4.84, as expected for D₂O). Acquisition from `acqus`: 400.13 MHz, SW 12.02 ppm, zg, NS 1, solvent D₂O.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190213/spectrum.png` (Mnova) and my annotated version with expansion at `spectrum_final.png` in the session directory.

## What is in the spectrum

Only **one** compound resonance. A full-range peak search down to S/N = 6 (main peak S/N ≈ 1400, so anything above ~0.5% of it would show) finds nothing else between 0 and 7.4 ppm.

- **7.72 ppm, sharp singlet**, FWHM 1.32 Hz, no resolved coupling.
- Two weak flanking lines at 7.452 and 7.976 ppm, separation 209.7 Hz, centred at 7.714, integrating to 0.8% of the main line: these are the **¹³C satellites** (¹J_CH ≈ 210 Hz), not a doublet or a second compound. They belong under the 7.72 singlet and are not separate peaks.
- 4.84 ppm: HDO (solvent).
- 0.00 ppm: DSS/TSP internal standard (its CH₂ multiplets at 0.6/1.8/2.9 are below the noise here, so the standard is very dilute — DSS:analyte integral ratio 0.036).

Integral is normalized to 1.00 H for the single compound signal; with one environment only, the absolute H count is not determinable from this spectrum alone.

| Shift (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 7.72 | 7.60–7.83 | s | – | 1.00 |
| 4.84 | 4.55–5.15 | s (br) | – | solvent, HDO — excluded |
| 0.00 | −0.12–0.12 | s | – | DSS reference — excluded |

Inference, not verified: a lone sp² singlet at 7.72 ppm in D₂O with ¹J_CH ≈ 210 Hz is characteristic of a CH flanked by two nitrogens (imidazole H-2 is ~7.7 ppm, ¹J_CH ≈ 208 Hz); formate is excluded by shift (8.4) and ¹J (195 Hz). I have no tool here to confirm the BMRB entry's identity, and the absence of the imidazole H-4/H-5 signal argues against plain imidazole, so treat this as a hypothesis only.

```json
{"peaks": [{"shift": 7.72, "range": [7.60, 7.83], "mult": "s", "J": [], "integral": 1.0}]}
```