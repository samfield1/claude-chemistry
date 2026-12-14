## Processing

One pass in MestReNova on `./bmse000448/1H`:

- Advised Processing (window + FT + autoscale), automatic phase (ph0 0.6°, ph1 0.1°), full-auto Whittaker baseline.
- 500 MHz, D₂O (header solvent confirmed by the residual HDO line).
- Referencing: Mnova first set HDO to 4.790. There is a sharp singlet (S/N 233) at 0.028 ppm, which in a D₂O sample is DSS/TSP, not TMS. HDO drifts with temperature, DSS does not, so the axis was re-referenced to put that singlet at 0.000 (−0.028 ppm). HDO then falls at 4.762, which is sensible for ~25–27 °C.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191631/spectrum.png`
Processed document: `.../processed.mnova`

## Peak table

No structure was supplied, so the integrals are **relative**, normalised to the sharp aromatic singlet at 7.10 = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.82 | 7.84–7.78 | d | 1.2 | 0.99 |
| 7.10 | 7.12–7.07 | br s (d, partner of the 1.2 Hz) | – | 1.00 |
| 3.84 | 3.88–3.80 | dd | 12.0, 3.4 | 1.72 |
| 3.63 | 3.70–3.57 | m | – | 3.22 |
| 2.97 | 3.04–2.88 | m (two overlapping dd, ABX) | ≈15.1 (gem), ≈6.9 | 3.53 |

Not compound, removed from the list above:
- 4.76 (br s, 4.81–4.69): residual HDO. The three tiny "signals" Mnova flagged at 4.82, 4.69 and 3.81 are the shoulders of that line and of the 3.84 dd; I folded the 3.81 sliver (0.03) into the 3.84 dd.
- 1.16 (0.10 rel.): minor impurity, shift and size fit an ethanol CH₃ triplet.
- 0.00 (s): DSS/TSP internal standard.

Reading of the pattern (inferred, not verified — give me the structure and I'll rescale):
- Two 1H imidazole-type aromatic singlets with a 1.2 Hz long-range coupling (7.82 / 7.10) — a histidine-like heteroaromatic.
- The aliphatic block is internally 2.06 : 1.87 : 1.00 (2.97 : 3.63 : 3.84), i.e. a clean 2 : 2 : 1 (or 4 : 4 : 2) set. The 15.1 Hz geminal coupling at 2.97 and the 12.0 Hz geminal coupling at 3.84 mean both of those are diastereotopic CH₂ groups next to a stereocentre, with the CH buried in the 3.63 multiplet.
- Caveat: the aromatic/aliphatic ratio is not integral (aliphatics are ~1.7× what 1 : 1 : 2 : 2 : 1 would predict). Either the imidazole C–H positions are partly deuterated (they exchange in D₂O at basic pH), or the 3.57–3.70 envelope carries something besides the compound. The 3.63 "m" integral is the least trustworthy number here — it sits on the water-suppression wing.

```json
{"peaks": [{"shift": 7.82, "range": [7.84, 7.78], "mult": "d", "J": [1.2], "integral": 0.99}, {"shift": 7.10, "range": [7.12, 7.07], "mult": "br s", "J": [], "integral": 1.00}, {"shift": 3.84, "range": [3.88, 3.80], "mult": "dd", "J": [12.0, 3.4], "integral": 1.72}, {"shift": 3.63, "range": [3.70, 3.57], "mult": "m", "J": [], "integral": 3.22}, {"shift": 2.97, "range": [3.04, 2.88], "mult": "m", "J": [15.1, 6.9], "integral": 3.53}]}
```