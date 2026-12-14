## Processing

One pass in MestReNova on `./bmse000909/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.1°, ph1 2.1°), full-auto Whittaker baseline, then solvent referencing. 500 MHz, DMSO‑d6.

Referencing: the DMSO residual put the axis 0.010 ppm off from the sharp singlet at −0.010 ppm, which the check confirms as TMS (S/N 10642). The axis was shifted +0.010 ppm so TMS sits at 0.000; with that correction the DMSO quintet is at 2.50 and the HDO line at 3.40, both where they belong.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203941/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203941/processed.mnova`

## Peak table

Integrals are scaled so that each of the three aromatic lines is 1H (they came out 0.75 / 0.77 / 0.78 on Mnova's relative scale, i.e. internally consistent to ±2%).

| δ (ppm) | range | mult | J (Hz) | integral | assignment (inferred) |
|---|---|---|---|---|---|
| 8.90 | 9.03–8.77 | br s (2 overlapping s, 8.97 + 8.83) | – | 2.0 (meas. 1.4) | 2 × ArOH |
| 8.07 | 8.21–7.95 | br s | – | 3.0 (meas. 2.5) | NH3+ |
| 6.68 | 6.71–6.66 | d | 8.0 | 1.0 | ArH, ortho-coupled only |
| 6.63 | 6.65–6.61 | d | 2.1 | 1.0 | ArH, meta-coupled only |
| 6.48 | 6.51–6.45 | dd | 8.0, 2.1 | 1.0 | ArH, ortho + meta |
| 2.90 | 2.96–2.86 | m (apparent t, ~7.9) | – | 2.1 | CH2N |
| 2.70 | 2.75–2.65 | m (apparent t, ~8) | – | 2.1 | ArCH2 |

Not from the compound: 3.40 (HDO, 0.7H), 2.50 (DMSO‑d5 quintet), 0.00 (TMS).

Touch-ups I made to Mnova's automatic output: merged the 8.97/8.90/8.83 cluster into one 2H broad OH region and the 8.14/8.07/8.00 cluster into one broad NH3+ region (Mnova split each into a centre plus two shoulders and skipped the multiplet fit); relabelled Mnova's "dd, 6.6, 9.4" at 2.70 as a second-order AA′BB′ apparent triplet — a true dd is not possible for a CH2 in a CH2CH2 unit; moved 3.40, 2.50 and 0.00 out of the compound list.

The two broad exchangeable signals integrate low (1.4 vs 2H; 2.5 vs 3H), which is normal for broad humps after baseline correction; I rounded them to the structurally required values and show the measured numbers in brackets.

## What the spectrum is (inferred, not asked for)

The 8.0/2.1 Hz pattern at 6.48–6.68 is a 1,2,4-trisubstituted ring with electron-donating substituents; two exchangeable OH at 8.8–9.0 plus a 3H broad NH3+ at 8.07 and two 2H mutually coupled CH2 at 2.90/2.70 fit dopamine hydrochloride. The nmrshiftdb2 medians for dopamine in DMSO‑d6 (CH2 2.92 and 2.70, r = 3–4; ArH 6.63/6.67/6.69, r = 3–4; catechol OH 8.6–8.9) match the observed lines within 0.03 ppm. The CH2N at 2.90 and the 3H NH signal, rather than ~2.6 and a 2H NH2 near 1.9, say it is the protonated salt. This is an assignment from shift evidence, not an independent identification of the sample.

```json
{"peaks": [{"shift": 8.90, "range": [9.03, 8.77], "mult": "br s", "J": [], "integral": 2.0}, {"shift": 8.07, "range": [8.21, 7.95], "mult": "br s", "J": [], "integral": 3.0}, {"shift": 6.68, "range": [6.71, 6.66], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.63, "range": [6.65, 6.61], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.48, "range": [6.51, 6.45], "mult": "dd", "J": [8.0, 2.1], "integral": 1.0}, {"shift": 2.90, "range": [2.96, 2.86], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.70, "range": [2.75, 2.65], "mult": "m", "J": [], "integral": 2.0}]}
```