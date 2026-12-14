## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase ph0 = 0.7/ph1 = 0.0, full-auto Whittaker baseline), then referencing. Two corrections were needed:

- **Solvent.** The acqus header says D2O, but the 7.30 ppm singlet carries 13C satellites at ±104.5 Hz (J = 209 Hz) — that is residual CHCl3, not HDO. Reprocessed as CDCl3 and referenced CHCl3 → 7.260 ppm. The satellite-confirmed line then sits exactly at 7.26.
- **TMS.** A sharp singlet (S/N ~1660) lands at 0.013 ppm after solvent referencing. The satellite-confirmed CHCl3 reference is self-consistent, so I kept the solvent reference and did not shift the axis by a further 13 ppb; treat ±0.01 ppm as the referencing uncertainty.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-162728/spectrum.png` (processed document `processed.mnova` in the same folder).

I also checked the one suspicious feature of the automatic analysis: the unpicked window between 1.78 and 1.42 ppm. It contains no local maximum above 3% of the tallest line (0.28 H of integral there is baseline roll), so no multiplet was missed. Integrals below are scaled so the clean methyl doublet at 0.89 = 3 H.

## Peak table

1H NMR (500 MHz, CDCl3)

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 2.33 | 2.37–2.28 | ddd | 12.9, 4.0, 2.2 | 1H |
| 2.06 | 2.17–1.98 | m | – | 3H |
| 1.87 | 1.98–1.78 | m | – | 2H |
| 1.35 | 1.42–1.26 | m | – | 2H |
| 0.98 | 1.01–0.93 | m (CH3 d, J ≈ 6.4, at 1.00) | 6.4 | 3H |
| 0.89 | 0.93–0.85 | d | 6.9 | 3H |
| 0.83 | 0.85–0.80 | d | 6.8 | 3H |

Not compound peaks: 7.26 (s, CHCl3), 0.01 (s, TMS).

Caveats worth having on the record:

- The 1.98 ppm boundary between the 2.06 and 1.87 multiplets is arbitrary — they are one continuous envelope from 2.17 to 1.78 integrating to 5.2 H. Quote it as "2.17–1.78 (m, 5H)" if you prefer not to split it.
- Measured integrals before rounding were 0.85, 2.68, 2.49, 1.73, 3.03, 3.00, 3.02 (methyl-normalised), i.e. 17 H total. Broad multiplets with tight integration windows typically read 10–15% low, so a true 18 H molecule is fully compatible with this.
- Mnova classified the 0.98 signal as "m". Its line positions give a 6.4 Hz doublet centred at 1.00, but the integration window (0.08 ppm = 40 Hz) is wider than a 6.4 Hz doublet, so there is probably minor overlap on its upfield edge. I left the label as "m" rather than over-claiming.

**Inference, not verified:** three CH3 doublets (9H), no olefinic/heteroatom-bound H, and a 1H ddd at 2.33 with a 12.9 Hz geminal coupling (α-CH2 of a ketone, equatorial proton) point to a menthone-type C10H18O, i.e. 2-isopropyl-5-methylcyclohexan-1-one. You did not ask for an ID and I have not confirmed it against a reference spectrum or a 13C/HRMS.

```json
{"peaks": [{"shift": 2.33, "range": [2.37, 2.28], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.06, "range": [2.17, 1.98], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.87, "range": [1.98, 1.78], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.35, "range": [1.42, 1.26], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.98, "range": [1.01, 0.93], "mult": "m", "J": [6.4], "integral": 3.0}, {"shift": 0.89, "range": [0.93, 0.85], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.83, "range": [0.85, 0.80], "mult": "d", "J": [6.8], "integral": 3.0}]}
```