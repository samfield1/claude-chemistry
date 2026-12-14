## What I did

Processed the FID myself (not TopSpin's `pdata`):

| step | setting |
|---|---|
| raw | TD 32768 (16 384 complex), SW 7002.8 Hz (14.01 ppm), SFO1 499.8423 MHz, `zgpr`, NS 4, TE 300 K |
| digital filter | DECIM 24 / DSPFVS 12 → group delay 70.17 pts; first 70 points dropped |
| window | exponential, LB 0.3 Hz (natural linewidth is 1.1–1.6 Hz, so this is light) |
| zero-fill | 131 072 pts (0.053 Hz/pt) |
| FT → phase | PH0 +22°, PH1 −53° (ramp referenced to the carrier) |
| baseline | cubic spline through signal-free anchors (−1.6…−0.15, 0.22…0.72, 2.45…3.95, 5.15…7.15, 7.45…9.9 ppm) |
| reference | internal DSS silane singlet → 0.000 ppm |

Figure (full spectrum + zooms on 0.7–1.4, 1.4–1.9, 1.9–2.45, 4.0–4.3, 7.2–7.32, integration windows shaded):
`/tmp/chem-eval-_pj0es0g/bmse000498_1H.png` — spectrum also dumped as `bmse000498_1H_spectrum.csv` (ppm, intensity). The lab tool's own auto-processed plot is at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-1H-134354.png`, but **its ppm axis is 0.267 ppm too high**: it auto-referenced a presaturation artifact as "residual D2O". Use the DSS-based scale below.

Two things worth knowing before you read the table:

- **Phasing was the whole ball game.** PH1 was fixed by demanding pure absorption for the two isolated sharp singlets (0.000 and 7.267 ppm) *and* vanishing antisymmetric wings around the dominant methyl cluster; −53° agrees with the residual fractional group delay (0.17 pt ≈ 60°). A 20° error in this region inflates the 0.70–0.83 and 1.00–1.17 integrals by up to 2 H each (dispersive wings off h/n ≈ 24 000 lines). Earlier autophase attempts (ACME, min-negative) landed 20–30° away and gave visibly wrong integrals.
- **Integrals are relative.** No structure was given, so I set the 4.105 multiplet = 1.00 H. On that scale the DSS line (nominally 9 H) is 0.12, i.e. the analyte is ~70× more concentrated per proton than the standard. Total compound integral = 28.3 H units.
- 4.40–5.00 ppm is excluded (presat hole + dispersive artifacts at the carrier, 4.70). **Nothing above noise between 2.45 and 4.03 ppm**, and nothing downfield of 7.27.

## Peak table

| δ (ppm) | range | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 7.267 | 7.235–7.295 | s | – | 0.13 | sharp (lw 1.1 Hz), minor component |
| 4.105 | 4.085–4.135 | br d | 2.4 | 1.00 | broad components (~5 Hz each) |
| 4.06 | 4.030–4.085 | m | – | 0.02 | trace |
| 2.35 | 2.320–2.380 | m | – | 0.03 | trace |
| 2.14 | 2.105–2.175 | m | – | 0.07 | trace |
| 1.99 | 1.930–2.100 | m | – | 0.31 | |
| 1.84 | 1.800–1.878 | ddd | 13.7, 6.1, 3.4 | 1.41 | clean first-order; 13.7 = geminal |
| 1.70 | 1.620–1.800 | m | ~3.1–3.5 repeating | 4.03 | not first-order |
| 1.52 | 1.445–1.620 | m | 6.7 (series), 2.6 | 1.47 | two 6.68-Hz line series offset by 2.6 Hz |
| 1.28 | 1.165–1.400 | m | ~13.0, ~3.1 | 3.20 | four 13-Hz-spaced pairs |
| 1.09 | 1.000–1.165 | m | – | 2.18 | |
| 0.92 | 0.825–1.000 | m | 6.7, 6.7, 6.4 | 14.30 | three intense CH₃ doublets at 0.959, 0.920, 0.872 + weaker d (J 6.3) at 0.896, 0.852 |
| 0.76 | 0.700–0.825 | m | – | 0.09 | ¹³C satellites of the methyl doublets |
| 0.000 | −0.050–0.050 | s | – | 0.12 | DSS reference (9 H nominal), excluded from the sum |

Multiplicity/J are given only where the line pattern supports a first-order read; 1.44–1.80 ppm is a dense overlapping forest and the sub-region split there (1.70 / 1.52) is a cut of convenience, so those two integrals are reliable only as their sum (5.50 H). Three strong CH₃ doublets plus two weaker ones with the same J say this is not one clean compound — either a second component or a diastereomer is present at ~15% of the main one.

```json
{"peaks": [{"shift": 7.267, "range": [7.235, 7.295], "mult": "s", "J": [], "integral": 0.13}, {"shift": 4.105, "range": [4.085, 4.135], "mult": "br d", "J": [2.4], "integral": 1.0}, {"shift": 4.06, "range": [4.03, 4.085], "mult": "m", "J": [], "integral": 0.02}, {"shift": 2.35, "range": [2.32, 2.38], "mult": "m", "J": [], "integral": 0.03}, {"shift": 2.14, "range": [2.105, 2.175], "mult": "m", "J": [], "integral": 0.07}, {"shift": 1.99, "range": [1.93, 2.1], "mult": "m", "J": [], "integral": 0.31}, {"shift": 1.84, "range": [1.8, 1.878], "mult": "ddd", "J": [13.7, 6.1, 3.4], "integral": 1.41}, {"shift": 1.7, "range": [1.62, 1.8], "mult": "m", "J": [], "integral": 4.03}, {"shift": 1.52, "range": [1.445, 1.62], "mult": "m", "J": [6.7], "integral": 1.47}, {"shift": 1.28, "range": [1.165, 1.4], "mult": "m", "J": [13.0, 3.1], "integral": 3.2}, {"shift": 1.09, "range": [1.0, 1.165], "mult": "m", "J": [], "integral": 2.18}, {"shift": 0.92, "range": [0.825, 1.0], "mult": "m", "J": [6.7, 6.7, 6.4], "integral": 14.3}, {"shift": 0.76, "range": [0.7, 0.825], "mult": "m", "J": [], "integral": 0.09}, {"shift": 0.0, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.12}]}
```