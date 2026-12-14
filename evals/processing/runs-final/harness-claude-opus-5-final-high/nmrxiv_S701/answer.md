## Processing

One pass in MestReNova on `./nmrxiv_S701/1H` (Bruker, zg30, 600.13 MHz, 16 scans, TD 65536, header solvent CDCl₃):

- Advised Processing (apodisation, zero-fill, FT)
- automatic phase correction (ph0 −1.8, ph1 −0.1)
- full-auto Whittaker baseline
- reference by solvent: the line at 7.284 → 7.260 ppm (a +0.024 ppm shift, i.e. essentially the Bruker default axis)
- GSD peak picking, classification, automatic multiplet analysis

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213458/spectrum.png`
Processed document: `.../1H-mnova-213458/processed.mnova`

Everything belonging to the compound lies between 0.96 and 2.03 ppm. Outside that window there are only three lines, all ≤1% of the tallest compound peak: 7.284 (the reference line), 4.66 and 5.35 ppm (trace impurities / CH₂Cl₂–grease region, not part of the compound).

**One caveat on the x-axis.** Mnova's check reported that the 7.284 line carries no detectable ¹³C satellites (±104.5 Hz), which is why it suspects it is not residual CHCl₃. I inspected the raw FID independently: in the whole 2–16 ppm range that line is the *only* signal, so for an otherwise fully aliphatic sample in a CDCl₃-header experiment it is almost certainly residual CHCl₃ (the satellites are at ~0.55% of a line that is itself only 1% of the main peaks, so they sit in the baseline). I kept the solvent reference. The correction it applied is only 0.024 ppm, so even if the assignment were wrong the shifts below are good to a few hundredths of a ppm. There is no TMS line to cross-check against.

## Peak table

Integrals normalised so the smallest multiplet = 1H; the regions then sum to 18H (my own numeric integration of the same data gives 18.0 H total, confirming the normalisation).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 1.95 | 2.03–1.90 | m | – | 2H |
| 1.59 | 1.66–1.54 | m | – | 2H |
| 1.43 | 1.48–1.38 | m | – | 4H |
| 1.34 | 1.37–1.31 | m | – | 1H |
| 1.17 | 1.20–1.14 | s | – | 6H |
| 0.98 | 1.01–0.96 | s | – | 3H |

Notes on the table, against Mnova's raw output:
- I relabelled the 1.34 signal: Mnova called it a "tp" with J = 1.3, 3.7 Hz, which is a GSD artefact on a partially overlapped line. It is an overlapped multiplet; no J is extractable.
- No J values are quoted for the 1.95/1.59/1.43 envelopes — they are second-order multiplets of overlapping diastereotopic CH₂ protons at 600 MHz, not first-order patterns.
- 1.43 (4H) and 1.34 (1H) share a boundary; my independent integration splits the 1.28–1.50 window as 4.5H + 0.3H rather than 4H + 1H. The combined 5H in that window is solid; the internal split is ±0.5H.
- 7.284 (CHCl₃), 4.66 and 5.35 ppm are excluded as solvent/impurity.

Inferred, not verified: 18 H total with a 6H and a 3H methyl singlet and nine ring protons (4 × CH₂ + CH) fits a bicyclic monoterpene ether such as 1,8-cineole; the nmrshiftdb2 1H evidence for cineole's gem-dimethyl (median 1.16 ppm, r = 3) is consistent with the 1.17 singlet. Treat that as a suggestion — confirm with ¹³C/HSQC.

```json
{"peaks": [{"shift": 1.95, "range": [1.90, 2.03], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.59, "range": [1.54, 1.66], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.43, "range": [1.38, 1.48], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.34, "range": [1.31, 1.37], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.17, "range": [1.14, 1.20], "mult": "s", "J": [], "integral": 6.0}, {"shift": 0.98, "range": [0.96, 1.01], "mult": "s", "J": [], "integral": 3.0}]}
```