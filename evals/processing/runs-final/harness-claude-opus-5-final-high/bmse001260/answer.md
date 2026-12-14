## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 = 2.0, ph1 = 0.0), full-auto Whittaker baseline, then referencing. 500 MHz, DMSO‑d6.

**Referencing check:** a sharp singlet at −0.020 ppm with S/N 84 is TMS, and the DMSO‑d6 line sits at 2.508 after solvent referencing. The two readings agree to 0.02 ppm, so the axis was put on TMS (+0.020 ppm applied). That is the right choice here — TMS is clearly present and is the better zero.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211405/spectrum.png`
Processed document (openable, phased/baselined, with the multiplet table): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211405/processed.mnova`

## Peak table

No structure was supplied, so integrals cannot be scaled to an H count. They are normalised to the clean dd at 7.83 ppm = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 8.17 | 8.22–8.07 | m | – | 2.48 | two overlapping lines, not resolved by GSD |
| 7.92 | 7.97–7.86 | m (likely d) | ~8 | 1.46 | shoulder on the 8.17 envelope |
| 7.83 | 7.86–7.75 | dd | 8.0, 1.7 | 1.00 | ortho + meta coupled |
| 7.71 | 7.75–7.66 | m | – | 0.15 | weak; Mnova skipped the fit |
| 5.62 | 5.65–5.53 | t | 5.6 | 0.59 | exchangeable (OH or NH) coupling to a CH2; I merged Mnova's stray 5.545 line into this multiplet — it is the triplet's own wing |
| 4.70 | 4.72–4.66 | m | – | 0.27 | broad, under-integrated |
| 3.38 | 3.38–3.27 | – | – | (0.68) | **HDO** — excluded from the compound list; any CH2 here is buried under it |
| 2.52 | 2.52–2.46 | – | – | (0.25) | **DMSO‑d6 residual** — excluded |

What I changed from the automated output: relabelled 3.38 as water and 2.52 as residual solvent, merged the 5.545 fragment into the 5.62 triplet, and flagged 7.92 as a probable doublet rather than a true multiplet.

Caveats worth stating: the aromatic lines sum to ≈5.1 relative units, consistent with 5 aromatic H, but the 8.17 envelope is not integer-resolved and 7.71 is barely above noise, so the aromatic count is 4–5 H, not certain. The 5.62 triplet (J = 5.6 Hz) implies a CH2 partner; it is not visible at 4.70 in the right ratio, which points to that CH2 sitting under the water peak at 3.3–3.4. If you give me the structure I will rescale the integrals to the H count and reconcile that region.

```json
{"peaks": [{"shift": 8.17, "range": [8.07, 8.22], "mult": "m", "J": [], "integral": 2.48}, {"shift": 7.92, "range": [7.86, 7.97], "mult": "d", "J": [8.0], "integral": 1.46}, {"shift": 7.83, "range": [7.75, 7.86], "mult": "dd", "J": [8.0, 1.7], "integral": 1.0}, {"shift": 7.71, "range": [7.66, 7.75], "mult": "m", "J": [], "integral": 0.15}, {"shift": 5.62, "range": [5.53, 5.65], "mult": "t", "J": [5.6], "integral": 0.59}, {"shift": 4.7, "range": [4.66, 4.72], "mult": "m", "J": [], "integral": 0.27}]}
```