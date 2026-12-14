**Processed:** `./bmse000861/1H` → 1H, 600 MHz, D2O. Advised Processing (FT, apodization, zero-fill), automatic phase (ph0 0.6, ph1 1.8), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203752/spectrum.png`
Mnova document (for hand touch-up): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203752/processed.mnova`

**Referencing.** The sample contains a sharp singlet (S/N 1820) at the far right, which in D2O is DSS/TSP; the axis is set on it (0.000 ppm). That shifted the axis +0.126 ppm relative to Mnova's HDO-based reference, putting the residual HDO at 4.92. I kept the DSS reference because HDO drifts with temperature and DSS does not.

**Peak table** (integrals normalized to the two aromatic protons = 1H each)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.13 | 8.15–8.12 | s | – | 1.00 | aromatic CH |
| 8.00 | 8.02–7.99 | s | – | 1.00 | aromatic CH |
| 4.92 | 4.93–4.90 | br s | – | (not integrated) | residual HDO — solvent |
| 1.95 | 1.98–1.92 | s | – | 0.13 | acetate impurity |
| 0.00 | 0.02–(−0.01) | s | – | 0.85 | DSS/TSP internal standard |

Notes, separating observation from inference:
- Both downfield lines are genuine singlets, no resolvable J; there is nothing between 2 and 4.8 ppm, so no sugar or aliphatic chain. Two 1:1 aromatic singlets with no other compound signals is the pattern of a purine-type heteroaromatic (e.g. hypoxanthine, δ ≈ 8.1/8.0 in D2O) — consistent, but I did not confirm the identity from the data given.
- The 1.95 and 0.00 lines are not part of the analyte: acetate and the shift standard. Mnova listed them as compound peaks; I moved them out.
- Integrals are from Mnova's automatic regions, rescaled by me; no structure was supplied, so absolute H counts rest on the 1:1 aromatic assumption.

```json
{"peaks": [{"shift": 8.13, "range": [8.12, 8.15], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.00, "range": [7.99, 8.02], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.92, "range": [4.90, 4.93], "mult": "br s", "J": [], "integral": null}, {"shift": 1.95, "range": [1.92, 1.98], "mult": "s", "J": [], "integral": 0.13}, {"shift": 0.00, "range": [-0.01, 0.02], "mult": "s", "J": [], "integral": 0.85}]}
```