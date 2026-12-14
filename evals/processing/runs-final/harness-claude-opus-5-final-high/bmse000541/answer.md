Integrals are scaled so the total is 48 H (the raw Mnova normalisation was to 46 H, from a first SMILES I wrote that was missing the C-18 methyl; I rescaled by 48/46.0 and rounded to whole H).

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Note |
|---|---|---|---|---|---|
| 3.58 | 3.63–3.53 | tt | 11.0, 4.8 | 1 | CH–OH, axial H-3 |
| 1.96 | 2.00–1.89 | m (br d) | ~12.6 (gem) | 1 | equatorial H |
| 1.80 | 1.86–1.74 | m | – | 2 | |
| 1.67 | 1.74–1.59 | m | – | 2 | |
| 1.45 | 1.59–1.30 | m | – | 10 | includes the OH (br, not resolved) |
| 1.07 | 1.30–0.81 | m | – | 25 | envelope + CH₃ d at ~0.90 and ~0.86 |
| 0.80 | 0.81–0.77 | s | – | 3 | angular CH₃ (C-19) |
| 0.64 | 0.68–0.53 | s (+ m) | – | 4 | angular CH₃ (C-18, 3H) + 1 shielded ring H |

Where I overrode the automated output:

- Mnova fitted the 1.67 multiplet as a "ddt, 3.5/12.8/27.2 Hz". A 27 Hz proton–proton coupling is not physical; it is a deconvolution artefact across an overlapped region. Same for the "dtd 5.8/9.4/13.1" at 1.80 and the "dt" at 1.96. All three are reported as `m`, with only the geminal coupling at 1.96 quoted as approximate.
- The stray fragments Mnova listed at 0.768 (0.22) and 0.672 (0.08) are shoulders of the two methyl singlets and were merged into them.
- Only the 3.58 tt has couplings I would quote in an SI.

Caveats: the 0.53–1.30 region carries ~29 of the 48 H in one envelope, so those integrals are good to roughly ±10%, not better. The OH is not visible as a discrete line; it is most likely under 1.30–1.59, which is why that region integrates ~0.5 H high. I did not run a ¹³C or any 2D experiment, so the structural assignment above is inference from the ¹H pattern alone.

```json
{"peaks": [{"shift": 3.58, "range": [3.53, 3.63], "mult": "tt", "J": [11.0, 4.8], "integral": 1.0}, {"shift": 1.96, "range": [1.89, 2.00], "mult": "m", "J": [12.6], "integral": 1.0}, {"shift": 1.80, "range": [1.74, 1.86], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.67, "range": [1.59, 1.74], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.45, "range": [1.30, 1.59], "mult": "m", "J": [], "integral": 10.0}, {"shift": 1.07, "range": [0.81, 1.30], "mult": "m", "J": [], "integral": 25.0}, {"shift": 0.80, "range": [0.77, 0.81], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.64, "range": [0.53, 0.68], "mult": "s", "J": [], "integral": 4.0}]}
```