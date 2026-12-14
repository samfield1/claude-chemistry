## Processing

One pass through MestReNova: Advised Processing (apodization/FT/zero-fill), automatic phase (ph0 0.5, ph1 0.2 — the FID was close to phased), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Referencing.** Mnova first referenced on the residual HDO line (4.614 → 4.790). The checks flagged a sharp, strong singlet (S/N ≈ 390) at 0.062 ppm — in D₂O that is the internal standard (DSS/TSP, nominally 0.00), not grease, and it does not drift with temperature the way HDO does. I re-referenced onto it (−0.062 ppm). All shifts below are on the DSS = 0.00 scale; add 0.062 if you want the HDO-referenced numbers.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191338/spectrum.png`
Processed document (carries Mnova's own solvent reference, so apply −0.062 if you reopen it): `…/1H-mnova-191338/processed.mnova`

## Peak table

1H NMR (500 MHz, D₂O, DSS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | raw GSD area, rel. |
|---|---|---|---|---|---|
| 6.95 | 6.98–6.91 | m (d-like, AA′ half) | ~8.2 | 2 | 1.26 |
| 6.86 | 6.89–6.84 | ddd | 8.2, 2.1, 0.6 | 2 | 0.84 |
| 4.88 | 4.91–4.85 | dd | 8.6, 4.3 | 1 | 0.18 |
| 3.26 | 3.29–3.23 | dd | 13.0, 4.3 | 1 | 0.96 |
| 3.20 | 3.23–3.16 | dd | 13.0, 8.6 | 1 | 1.00 |

Not compound: 0.00 (s, DSS/TMS internal standard); small lines at 4.33 and 2.89 (each <0.05 of a proton, impurity — the 2.89/4.33 pair looks like a minor related species, e.g. a 3-aryl-lactate/hydracrylate type contaminant); residual HDO at 4.79, presaturated.

## What the couplings say, and the integral caveat

- The spin system is unambiguous from J reciprocity: a CH at 4.88 (dd, 8.6/4.3) coupled to a **diastereotopic** CH₂ whose two protons appear at 3.26 (dd, 13.0/4.3) and 3.20 (dd, 13.0/8.6). Geminal 13.0 Hz, benzylic-type shifts. That is an Ar–CH₂–CH(X)– unit.
- The aromatic part is the classic para-disubstituted AA′BB′ pattern (ortho 8.2, meta 2.1, para 0.6 Hz resolved on the upfield half), both halves unusually upfield (6.95/6.86) — an electron-rich ring.
- Integrals are the weak part of this dataset and I did not take Mnova's raw areas at face value:
 - The 4.88 CH comes out at only 0.18 H. It is 0.09 ppm from the presaturated HDO line and is partly saturated. By its coupling partners it must be 1H.
 - The two aromatic multiplets come out 1.26 : 0.84 rather than 1 : 1, i.e. GSD is not deconvoluting the second-order AA′BB′ cleanly (inner-line intensity lost) and the integration windows are truncated. I assigned 2H + 2H from the multiplet structure. Note the raw 1.26 : 0.84 ≈ 3 : 2 would instead fit a monosubstituted ring (3H + 2H); the areas alone cannot settle this, but the resolved 2.1 Hz meta coupling on a 2H multiplet favours the para-disubstituted reading.
 - If you need quantitative integrals, rerun without presaturation (or with excitation sculpting) and integrate manually over wider windows.

```json
{"peaks": [{"shift": 6.95, "range": [6.98, 6.91], "mult": "m", "J": [8.2], "integral": 2.0}, {"shift": 6.86, "range": [6.89, 6.84], "mult": "ddd", "J": [8.2, 2.1, 0.6], "integral": 2.0}, {"shift": 4.88, "range": [4.91, 4.85], "mult": "dd", "J": [8.6, 4.3], "integral": 1.0}, {"shift": 3.26, "range": [3.29, 3.23], "mult": "dd", "J": [13.0, 4.3], "integral": 1.0}, {"shift": 3.20, "range": [3.23, 3.16], "mult": "dd", "J": [13.0, 8.6], "integral": 1.0}]}
```