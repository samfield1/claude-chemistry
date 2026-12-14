## Processing

One `nmr_process` run (MestReNova): Advised Processing → autophase (ph0 −0.5, ph1 +0.3) → full‑auto Whittaker baseline → solvent reference → GSD peak picking + automatic multiplets. 400 MHz, D2O, `zg`, NS = 1, TD = 32768 (16k complex), SW = 12.02 ppm, AQ ≈ 3.4 s.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185815/spectrum.png`
Processed document: `…/1H-mnova-185815/processed.mnova`

**Referencing.** The header solvent is confirmed by the data (one huge HDO line). There is a sharp 0.84 Hz singlet at the bottom of the spectrum which the tool identified as the DSS/TSP internal standard and used as reference (HDO drifts with temperature, the standard does not). I kept that choice: standard = 0.000, which puts HDO at 4.84. For comparison, referencing HDO to 4.79 instead would put the compound peak at 7.55 rather than 7.60 — a 0.05 ppm systematic uncertainty on all shifts.

**One correction I made, and you should know about it.** My independent FT of the FID initially came out mirrored about the carrier (4.700 ppm), which made the compound line appear at 1.93 ppm. After applying the Bruker spectrum reversal, my peak positions reproduce Mnova's exactly (HDO 4.711, compound 7.472, standard −0.127 on the unreferenced axis; +0.079 solvent shift +0.047 standard shift = Mnova's 7.599). Mnova's axis is the correct one; 1.93 ppm is an artifact of my first pass, not a real peak.

## Peak table

Only **one** compound resonance is present above noise (noise sd gives S/N ≈ 890 for it; everything else in the 0.4–0.6 % height range is noise). Integrals are relative — with no structure given I normalised the single compound signal to 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 7.60 | 7.63–7.56 | s | – (fwhm 1.1 Hz, no resolved J) | 1.00 | compound |
| 4.84 | – | s (br, very intense) | – | not integrated | HDO |
| 0.00 | – | s | – | not integrated | DSS/TSP internal standard (fwhm 0.8 Hz) |

Caveats worth having on record:
- The singlet carries a small shoulder 3.2 Hz downfield at ~4 % of the peak height (7.61 ppm on the referenced axis). It is above noise but one‑sided and far too close for a 13C satellite; I treat it as a lineshape/truncation artefact or a trace impurity, and the 7.63–7.56 window includes it. It is not a 3.2 Hz doublet partner — intensities are 100:4.
- The 4.5–5.1 ppm window is unusable: a single‑scan unsuppressed HDO line dominates there, so a compound resonance hidden under it cannot be excluded.
- A single sharp aromatic-region singlet with nothing else means either a molecule with one proton environment, or a molecule whose remaining protons are exchangeable (lost to D2O) or buried under HDO. I did not try to identify the compound from one line.

```json
{"peaks": [{"shift": 7.60, "range": [7.56, 7.63], "mult": "s", "J": [], "integral": 1.0}]}
```