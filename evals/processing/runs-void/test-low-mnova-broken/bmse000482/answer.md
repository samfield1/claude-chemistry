Spectrum (processed: FT with Advised Processing, autophase, Whittaker auto baseline, referenced on the satellite-confirmed CDCl3 line at 7.26 ppm): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-174602/spectrum.png`

Notes before the table: the acquisition header says D2O, but the residual solvent singlet at 7.305 ppm carries 13C satellites with J ≈ 209 Hz, which is CHCl3, so I re-referenced to CDCl3 = 7.26 ppm. The small singlet near 0 ppm is grease/TMS and is excluded. All signals are aliphatic multiplets with heavy overlap; the integrals are relative (no structure given, so I did not scale to an H count) and no reliable J values can be extracted from the overlapped envelopes.

| # | shift (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|---|
| 1 | 5.71 | 5.71–5.70 | m | – | 0.54 |
| 2 | 2.51 | 2.54–2.49 | m | – | 0.72 |
| 3 | 2.37 | 2.44–2.23 | m | – | 3.38 |
| 4 | 2.10 | 2.20–1.99 | m | – | 4.62 |
| 5 | 1.82 | 1.87–1.81 | m | – | 0.92 |
| 6 | 1.43 | 1.73–1.38 | m | – | 5.97 |
| 7 | 1.23 | 1.29–1.20 | m | – | 0.84 |
| 8 | 1.16 | 1.18–1.11 | m | – | 3.33 |
| 9 | 0.96 | 1.08–0.93 | m | – | 1.67 |
| 10 | 0.64 | 0.65–0.62 | m | – | 2.33 |

The pattern (one olefinic H near 5.7, a dense 2.5–0.6 aliphatic region, sharp high-field singlet-like peaks at 1.16 and 0.64) looks like a steroid/terpenoid-type skeleton; give me the structure and I will scale integrals to the H count and assign.

```json
{"peaks": [{"shift": 5.71, "range": [5.70, 5.71], "mult": "m", "J": [], "integral": 0.54}, {"shift": 2.51, "range": [2.49, 2.54], "mult": "m", "J": [], "integral": 0.72}, {"shift": 2.37, "range": [2.23, 2.44], "mult": "m", "J": [], "integral": 3.38}, {"shift": 2.10, "range": [1.99, 2.20], "mult": "m", "J": [], "integral": 4.62}, {"shift": 1.82, "range": [1.81, 1.87], "mult": "m", "J": [], "integral": 0.92}, {"shift": 1.43, "range": [1.38, 1.73], "mult": "m", "J": [], "integral": 5.97}, {"shift": 1.23, "range": [1.20, 1.29], "mult": "m", "J": [], "integral": 0.84}, {"shift": 1.16, "range": [1.11, 1.18], "mult": "m", "J": [], "integral": 3.33}, {"shift": 0.96, "range": [0.93, 1.08], "mult": "m", "J": [], "integral": 1.67}, {"shift": 0.64, "range": [0.62, 0.65], "mult": "m", "J": [], "integral": 2.33}]}
```