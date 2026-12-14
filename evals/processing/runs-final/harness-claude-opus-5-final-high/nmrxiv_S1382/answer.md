## Processing

One `nmr_process` run in MestReNova did it: Advised Processing (FT with the group-delay/digital-filter handling, window, zero-fill), automatic phase (ph0 −3.5, ph1 +0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213212/spectrum.png`
(processed document: `.../processed.mnova`)

Two things about this dataset you should know before reading the table:

- **It is a narrow-window acquisition.** From `acqus`: SFO1 500.132 MHz, O1 2000 Hz, SW 4.034 ppm → the acquired window is only **1.98–6.02 ppm**. Nothing outside that range exists in the data, so the absence of aromatic/OH/alkyl signals is an acquisition limit, not a result.
- **The solvent reference is unverified, and unavoidably so.** The header says CDCl3, but 7.26 ppm lies outside the acquired window, and a 0 ppm TMS/DSS line would too. So no solvent or standard line is available to reference against; the axis is the spectrometer's own SR/lock calibration (lock set at 7.24 ppm). The shift pattern (one doublet at 4.90 with J ≈ 3.6 Hz plus a 3.4–3.9 envelope, experiment name `dd_lj_agal`) looks like a sugar/glycoside in an aqueous or protic solvent rather than CDCl3. Treat shifts as ±0.02 ppm systematic until you confirm against a known line.
- **Integrals are relative** (no structure given, so no scaling to an H count). The four resolved multiplets each come out at 0.93–1.01, so I set them to 1H; the two broad envelopes are then 11.4 H and 5.7 H of overlapped protons, i.e. more than one spin system (or more than one component) in the sample.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 4.90 | 4.92–4.87 | d | 3.6 | 1.0 |
| 3.87 | 3.91–3.84 | m | – | 1.0 |
| 3.71 | 3.74–3.69 | m | – | 1.0 |
| 3.66 | 3.69–3.62 | dd | 10.1, 3.7 | 1.0 |
| 3.56 | 3.62–3.49 | m (envelope) | – | 11.4 |
| 3.43 | 3.48–3.40 | m (envelope) | – | 5.7 |

Changes I made to Mnova's automatic output:

- 3.71: Mnova called it "q, J = 1.1 Hz". A 1.1 Hz quartet is a fitting artefact on an unresolved line; reported as m.
- 3.43: Mnova's "dd, J = 0.7, 4.8" is likewise not real for a 5.7 H envelope; reported as m. If this sample is a methyl glycoside, an OMe singlet sits under this envelope — worth checking by expansion.
- 3.66: J values ordered large-to-small. The 3.7 Hz here is reciprocal with the 3.6 Hz of the 4.90 doublet, so those two protons are vicinal partners (consistent with an α-configured anomeric H1/H2 pair, J1,2 ≈ 3.7, J2,3 ≈ 10.1).
- No line in the table is assignable as solvent, water or grease, so all six are kept as compound signals.

```json
{"peaks": [{"shift": 4.90, "range": [4.87, 4.92], "mult": "d", "J": [3.6], "integral": 1.0}, {"shift": 3.87, "range": [3.84, 3.91], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.71, "range": [3.69, 3.74], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.66, "range": [3.62, 3.69], "mult": "dd", "J": [10.1, 3.7], "integral": 1.0}, {"shift": 3.56, "range": [3.49, 3.62], "mult": "m", "J": [], "integral": 11.4}, {"shift": 3.43, "range": [3.40, 3.48], "mult": "m", "J": [], "integral": 5.7}]}
```