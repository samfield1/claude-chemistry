**Processed.** One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 1.5, ph1 3.0), full-auto Whittaker baseline, then referencing on the solvent.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212111/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212111/processed.mnova`

**Reference checks — no correction needed.** The residual CHCl₃ singlet at 7.260 ppm is confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz), so the solvent is CDCl₃ and the axis is right. The sharp singlet at −0.006 ppm (S/N 21600) is TMS, and its reading agrees with the satellite-confirmed solvent line to <0.01 ppm. I did not re-reference.

**Integral scale.** No structure was supplied, so integrals are scaled so that the seven cleanly resolved one-proton signals (5.57, 5.25, 3.02, 2.83, 2.62, 2.10, 1.87) average exactly 1.00 H. On that scale the compound integrates to ≈36 H. The crowded 0.9–1.8 ppm envelope is continuous, so those integers carry roughly ±0.5 H and the region boundaries are where the automated analysis put them.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.57 | 5.64–5.52 | dd | 15.2, 9.1 | 1 |
| 5.25 | 5.33–5.21 | dd | 15.2, 9.9 | 1 |
| 3.02 | 3.10–2.97 | ddd | 9.1, 7.5, 3.8 | 1 |
| 2.83 | 2.91–2.78 | m | – | 1 |
| 2.62 | 2.68–2.57 | dt | 13.1, 6.6 | 1 |
| 2.21 | 2.29–2.16 | m | – | 4 |
| 2.10 | 2.16–2.06 | m | – | 1 |
| 1.87 | 1.93–1.82 | ddd | 13.7, 6.3, 2.3 | 1 |
| 1.71 | 1.82–1.62 | m | – | 7 |
| 1.53 | 1.62–1.47 | m | – | 2 |
| 1.42 | 1.47–1.33 | m | – | 5 |
| 1.21 | 1.33–1.09 | m | – | 4 |
| 1.00 | 1.09–0.88 | m | – | 6 |
| 0.73 | 0.88–0.66 | m | – | 1 |

Not compound: 7.26 (s, residual CHCl₃), −0.01 (s, TMS).

**Where I overrode the automated table**

- 2.21 was labelled a singlet. A 4H "singlet" spanning 2.29–2.16 with that lineshape is an overlapped multiplet, not a methyl singlet; relabelled m.
- 1.21 was labelled "dddd, 12.0, 17.8, 24.3, 26.4". Couplings of 24 and 26 Hz are impossible for an sp³ CH₂; these are GSD artefacts from an overlapped envelope. Relabelled m, no J quoted.
- 2.83 and 2.10 were given as "td" with 4–10 Hz couplings that are not reciprocated by any partner. Both sit on the shoulder of neighbouring signals; reported as m.
- The 0.86 shoulder (0.16 H) was merged into the 0.88–0.66 multiplet rather than listed as its own peak.

**What the couplings say about the skeleton.** The 15.2 Hz coupling is reciprocal between 5.57 and 5.25: a *trans*-disubstituted alkene, each olefinic H further coupled to one methine (9.1 and 9.9 Hz). The 9.1 Hz at 5.57 is matched by the 9.1 Hz in the 3.02 ddd, so that methine is allylic and sits next to the alkene. The remaining ~30 H in the 0.7–2.3 ppm envelope with no signal downfield of 3.1 means no OH/OR-bearing carbinol H and no aromatic ring — a saturated polycyclic or long-chain hydrocarbon framework. If you tell me the compound I can scale the integrals to the exact H count and tighten the 0.9–1.8 assignments.

```json
{"peaks": [
  {"shift": 5.57, "range": [5.64, 5.52], "mult": "dd", "J": [15.2, 9.1], "integral": 1.0},
  {"shift": 5.25, "range": [5.33, 5.21], "mult": "dd", "J": [15.2, 9.9], "integral": 1.0},
  {"shift": 3.02, "range": [3.10, 2.97], "mult": "ddd", "J": [9.1, 7.5, 3.8], "integral": 1.0},
  {"shift": 2.83, "range": [2.91, 2.78], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.62, "range": [2.68, 2.57], "mult": "dt", "J": [13.1, 6.6], "integral": 1.0},
  {"shift": 2.21, "range": [2.29, 2.16], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 2.10, "range": [2.16, 2.06], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.87, "range": [1.93, 1.82], "mult": "ddd", "J": [13.7, 6.3, 2.3], "integral": 1.0},
  {"shift": 1.71, "range": [1.82, 1.62], "mult": "m", "J": [], "integral": 7.0},
  {"shift": 1.53, "range": [1.62, 1.47], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.42, "range": [1.47, 1.33], "mult": "m", "J": [], "integral": 5.0},
  {"shift": 1.21, "range": [1.33, 1.09], "mult": "m", "J": [], "integral": 4.0},
  {"shift": 1.00, "range": [1.09, 0.88], "mult": "m", "J": [], "integral": 6.0},
  {"shift": 0.73, "range": [0.88, 0.66], "mult": "m", "J": [], "integral": 1.0}
]}
```