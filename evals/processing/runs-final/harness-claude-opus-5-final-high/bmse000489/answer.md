## Processing

One pass in MestReNova from the Bruker FID (`zgpr`, 500 MHz, 4 scans): Advised Processing (apodisation/zero-fill/FT), automatic phase (ph0 +1.1, ph1 −0.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192647/spectrum.png`
(Mnova document, if you want to touch it up by hand: `…/1H-mnova-192647/processed.mnova`)

Two things in the raw data needed a decision, both resolved:

- **The header solvent is wrong.** `acqus` says D2O, but the spectrum has a singlet at 7.31 (raw axis) carrying ¹³C satellites of 209 Hz — that is ¹J(CH) of CHCl₃, not an aromatic CH (~160 Hz). Processed as CDCl₃. The `zgpr` presaturation at O1 = 2349.7 Hz (4.70 ppm) is a leftover water-presat parameter, not evidence of D2O.
- **Referencing.** Two independent internal markers agree: putting CHCl₃ at 7.260 leaves the sharp singlet at −0.007 ppm, i.e. TMS is where it should be. Both readings call for the same −0.05 ppm shift of the raw axis, so the ppm scale is solid to ±0.01. (My first corrective call applied the TMS shift *on top of* Mnova's CHCl₃ referencing and double-counted it; the table below is the single, consistent referencing.)

## Peak table

7.26 (CHCl₃) and −0.01 (TMS) are excluded as solvent/reference. No structure was supplied, so integrals are relative; I normalised the one clean sharp singlet at 0.67 ppm to 3.00 H (a methyl), which makes the whole spectrum sum to ~45 H and gives near-integer values elsewhere — give me the SMILES and I will rescale properly.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 2.32 | 2.43–2.20 | m | – | 3.0 |
| 2.02 | 2.11–1.93 | m | – | 2.9 |
| 1.81 | 1.85–1.78 | m | – | 0.9 |
| 1.68 | 1.71–1.66 | m | – | 0.9 |
| 1.53 | 1.64–1.44 | m | – | 3.9 |
| 1.31 | 1.44–1.18 | m | – | 9.0 |
| 1.01 | 1.18–0.79 | m | – | 20.5 |
| 0.72 | 0.75–0.69 | m | – | 1.0 |
| 0.67 | 0.69–0.60 | s | – | 3.0 |

Touch-ups I made to Mnova's automatic output: the 0.03-integral sliver it listed at 1.631 is a shoulder on the 1.53 envelope, so I merged it (1.10 + 0.03 → 3.9 H over 1.64–1.44); integrals rounded to 0.1 H.

**No J values are reported because none are extractable.** Every signal except the 0.67 singlet is an overlapped envelope 0.05–0.4 ppm wide at 500 MHz; Mnova's multiplet analysis returned no couplings for any of them, and I will not fit numbers to unresolved humps. If you need J for the 2.32 and 2.02 multiplets (the most likely to be resolvable dd/ddd), the spectrum is only 4 scans — a higher-S/N acquisition, or manual deconvolution in the saved .mnova, is the way to get them.

Inferred, not verified: the pattern — one sharp 3H singlet at 0.67, a ~20 H envelope at 0.8–1.2, ~6 H between 1.93 and 2.43, nothing at all downfield of 2.45 — reads as a saturated polycyclic (steroid-type) skeleton with a carbonyl and no olefinic or oxygenated CH. I did not identify the compound and there is no title file in the dataset to name it.

```json
{"peaks": [{"shift": 2.32, "range": [2.20, 2.43], "mult": "m", "J": [], "integral": 3.0}, {"shift": 2.02, "range": [1.93, 2.11], "mult": "m", "J": [], "integral": 2.9}, {"shift": 1.81, "range": [1.78, 1.85], "mult": "m", "J": [], "integral": 0.9}, {"shift": 1.68, "range": [1.66, 1.71], "mult": "m", "J": [], "integral": 0.9}, {"shift": 1.53, "range": [1.44, 1.64], "mult": "m", "J": [], "integral": 3.9}, {"shift": 1.31, "range": [1.18, 1.44], "mult": "m", "J": [], "integral": 9.0}, {"shift": 1.01, "range": [0.79, 1.18], "mult": "m", "J": [], "integral": 20.5}, {"shift": 0.72, "range": [0.69, 0.75], "mult": "m", "J": [], "integral": 1.0}, {"shift": 0.67, "range": [0.60, 0.69], "mult": "s", "J": [], "integral": 3.0}]}
```