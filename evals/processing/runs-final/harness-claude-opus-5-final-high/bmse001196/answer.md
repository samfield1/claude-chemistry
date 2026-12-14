## Processing

One pass in MestReNova (Advised Processing → FT/apodization, automatic phase ph0 1.4 / ph1 3.0, full‑auto Whittaker baseline, reference by solvent), then GSD peak picking and automatic multiplet analysis.

- 500 MHz, DMSO‑d6. Solvent confirmed independently of the header: CHD₂ quintet at 2.507 ppm (J = 1.9 Hz).
- TMS is present and sharp (S/N 10822) at 0.000 ppm; the axis is referenced on it (+0.007 ppm vs. the DMSO reading, i.e. the two agree to within 7 ppb).
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210758/spectrum.png`
- Processed document (open to inspect by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210758/processed.mnova`

## Peak table

Integrals are relative, normalised to the 6.34 doublet = 1.00 (no structure was supplied, so there is no absolute H scale).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 9.10 | 9.15–9.07 | s (br) | – | 1.09 |
| 8.04 | 8.06–8.02 | s | – | 0.74 |
| 6.34 | 6.36–6.32 | d | 0.7 | 1.00 |
| 5.69 | 5.74–5.65 | t | 6.1 | 1.15 |
| 4.29 | 4.32–4.26 | dd | 6.1, 0.9 | 2.87 |

Not compound: 3.37 (HDO) and 2.507 (DMSO‑d6, CHD₂ quintet, J 1.9). Mnova's multiplet analysis skipped both, consistent with them being solvent/water rather than signals.

What the couplings say, and where I would not trust the numbers:

- 4.29 and 5.69 share J = 6.1 Hz: an N–H (or O–H) triplet coupled to an adjacent CH₂. The extra 0.9 Hz on the CH₂ is reciprocal to the 0.7 Hz on 6.34, i.e. a long‑range (allylic/homoallylic‑type) coupling from the CH₂ to that single vinyl/heteroaryl H. So the fragment is H–C=C…CH₂–NH, with the NH exchangeable.
- 9.10, 8.04 and 5.69 all look exchangeable (9.10 is broad, 8.04 integrates low at 0.74). Exchangeable integrals in DMSO with residual water are not quantitative; do not read 0.74 as a fractional proton.
- 4.29 measures 2.87 relative units. A CH₂ at this position should be 2H; the excess is most likely integration into the rising water foot at 3.37, or a second coincident 1H signal (e.g. an OH) hidden under it. If you tell me the structure I will re‑run with `smiles` so the integrals are scaled to the H count and this is resolved.

```json
{"peaks": [{"shift": 9.102, "range": [9.07, 9.15], "mult": "s", "J": [], "integral": 1.09}, {"shift": 8.041, "range": [8.02, 8.06], "mult": "s", "J": [], "integral": 0.74}, {"shift": 6.338, "range": [6.32, 6.36], "mult": "d", "J": [0.7], "integral": 1.0}, {"shift": 5.692, "range": [5.65, 5.74], "mult": "t", "J": [6.1], "integral": 1.15}, {"shift": 4.292, "range": [4.26, 4.32], "mult": "dd", "J": [6.1, 0.9], "integral": 2.87}]}
```