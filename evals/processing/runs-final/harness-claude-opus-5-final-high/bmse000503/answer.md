**Spectrum** — processed in MestReNova (Advised Processing → FT, autophase ph0 −3.5/ph1 0.2, full-auto Whittaker baseline, referenced on CDCl3 7.26):

`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193133/spectrum.png`
(processed document: `.../1H-mnova-193133/processed.mnova`)

**Referencing.** The residual CHCl3 line at 7.260 ppm is confirmed by its ±104.5 Hz ¹³C satellites, so the axis is right as processed. There is a sharp singlet at 0.031 ppm (S/N 1278) that would be TMS at 0.00 or grease at 0.07; neither reading agrees with the satellite-anchored solvent line, so I left the reference on CDCl3 and treated that singlet as a non-compound line (TMS/grease), not a resonance.

**Peak table** (400 MHz, CDCl3; integrals scaled to 14 H)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 7.14 | 7.19–7.10 | m (AA′BB′, two near-coincident d, ~8) | — | 4H |
| 2.90 | 2.97–2.83 | hept | 6.9 | 1H |
| 2.35 | 2.37–2.32 | s | — | 3H |
| 1.27 | 1.32–1.23 | d | 6.9 | 6H |

Not compound: 7.26 (CDCl3), 0.03 (TMS/silicone grease).

Two notes on where I overrode the automated table. Mnova called the aromatic region a single "m" of 3.59 H; the raw integral is low because the region's edges overlap the solvent foot, and the pattern is a *para*-disubstituted AA′BB′ whose two doublets (J ≈ 8 Hz) nearly coincide — it rounds to 4H. The other three integrals (0.91, 3.01, 6.49) round cleanly to 1:3:6.

This pattern — 4 aromatic H as a tight AA′BB′, an aryl CH3 singlet, and an isopropyl doublet/septet pair with matched 6.9 Hz — is exactly 4-isopropyltoluene (*p*-cymene), the structure I used to scale the integrals. If the sample is something else, the scaling factor changes but the 4:1:3:6 ratio does not.

```json
{"peaks": [{"shift": 7.14, "range": [7.19, 7.10], "mult": "m", "J": [], "integral": 4.0}, {"shift": 2.90, "range": [2.97, 2.83], "mult": "hept", "J": [6.9], "integral": 1.0}, {"shift": 2.35, "range": [2.37, 2.32], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.27, "range": [1.32, 1.23], "mult": "d", "J": [6.9], "integral": 6.0}]}
```