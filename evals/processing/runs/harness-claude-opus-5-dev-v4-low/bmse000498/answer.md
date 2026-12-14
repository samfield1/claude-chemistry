**Processed** (Mnova: Advised Processing → autophase ph0 0.9/ph1 −0.1 → Whittaker auto baseline). Two reference notes, resolved: the header says D2O but the residual line at 7.26 carries 13C satellites (J = 209 Hz), so the solvent is **CDCl3**; TMS and the satellite-confirmed CDCl3 line agree that the raw axis was +0.037 ppm high, so I applied that single shift (the second run double-corrected by a further −0.044 — the numbers below have it added back).

![spectrum](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170337/spectrum.png)

The pattern (1H "q" at 4.11 with only small couplings, 1.5 dhept isopropyl, 9H of methyls at 0.86–0.92) is that of a menthol-type C10H20O with an **equatorial OH / axial H — i.e. neomenthol**, not menthol (whose CHOH is a td at 3.4, J ≈ 10, 4). Integrals are scaled to CHOH = 1.00.

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 4.11 | 4.13–4.06 | q (narrow, W½ ≈ 6 Hz) | 2.9 | 1.0 (CHOH) |
| 1.84 | 1.87–1.78 | dq | 13.8, 3.4 | 1.0 |
| 1.70 | 1.78–1.60 | m | – | 3.2 (incl. OH) |
| 1.52 | 1.59–1.45 | d-sept | 9.3, 6.6 | 1.0 (CH(CH3)2) |
| 1.24 | 1.31–1.21 | m | – | 2.0 |
| 1.09 | 1.13–1.04 | ddd | 14.1, 12.2, 2.5 | 1.0 |
| 0.89 | 0.98–0.80 | m (overlapping d's + CH) | ~6.8 | 9.9 |

Removed from the compound list: TMS at 0.00 (very intense, overlaps the high-field edge of the 0.89 cluster, which is why its raw relative integral was 12.7) and CDCl3 at 7.26. The two "skipped" signals Mnova listed at 1.27 and 0.96 are shoulders of the 1.24 and 0.89 multiplets, merged above.

```json
{"peaks": [{"shift": 4.11, "range": [4.13, 4.06], "mult": "q", "J": [2.9], "integral": 1.0}, {"shift": 1.84, "range": [1.87, 1.78], "mult": "dq", "J": [13.8, 3.4], "integral": 1.0}, {"shift": 1.70, "range": [1.78, 1.60], "mult": "m", "J": [], "integral": 3.2}, {"shift": 1.52, "range": [1.59, 1.45], "mult": "dsept", "J": [9.3, 6.6], "integral": 1.0}, {"shift": 1.24, "range": [1.31, 1.21], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.09, "range": [1.13, 1.04], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.0}, {"shift": 0.89, "range": [0.98, 0.80], "mult": "m", "J": [6.8], "integral": 9.9}]}
```