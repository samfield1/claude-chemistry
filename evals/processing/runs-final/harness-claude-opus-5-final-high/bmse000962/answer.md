## Processing

One pass in MestReNova: Advised Processing (FT + window), automatic phase (ph0 1.2, ph1 1.8), full-auto Whittaker baseline, then referenced on the solvent line (3.328 → 3.310 ppm). 500 MHz (SFO1 499.84), `zgcppr` (presaturation, carrier at 4.75 ppm), solvent header `MeOD`.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-204552/spectrum.png`
Processed document (open to touch up by hand): `.../processed.mnova`

**Referencing decision.** There is a sharp singlet at 0.101 ppm. Read as TMS it would mean the CD3OD quintet is off by 0.101 ppm; read as silicone grease (0.10 in CD3OD) it is off by 0.001 ppm. I kept the solvent referencing — the grease reading is self-consistent, and it puts the residual CD3OD at 3.31 and HDO at 4.92 where they belong. If you know TMS was added, subtract 0.10 ppm from every value below.

## Peak table (500 MHz, CD3OD)

Integrals scaled to the 4 non-exchangeable protons (OH not observed; exchanged in CD3OD).

| δ (ppm) | range | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.95 | 9.96–9.93 | s | – | 1.00 (0.93 raw) |
| 7.03 | 7.08–6.99 | m (overlapping d + dd) | ~8.8, ~3.0 (unresolved) | 2.00 (1.94 raw) |
| 6.80 | 6.85–6.77 | d | 8.7 | 1.00 (1.04 raw) |

Not from the compound, excluded above: 4.92 (HDO, attenuated by presaturation), 3.31 (CD3OD CHD2), 0.10 (silicone grease). One minor line at 6.64 (0.08 relative, ~2 mol%) is an impurity, not resolvable as part of any compound multiplet.

I changed two of Mnova's labels: the 7.03 "m" is kept as m but it is two overlapping 1H signals, not one environment, and the three "skipped" signals (6.64, 4.92, 3.31) are impurity/water/solvent rather than compound peaks.

## What the spectrum says about the structure

1 CHO-type singlet + 3 aromatic H in a 1:2:1 pattern with one clean *ortho* doublet (8.7 Hz) = a 1,2,4-trisubstituted ring with a chelated aldehyde. The aldehyde at 9.95 (not ~9.75) requires an *ortho*-OH H-bond; nmrshiftdb2 gives a median of 9.95 ppm (r = 3, 3 molecules) for exactly that environment. That is **2,5-dihydroxybenzaldehyde (gentisaldehyde)**: H-3 6.80 (d, 8.7), H-4 ~7.04 (dd, 8.8, 3.0), H-6 ~7.00 (d, 3.0), CHO 9.95. This is inferred from the spectrum, not independently confirmed — a 13C or the BMRB entry metadata would settle it.

```json
{"peaks": [{"shift": 9.95, "range": [9.93, 9.96], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.03, "range": [6.99, 7.08], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.80, "range": [6.77, 6.85], "mult": "d", "J": [8.7], "integral": 1.0}]}
```