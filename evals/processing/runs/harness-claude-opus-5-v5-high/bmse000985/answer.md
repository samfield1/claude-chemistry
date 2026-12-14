## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition's group delay/window), automatic phase (ph0 1.1°, ph1 1.8°), full-auto Whittaker baseline, then GSD peak picking and multiplet analysis. 500 MHz, DMSO-d6.

Reference checks, both clean:
- TMS present as a sharp singlet, S/N 1825 — axis set on it (0.000 ppm); this moved the scale +0.006 ppm from the solvent-based reference.
- Header solvent confirmed independently: DMSO-d6 CHD₂ quintet at 2.506 ppm, J = 1.9 Hz.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185355/spectrum.png` (processed document alongside it as `processed.mnova`).

## What the spectrum is

Verified from the data, not recalled: a three-spin aliphatic set at 5.56 (dd, 2.9/13.1), 3.18 (dd, 13.1/16.9) and 2.78 (dd, 2.9/16.9) is the H2/H3ax/H3eq pattern of a 2-aryl-chroman-4-one (flavanone) — the 16.9 Hz geminal pair next to the C4 carbonyl, each leg sharing one J with the benzylic H2. Added to that: a 5H monosubstituted phenyl (7.53 + 7.40), a 1,2,4-trisubstituted ring (7.13 d 3.0; 7.04 dd 3.1, 8.8; 6.96 d 8.8), and one exchangeable OH at 9.47. That is consistent with 6-hydroxyflavanone, 12 H total. Treat the regiochemistry (6- vs 7-OH) as inferred from the meta-coupled 3.0 Hz doublet, not proven without ¹³C/HSQC.

## Peak table

Integrals normalised over the compound signals only (raw sum 11.36 → 12 H); water and residual DMSO excluded.

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral | Assignment |
|---|---|---|---|---|---|
| 9.47 | 9.53–9.42 | s (br, exch.) | – | 1H | ArOH |
| 7.53 | 7.57–7.50 | m | – | 2H | Ph *o*-H |
| 7.40 | 7.46–7.34 | m | – | 3H | Ph *m*- + *p*-H |
| 7.13 | 7.15–7.10 | d | 3.0 | 1H | H5 |
| 7.04 | 7.07–7.01 | dd | 8.8, 3.1 | 1H | H7 |
| 6.96 | 6.99–6.94 | d | 8.8 | 1H | H8 |
| 5.56 | 5.59–5.51 | dd | 13.1, 2.9 | 1H | H2 |
| 3.18 | 3.23–3.12 | dd | 16.9, 13.1 | 1H | H3ax |
| 2.78 | 2.81–2.71 | dd | 16.9, 2.9 | 1H | H3eq |

Not compound: 3.39 (H₂O) and 2.51 (DMSO-d₅ quintet, J 1.9), plus TMS at 0.00. The two phenyl multiplets are genuinely overlapped second-order envelopes — Mnova's "m" is correct there and I have not fabricated ortho couplings for them. J reciprocity holds across the three-spin system (13.1 and 16.9 and 2.9 each appear twice).

```json
{"peaks": [{"shift": 9.47, "range": [9.42, 9.53], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.53, "range": [7.50, 7.57], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.40, "range": [7.34, 7.46], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.13, "range": [7.10, 7.15], "mult": "d", "J": [3.0], "integral": 1.0}, {"shift": 7.04, "range": [7.01, 7.07], "mult": "dd", "J": [8.8, 3.1], "integral": 1.0}, {"shift": 6.96, "range": [6.94, 6.99], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 5.56, "range": [5.51, 5.59], "mult": "dd", "J": [13.1, 2.9], "integral": 1.0}, {"shift": 3.18, "range": [3.12, 3.23], "mult": "dd", "J": [16.9, 13.1], "integral": 1.0}, {"shift": 2.78, "range": [2.71, 2.81], "mult": "dd", "J": [16.9, 2.9], "integral": 1.0}]}
```