## Processing

One pass through MestReNova (Advised Processing → auto phase → Whittaker auto baseline → solvent reference), 500 MHz.

**The acquisition header is wrong.** It says D2O; the spectrum shows a singlet at 7.27 carrying ¹³C satellites with ¹J(CH) = 209 Hz, which is residual CHCl₃. I reprocessed with `solvent='CDCl3'`. There is also a strong sharp singlet at 0.03 (S/N ≈ 1800) = TMS.

Reference caveat, verified not assumed: the two internal anchors disagree slightly. With CHCl₃ set to 7.26, TMS reads 0.030; with TMS set to 0.000, CHCl₃ reads 7.244. The two readings differ by 0.016 ppm, and the GSD apex of these very tall sharp lines jitters by ~0.015 ppm between runs. **Absolute shifts below carry ±0.03 ppm of reference uncertainty**; relative positions and all J values are unaffected. The table is the CHCl₃ = 7.26 axis.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163010/spectrum.png`
Processed document (open to touch up by hand): `.../processed.mnova`

Phase: ph0 +0.9, ph1 −0.1 (essentially in phase as acquired). Baseline was flat apart from a slight roll corrected automatically.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (measured, CH–O ≡ 1H) | H |
|---|---|---|---|---|---|
| 4.10 | 4.12–4.07 | q | 2.9 | 1.00 | 1 |
| 1.83 | 1.87–1.79 | dq | 13.8, 3.4 | 1.23 | 1 |
| 1.69 | 1.78–1.62 | m | – | 3.62 | 3–4 |
| 1.52 | 1.58–1.45 | m (septet-like, Mnova calls it dhept) | 9.3, 6.6 | 1.01 | 1 |
| 1.26 | 1.30–1.21 | m | – | 2.11 | 2 |
| 1.08 | 1.13–1.03 | ddd | 14.1, 12.2, 2.5 | 1.26 | 1 |
| 0.88 | 0.98–0.79 | m (three overlapping CH₃ d) | – | 14.2 | 9 (+ OH) + impurity |

Not part of the compound: 7.26 (CHCl₃), 0.03 (TMS).

Two things I changed from Mnova's automatic output:
- Mnova's "m" at 1.52 is really an isopropyl CH; the 6.6 Hz component is the methyl coupling. I would not report it as a clean dhept.
- The 0.88 massif is one lumped "m". It is three methyl doublets (J ≈ 6.5–7 Hz) that are not resolved at this digitisation; splitting them is a manual deconvolution job, so I have left it as one region rather than inventing three shifts and three J values.

## Integral balance — read this before using the numbers

Setting the 4.10 proton to 1H, the whole 1.0–1.9 window integrates to 9.2 H, i.e. cleanly 9 H. The 0.79–0.98 methyl massif, however, reads 14 H where at most 9 H + OH belongs. That ~4–5 H excess, together with the slightly fat 1.26 signal, is the classic hydrocarbon-grease signature (0.88 t + 1.26 br). Treat the methyl integral as 9 H and the sample as grease-contaminated. Forcing the total to 20 H (as the scaled run did) pushes the CH–O down to 0.82 H, which is an artefact of that contamination, not of the integration.

## What the spectrum is (inference, not verified)

C₁₀ aliphatic pattern, one O–CH at 4.10 as a *narrow* quartet (J = 2.9 only), three methyl doublets, nine other aliphatic H: this is a menthol stereoisomer with an **axial OH / equatorial H1**.

- Menthol itself is excluded: its H1 is a td at 3.39 with J ≈ 10, 10, 4.
- Consistent with neomenthol, C₁₀H₂₀O, MW 156.27, InChIKey NOOLISFMXDJSKH-UHFFFAOYSA-N (formula and key computed, stereochemistry unspecified).

I cannot distinguish neomenthol from neoisomenthol from ¹H alone — both have a narrow H1. That needs the ¹³C, which is not in this dataset. The structure is an inference from the coupling pattern; the processing and the table above are measured.

```json
{"peaks": [{"shift": 4.10, "range": [4.07, 4.12], "mult": "q", "J": [2.9], "integral": 1.0}, {"shift": 1.83, "range": [1.79, 1.87], "mult": "dq", "J": [13.8, 3.4], "integral": 1.23}, {"shift": 1.69, "range": [1.62, 1.78], "mult": "m", "J": [], "integral": 3.62}, {"shift": 1.52, "range": [1.45, 1.58], "mult": "m", "J": [9.3, 6.6], "integral": 1.01}, {"shift": 1.26, "range": [1.21, 1.30], "mult": "m", "J": [], "integral": 2.11}, {"shift": 1.08, "range": [1.03, 1.13], "mult": "ddd", "J": [14.1, 12.2, 2.5], "integral": 1.26}, {"shift": 0.88, "range": [0.79, 0.98], "mult": "m", "J": [], "integral": 14.2}]}
```