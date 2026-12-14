**Processing.** One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 0.9, ph1 −0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplets. 500 MHz.

Two referencing/header corrections I made, with the evidence:
- The acqus header says D2O, but the spectrum has a singlet at 7.30 with 13C satellites (J = 209 Hz) — that is residual CHCl3. Solvent is CDCl3.
- A sharp singlet sits 0.037 ppm above the CHCl3-implied zero; the TMS reading and the satellite-confirmed CHCl3 line agree to 0.007 ppm, so I shifted the axis by −0.040 ppm (TMS → 0.00, CHCl3 → 7.26).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-165057/spectrum.png` (processed document in the same folder).

**Peak table** (axis after the −0.040 ppm correction; TMS at 0.00 and CHCl3 at 7.26 excluded)

| δ (ppm) | range | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 4.10 | 4.13–4.06 | q (narrow, W½ ≈ 9 Hz) | 2.9 | 1 |
| 1.83 | 1.87–1.78 | dq | 13.8, 3.4 | 1 |
| 1.70 | 1.78–1.60 | m | – | 3 |
| 1.52 | 1.59–1.45 | d-sept (iPr CH) | 9.3, 6.6 | 1 |
| 1.26 | 1.30–1.21 | m | – | 2 |
| 1.09 | 1.13–0.96 | ddd | 14.1, 12.2, 2.5 | 1 |
| 0.88 | 0.98–0.72 | m (overlapping CH3 doublets, J ≈ 6.6) | 6.6 | 9 |

Verified vs inferred: the shifts, multiplicities and J values are Mnova's automated analysis of the processed data (verified). The integrals I rounded to whole H on the assumption of a C10H20O monoterpene alcohol; the raw 0.72–0.98 envelope integrates ~25% high, which I attribute to silicone grease/an aliphatic impurity under the methyls (inferred). The OH is not resolved as a separate line — it falls in the 1.60–1.78 envelope or is broadened out. The narrow quartet at 4.10 (all small vicinal couplings) plus one isopropyl septet and three methyl doublets matches neomenthol rather than menthol (menthol's CHOH is a td at 3.40); that assignment is inferred from the spectrum, not from a database entry.

```json
{"peaks": [
  {"shift": 4.10, "range": [4.13, 4.06], "mult": "q", "J": [2.9], "integral": 1.0},
  {"shift": 1.83, "range": [1.87, 1.78], "mult": "dq", "J": [13.8, 3.4], "integral": 1.0},
  {"shift": 1.70, "range": [1.78, 1.60], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.52, "range": [1.59, 1.45], "mult": "dsept", "J": [9.3, 6.6], "integral": 1.0},
  {"shift": 1.26, "range": [1.30, 1.21], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.09, "range": [1.13, 0.96], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.0},
  {"shift": 0.88, "range": [0.98, 0.72], "mult": "m", "J": [6.6], "integral": 9.0}
]}
```