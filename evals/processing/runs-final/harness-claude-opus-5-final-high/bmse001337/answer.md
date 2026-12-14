## Processing

One pass in MestReNova was enough: Advised Processing (group delay, apodization, FT), automatic phase (ph0 1.2°, ph1 3.2°), full-auto Whittaker baseline, then referencing. 500 MHz, DMSO-d6.

Referencing check: the residual DMSO-d5 quintet came in at 2.509 and was set to 2.500; a sharp singlet then sat at −0.004 with S/N 124, i.e. TMS. The axis was shifted +0.004 ppm so TMS = 0.000. The two readings agree to 0.004 ppm, so the scale is solid.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212418/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212418/processed.mnova`

## Peaks

No structure was supplied, so integrals are relative, normalised so that the clean one-proton multiplet at 1.18 reads 1.00. On that scale the dd at 5.52 is also 1.0, which suggests the scale is close to per-proton.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 5.52 | 5.58–5.48 | dd | 5.3, 2.5 | 1.0 |
| 3.87 | 3.96–3.82 | m | – | 3.9 |
| 3.35 | 3.38–3.34 | m | – | 5.3 |
| 2.41 | 2.49–2.34 | dd | 18.6, 8.0 | 1.9 |
| 2.19 | 2.26–2.17 | m (unresolved) | – | 2.1 |
| 2.06 | 2.17–1.97 | m | – | 6.7 |
| 1.92 | 1.97–1.87 | m | – | 1.9 |
| 1.60 | 1.74–1.48 | m | – | 3.7 |
| 1.18 | 1.26–1.11 | qt | 12.2, 6.4 | 1.0 |
| 0.78 | 0.84–0.73 | m (unresolved) | – | 2.9 |

Changes I made to Mnova's automatic output, and the caveats:

- **Removed** the 2.504 line (int 0.27): that is the residual DMSO-d5 quintet, not compound.
- **δ 3.35** almost certainly contains the HDO line of the DMSO (3.3–3.4), so its 5.3 is an upper bound on the compound's protons there. Don't use it for quantitation.
- **δ 2.19 and 0.78** were classified "s" by Mnova, but each spans 45–55 Hz, which is far too wide for a singlet at 500 MHz. They are unresolved multiplets (0.78 looks like a methyl doublet, J ≈ 6.5, poorly resolved). I relabelled both "m" rather than quote a J I cannot read off reliably.
- **δ 2.41** (J 18.6) is a geminal coupling, consistent with a CH2 next to a carbonyl or in a ring; the 8.0 is the vicinal partner.
- The 2.06/1.92 and 1.60 envelopes are overlapped ring/chain methylenes; the integrals there are region integrals, not individual protons.

If you tell me the structure, I can rescale every integral to whole protons and tighten the multiplicities on the 2.19 and 0.78 lines.

```json
{"peaks": [{"shift": 5.52, "range": [5.48, 5.58], "mult": "dd", "J": [5.3, 2.5], "integral": 1.0}, {"shift": 3.87, "range": [3.82, 3.96], "mult": "m", "J": [], "integral": 3.9}, {"shift": 3.35, "range": [3.34, 3.38], "mult": "m", "J": [], "integral": 5.3}, {"shift": 2.41, "range": [2.34, 2.49], "mult": "dd", "J": [18.6, 8.0], "integral": 1.9}, {"shift": 2.19, "range": [2.17, 2.26], "mult": "m", "J": [], "integral": 2.1}, {"shift": 2.06, "range": [1.97, 2.17], "mult": "m", "J": [], "integral": 6.7}, {"shift": 1.92, "range": [1.87, 1.97], "mult": "m", "J": [], "integral": 1.9}, {"shift": 1.60, "range": [1.48, 1.74], "mult": "m", "J": [], "integral": 3.7}, {"shift": 1.18, "range": [1.11, 1.26], "mult": "qt", "J": [12.2, 6.4], "integral": 1.0}, {"shift": 0.78, "range": [0.73, 0.84], "mult": "m", "J": [], "integral": 2.9}]}
```