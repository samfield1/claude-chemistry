## Processing

One pass in MestReNova: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 0.8°, ph1 3.0°), full-auto Whittaker baseline, then reference by solvent, GSD peak picking and automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210648/spectrum.png`
(processed document: `.../1H-mnova-210648/processed.mnova`)

**Checks I looked at, and what I did:**
- Solvent is CDCl3, confirmed independently of the header by the ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) flanking the 7.26 singlet. Reference left on the solvent line.
- There is a sharp singlet at −0.017 ppm (S/N ~9500). Read as TMS it would say the axis is off by −0.017 ppm; read as silicone grease (0.07), off by −0.087. The satellite-confirmed solvent line says the axis is correct. I kept the solvent reference and did **not** re-reference: a 0.017 ppm disagreement is within the usual TMS/CHCl3 concentration spread, and the satellite evidence is the harder one. That peak is excluded from the compound list.
- Integrals are relative (no structure supplied). The smallest resolved multiplets all land on 0.80–0.87 in Mnova units, so one proton = 0.85 units; on that scale every multiplet rounds to a whole H within ±0.1 and the total is **32 H**. Table below is scaled that way.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 3.62 | 3.69–3.57 | tt | 10.6, 4.7 | 1 |
| 3.24 | 3.31–3.18 | br s | – | 1 |
| 2.80 | 2.84–2.76 | br d | 12.0 | 1 |
| 2.71 | 2.76–2.66 | ddd | 14.9, 11.5, 3.2 | 1 |
| 2.50 | 2.56–2.43 | m | – | 2 |
| 2.38 | 2.43–2.33 | td | 11.6, 7.6 | 1 |
| 2.24 | 2.26–2.22 | s | – | 3 |
| 1.90 | 2.01–1.81 | m | – | 3 |
| 1.65 | 1.81–1.50 | m | – | 7 |
| 1.34 | 1.47–1.24 | m | – | 4 |
| 1.13 | 1.23–1.10 | m (3H s at 1.13 + 1H) | – | 4 |
| 1.00 | 1.05–0.95 | td | 14.3, 3.3 | 1 |
| 0.63 | 0.67–0.59 | s | – | 3 |

Changes I made to Mnova's automatic output: removed the −0.017 ppm line (TMS/grease, 0.23 units) from the compound list; relabelled 2.80 as a broad d and 3.24 as a broad s (likely exchangeable OH/NH — a D2O shake would settle it); relabelled the 1.13 region as a multiplet, since the 4 H integral means a 3 H methyl singlet sits on top of one skeletal proton, and Mnova's "s" label would be misleading; J values written large-to-small.

Structural reading, inferred not verified: three 3 H singlets (2.24, 1.13, 0.63 — 2.24 is in the N–CH3 window), an axial methine at 3.62 with a tt pattern (two ax–ax ~10.6, two ax–eq 4.7) typical of a 3-position carbinol/amine on a chair, four one-proton signals between 2.4 and 2.8 consistent with two N–CH2 groups, and a large saturated envelope at 1.0–2.0. That is the fingerprint of a saturated polycyclic amine/amino-alcohol, 32 H. I did not try to assign a specific structure from this one 1D.

```json
{"peaks": [
  {"shift": 3.62, "range": [3.57, 3.69], "mult": "tt", "J": [10.6, 4.7], "integral": 1.0},
  {"shift": 3.24, "range": [3.18, 3.31], "mult": "br s", "J": [], "integral": 1.0},
  {"shift": 2.80, "range": [2.76, 2.84], "mult": "br d", "J": [12.0], "integral": 1.0},
  {"shift": 2.71, "range": [2.66, 2.76], "mult": "ddd", "J": [14.9, 11.5, 3.2], "integral": 1.0},
  {"shift": 2.50, "range": [2.43, 2.56], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.38, "range": [2.33, 2.43], "mult": "td", "J": [11.6, 7.6], "integral": 1.0},
  {"shift": 2.24, "range": [2.22, 2.26], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 1.90, "range": [1.81, 2.01], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.65, "range": [1.50, 1.81], "mult": "m", "J": [], "integral": 7.0},
  {"shift": 1.34, "range": [1.24, 1.47], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 1.13, "range": [1.10, 1.23], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 1.00, "range": [0.95, 1.05], "mult": "td", "J": [14.3, 3.3], "integral": 1.0},
  {"shift": 0.63, "range": [0.59, 0.67], "mult": "s", "J": [], "integral": 3.0}
]}
```