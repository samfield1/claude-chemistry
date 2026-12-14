## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −5.2, ph1 +2.4), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Reference checks, both agreeing, so I left the axis alone:
- residual CHCl₃ at 7.260 ppm, confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz);
- TMS singlet lands at 0.001 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203017/spectrum.png` (processed document in the same folder).

## Peak table

The pattern is 2 olefinic H / 4 allylic H / isopropyl CH septet / vinyl CH₃ / 6H doublet, i.e. γ-terpinene (1-methyl-4-isopropylcyclohexa-1,4-diene, C₁₀H₁₆, 16 H) — that assignment is inferred from the spectrum, not independently verified against the BMRB entry.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 5.44 | 5.50–5.38 | m (br) | ~1.6 (allylic) | 2 | H-2, H-5 (=CH) |
| 2.60 | 2.71–2.54 | m (br) | — | 4 | H-3, H-6 (2 × allylic CH₂) |
| 2.20 | 2.27–2.14 | sept | 6.9 | 1 | CH(CH₃)₂ |
| 1.67 | 1.74–1.62 | s (br) | — | 3 | C1–CH₃ |
| 1.01 | 1.08–0.98 | d | 6.9 | 6 | CH(CH₃)₂ |

Touch-ups I made to Mnova's automatic output:
- Integrals rounded to whole H against the 6H doublet. Mnova's raw numbers normalise to 1.46 H for the olefinic signal and 0.77 H for the septet because it cut the ranges too tight (5.47–5.41 for a broad olefinic multiplet) and because the septet wings overlap the 2.6 ppm envelope. Widening the olefinic window to 5.50–5.38 recovers 2 H; the CH₂ (3.95), CH₃ (2.93) and CH (6.00) integrals were already correct.
- Mnova labelled the olefinic signal "dq, 1.6/3.2 Hz". It is a broadened, higher-order allylic multiplet (the two vinyl H are near-isochronous and couple to CH₂ and CH₃ over 4 bonds); I report it as a broad m with ~1.6 Hz allylic coupling rather than a true dq.
- Removed from the compound list: 0.00 (TMS, internal standard), 1.24 (aliphatic grease/alkane impurity, 0.3 H), 7.12 (0.1 H impurity, next to the CDCl₃ line).

```json
{"peaks": [{"shift": 5.44, "range": [5.50, 5.38], "mult": "m", "J": [1.6], "integral": 2.0}, {"shift": 2.60, "range": [2.71, 2.54], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.20, "range": [2.27, 2.14], "mult": "sept", "J": [6.9], "integral": 1.0}, {"shift": 1.67, "range": [1.74, 1.62], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.01, "range": [1.08, 0.98], "mult": "d", "J": [6.9], "integral": 6.0}]}
```