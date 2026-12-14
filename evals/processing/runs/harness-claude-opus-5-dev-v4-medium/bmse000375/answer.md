## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 0.7, ph1 0.0), full-auto Whittaker baseline, then referencing.

Two things about the acquisition parameters are worth flagging:

- **The header solvent is wrong.** `acqus` says D2O, but the residual solvent singlet at 7.26 carries 13C satellites with J = 209 Hz — that is CHCl3, not HDO. I reprocessed with `solvent='CDCl3'`; the reference is then self-consistent (CDCl3 at 7.260, TMS singlet at −0.009 ppm, S/N ≈ 1660). No manual re-reference needed.
- Spectrometer frequency 500 MHz.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170502/spectrum.png`
Processed document: `.../1H-mnova-170502/processed.mnova`

The pattern — three CH3 doublets at 0.99/0.90/0.84 (J ≈ 6.9 Hz, 9H total), one well-resolved ddd at 2.35 with a 12.9 Hz geminal coupling α to a carbonyl, and 8 further aliphatic H — is menthone (2-isopropyl-5-methylcyclohexan-1-one, C10H18O, 18 H). Integrals below are scaled to 18 H on that basis. This assignment is inferred from the spectrum, not from the file metadata.

## Peak table (500 MHz, CDCl3)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 2.35 | 2.38–2.29 | ddd | 12.9, 4.0, 2.2 | 1H |
| 2.07 | 2.18–1.99 | m | — | 3H |
| 1.88 | 1.99–1.62 | m | — | 3H |
| 1.36 | 1.44–1.27 | m | — | 2H |
| 0.99 | 1.03–0.95 | d | 6.5 | 3H |
| 0.90 | 0.95–0.87 | d | 6.9 | 3H |
| 0.84 | 0.87–0.79 | d | 6.8 | 3H |

Touch-ups I made to Mnova's automatic table: the 1.65–1.63 fragment (0.13 H) is a shoulder of the 1.9 ppm envelope, so I merged it into the 1.99–1.62 multiplet rather than listing it; the 1.03–0.95 signal is a methyl doublet (J ≈ 6.5 Hz) that Mnova labelled "m" because of overlap with the 0.90 doublet's inner line; TMS (−0.01) and residual CHCl3 (7.26) are excluded. Raw integrals were 0.90/2.83/2.64+0.13/1.83/3.21/3.17/3.29, rounded to whole H.

```json
{"peaks": [{"shift": 2.35, "range": [2.29, 2.38], "mult": "ddd", "J": [12.9, 4.0, 2.2], "integral": 1.0}, {"shift": 2.07, "range": [1.99, 2.18], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.88, "range": [1.62, 1.99], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.36, "range": [1.27, 1.44], "mult": "m", "J": [], "integral": 2.0}, {"shift": 0.99, "range": [0.95, 1.03], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 0.90, "range": [0.87, 0.95], "mult": "d", "J": [6.9], "integral": 3.0}, {"shift": 0.84, "range": [0.79, 0.87], "mult": "d", "J": [6.8], "integral": 3.0}]}
```