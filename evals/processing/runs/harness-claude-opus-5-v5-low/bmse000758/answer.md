Processed in MestReNova: FT with advised processing, autophase (ph0 −1.3, ph1 0.9), full-auto Whittaker baseline, referenced on the CDCl3 singlet at 7.260 ppm (confirmed by its 13C satellites, ±104.5 Hz). The sharp singlet at −0.011 ppm is TMS/grease and the solvent reference says the axis is already correct, so I left the referencing alone and excluded that peak from the compound list.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183852/spectrum.png` (document `processed.mnova` in the same folder).

1H NMR (500 MHz, CDCl3), integrals normalised to the 1H aromatic doublets (no structure supplied, so this is a ratio not an absolute H count):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.14 | 8.19–8.11 | d | 9.8 | 1.0 |
| 7.58 | 7.62–7.56 | d | 2.4 | 1.0 |
| 7.11 | 7.14–7.08 | s (br) | – | 0.8 |
| 7.01 | 7.05–6.99 | dd | 2.4, 0.9 | 1.0 |
| 6.26 | 6.29–6.22 | d | 9.7 | 1.0 |
| 4.26 | 4.31–6.24 → 4.31–4.24 | s | – | 3.6 |

Notes, separating observation from inference: the 9.8 Hz AB pair at 8.14/6.26 is a cis-disubstituted ring alkene (coumarin H4/H3 pattern, drawn above); the 2.4 Hz doublet and the 2.4/0.9 dd are a meta-coupled aromatic pair; the 4.26 singlet (~3H) is an O/N–CH3 on an electron-poor position or an OCH2. δ 4.26 is too downfield for a plain aryl OMe (3.85–3.95), so I would not call it that without a 13C. −0.011 ppm (6.8 rel.) is TMS/silicone grease, not compound.

```json
{"peaks": [
 {"shift": 8.137, "range": [8.11, 8.19], "mult": "d", "J": [9.8], "integral": 1.0},
 {"shift": 7.583, "range": [7.56, 7.62], "mult": "d", "J": [2.4], "integral": 1.0},
 {"shift": 7.107, "range": [7.08, 7.14], "mult": "s", "J": [], "integral": 0.8},
 {"shift": 7.013, "range": [6.99, 7.05], "mult": "dd", "J": [2.4, 0.9], "integral": 1.0},
 {"shift": 6.255, "range": [6.22, 6.29], "mult": "d", "J": [9.7], "integral": 1.0},
 {"shift": 4.262, "range": [4.24, 4.31], "mult": "s", "J": [], "integral": 3.6}
]}
```