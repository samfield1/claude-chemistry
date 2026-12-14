**Spectrum** (processed in MestReNova: Advised Processing → autophase (ph0 −1.3, ph1 0.9) → auto Whittaker baseline → referenced on CDCl3 7.26):

![plot](/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185243/spectrum.png)

Checks: solvent confirmed as CDCl3 by the ¹³C satellites (±104.5 Hz) on the 7.260 singlet, so the reference is sound; the sharp line at −0.011 ppm is TMS/grease and I left the axis alone (the satellite-confirmed solvent line says the reference is already correct).

Integrals scaled so the five one-proton aromatic/olefinic lines = 1H each (no structure given, so this is the internal ratio, not an absolute H count).

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.14 | 8.19–8.11 | d | 9.8 | 1.1 |
| 7.58 | 7.62–7.56 | d | 2.4 | 0.9 |
| 7.11 | 7.14–7.08 | s (br) | – | 0.8 |
| 7.01 | 7.05–6.99 | dd | 2.4, 0.9 | 1.1 |
| 6.26 | 6.29–6.22 | d | 9.7 | 1.0 |
| 4.26 | 4.31–4.24 | s | – | 4.0 |
| −0.01 | 0.01–(−0.02) | s | – | 3.6 (TMS/grease, not compound) |

Notes: the 9.8 Hz pair at 8.14/6.26 is a cis-disubstituted enone-type CH=CH (coumarin/2-pyranone H4/H3). The 2.4 Hz d and the dd (2.4, 0.9) are a meta-coupled aromatic pair. The 4.26 singlet is an O/N–CH₃ or OCH₂; at 4 relative H it may be an overlapped CH₃ + CH or contain residual solvent, worth checking by ¹³C/HSQC. Mnova skipped the −0.01 line in its multiplet analysis; it is the reference singlet.

```json
{"peaks": [
 {"shift": 8.14, "range": [8.11, 8.19], "mult": "d", "J": [9.8], "integral": 1.0},
 {"shift": 7.58, "range": [7.56, 7.62], "mult": "d", "J": [2.4], "integral": 1.0},
 {"shift": 7.11, "range": [7.08, 7.14], "mult": "s", "J": [], "integral": 1.0},
 {"shift": 7.01, "range": [6.99, 7.05], "mult": "dd", "J": [2.4, 0.9], "integral": 1.0},
 {"shift": 6.26, "range": [6.22, 6.29], "mult": "d", "J": [9.7], "integral": 1.0},
 {"shift": 4.26, "range": [4.24, 4.31], "mult": "s", "J": [], "integral": 4.0},
 {"shift": -0.01, "range": [-0.02, 0.01], "mult": "s", "J": [], "integral": 3.6}
]}
```