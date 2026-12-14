## Processing

One pass in MestReNova (Advised Processing: digital-filter removal, apodization, zero-fill, FT; automatic phase ph0 = 1.7°, ph1 = 0°; full-auto Whittaker baseline), 400 MHz, D2O.

Two judgement calls:
- **Reference.** A sharp line sat at +0.043 ppm. The weak DSS satellite multiplets are also present (0.63, 1.76, 2.91 ppm), so that line is the DSS trimethylsilyl singlet, not an unknown impurity. I moved it to 0.000 and the axis with it.
- **Solvent.** The check flagged that the HDO line at 4.79 is absent. That is expected, not a wrong header: this is a presaturated water spectrum (there is a suppression hole in the 4.7–4.9 region), so D2O stands. Caveat: any compound proton under the presat notch would be invisible.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193412/spectrum.png`
Processed document: `.../1H-mnova-193412/processed.mnova` (it carries Mnova's solvent reference; the −0.043 ppm shift above is applied in the tables below)

## Peaks

Only the 7.3–7.7 region contains compound signal: three multiplets, 2:2:1, i.e. a monosubstituted benzene ring (5 ArH) with no other non-exchangeable protons observed. Mnova's automatic integrals (1.87 : 1.81 : 0.89) and my own numerical integration (2.12 : 2.04 : 1.00) agree, so I rounded to 2 : 2 : 1.

Mnova labelled all three as "m". Measuring the line positions in the processed spectrum gives resolved first-order-looking patterns, so I relabelled them:

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.59 | 7.63–7.56 | d (br, dd-like) | 7.7, 1.3 | 2 |
| 7.44 | 7.48–7.40 | t | 7.5 | 2 |
| 7.34 | 7.39–7.30 | tt | 7.4, 1.3 | 1 |

How the J values were obtained: line spacings in the ortho multiplet are 8.4 and 7.0 Hz (quoted as 7.7, the mean), with 1.4 Hz fine structure; the meta multiplet gives 7.3 and 7.8 Hz; the para multiplet gives 7.40 and 7.32 Hz with 1.3 Hz fine structure. The unequal outer spacings in the 7.59 multiplet are the expected higher-order behaviour of an AA'BB'C ring spanning only 0.25 ppm at 400 MHz, so these are apparent couplings, good to about ±0.4 Hz, not exact J.

Not compound, excluded from the table: DSS at 0.00 (plus 0.63, 1.76, 2.91), a singlet at 7.24 (0.16 H relative) and one at 1.52 (0.12 H relative) — minor impurities at the few-percent level.

```json
{"peaks": [{"shift": 7.59, "range": [7.56, 7.63], "mult": "d", "J": [7.7, 1.3], "integral": 2.0}, {"shift": 7.44, "range": [7.40, 7.48], "mult": "t", "J": [7.5], "integral": 2.0}, {"shift": 7.34, "range": [7.30, 7.39], "mult": "tt", "J": [7.4, 1.3], "integral": 1.0}]}
```