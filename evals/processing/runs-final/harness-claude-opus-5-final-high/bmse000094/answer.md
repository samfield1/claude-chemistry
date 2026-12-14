**Processed spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190115/spectrum.png`
(Mnova document for hand touch-up: same folder, `processed.mnova`)

Processing applied: Advised Processing (window + FT + autophase, ph0 −0.6°, ph1 0.2°), full-auto Whittaker baseline, then referencing. The header solvent D2O is confirmed by the strong HDO line at 4.85 ppm, and there is a sharp singlet at −0.056 ppm (S/N 75) that in a D2O metabolite sample is the DSS/TSP internal standard; since HDO drifts with temperature I kept the DSS-based reference, shifting the axis +0.056 ppm so DSS sits at exactly 0.000.

**Peak table (400 MHz, D2O, DSS = 0.00)**

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.08 | 8.11–8.06 | s | – | 1.0 |
| 8.00 | 8.03–7.98 | s | – | 1.0 |

Non-compound lines, excluded: HDO 4.85 (solvent), 0.00 (DSS/TSP internal standard).

Notes, separating measured from inferred:
- Measured: the only compound resonances in the spectrum are two sharp singlets, raw relative areas 1.80 and 1.82, i.e. 1.00:1.01. I rounded them to 1H : 1H; no structure was supplied, so the absolute H count is not fixed by the data.
- Inferred: two uncoupled 1H singlets at 8.08/8.00 with no aliphatic signals is the pattern of a purine-type heteroaromatic (H-2 and H-8 of an adenine/hypoxanthine-like core). I am not asserting the identity of this BMRB sample from memory — give me the expected SMILES and I will scale the integrals to the H count and check the shifts against the database.
- No coupling constants are reportable: both lines are singlets at the achieved resolution, and no splitting survives GSD deconvolution.

```json
{"peaks": [{"shift": 8.08, "range": [8.06, 8.11], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.00, "range": [7.98, 8.03], "mult": "s", "J": [], "integral": 1.0}]}
```