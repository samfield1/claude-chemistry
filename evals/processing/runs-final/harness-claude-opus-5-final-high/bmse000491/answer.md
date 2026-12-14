## Processing

One point needed fixing: the acquisition header says **D2O**, but the spectrum has a singlet at 7.26 flanked by 13C satellites (J = 209 Hz) — that is residual **CHCl3**. I reprocessed with `solvent='CDCl3'`. The axis is then self-consistent two ways: the satellite-confirmed CHCl3 line sits at 7.260 and the sharp TMS singlet lands at −0.007 ppm (Δ 0.007 ppm, i.e. 3.5 Hz at 500 MHz — within peak-picking error). No further referencing applied.

Pipeline: Advised Processing (FT, window, zero-fill) → automatic phase (ph0 +0.8, ph1 0.0) → full-auto Whittaker baseline → solvent reference → GSD peak picking and automatic multiplet analysis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192635/spectrum.png`
Mnova document: `.../1H-mnova-192635/processed.mnova`

## Peak table

1H NMR (500 MHz, CDCl3): no signals downfield of 3.1 ppm other than solvent, so there is no olefinic or aromatic H in this sample. Integrals were scaled by taking the three upfield singlets as 3H each (they come out 2.91 : 3.17 : 3.07 raw), which puts the total at 16 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) |
|---|---|---|---|---|
| 3.07 | 3.09–3.03 | d (+ fine long-range) | 4.2, 1.4 | 1 |
| 1.94 | 2.04–1.84 | m | – | 4 |
| 1.72 | 1.76–1.67 | m (app. ddd) | ~6.3, 2.9, 1.4 | 1 |
| 1.61 | 1.64–1.56 | d | 9.5 | 1 |
| 1.34 | 1.36–1.31 | s | – | 3 |
| 1.29 | 1.31–1.22 | s | – | 3 |
| 0.93 | 0.95–0.89 | s | – | 3 |

Notes, separating what the data show from what I infer:

- Verified from the data: three 3H singlets (one quaternary methyl plus a gem-dimethyl pair), one downfield CH at 3.07 with only a 4.2 Hz vicinal coupling, and a 1H doublet at 1.61 with J = 9.5 Hz — a geminal-only doublet of that size is the signature of a bridging CH2 in a bicyclo[3.1.1] or [2.2.1] framework.
- Inferred, not proven: this pattern (3 Me singlets, H at 3.07 d J ≈ 4, bridge d J = 9.5, 4H envelope at 1.94) is what α-pinene oxide (2,3-epoxypinane, C10H16O, 16 H) gives in CDCl3. The 16 H total is consistent. I did not confirm the identity with a 13C or mass measurement, so treat it as a working assignment.
- Mnova labelled the 1.72 signal "tdd (1.4, 2.9, 6.3)"; I have downgraded it to a multiplet with apparent couplings, since the three-J fit on a partly overlapped 1H line is not reliable. The 1.4 Hz on the 3.07 signal is a long-range (W/allylic-type) coupling, so a chemist would write that line as a doublet, J = 4.2.
- The 1.34 and 1.29 singlets have slightly overlapping integration windows; their individual integrals carry roughly ±0.2 H of uncertainty, their sum is solid at 6 H.
- Excluded from the compound list: CHCl3 at 7.26 and TMS at 0.00.

```json
{"peaks": [{"shift": 3.07, "range": [3.03, 3.09], "mult": "d", "J": [4.2], "integral": 1.0}, {"shift": 1.94, "range": [1.84, 2.04], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.72, "range": [1.67, 1.76], "mult": "m", "J": [6.3, 2.9, 1.4], "integral": 1.0}, {"shift": 1.61, "range": [1.56, 1.64], "mult": "d", "J": [9.5], "integral": 1.0}, {"shift": 1.34, "range": [1.31, 1.36], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.29, "range": [1.22, 1.31], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.93, "range": [0.89, 0.95], "mult": "s", "J": [], "integral": 3.0}]}
```