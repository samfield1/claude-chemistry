## Processing

One `nmr_process` pass (Advised Processing → autophase → Whittaker baseline → GSD peak pick → automatic multiplets), then one corrective pass. Two things in the checks needed a decision:

- **Solvent:** the header says D2O, but there is no HDO line at 4.79 and there *is* a 1H broad singlet at 1.61 and an exchangeable-looking broad singlet at 8.08 — both impossible in D2O. The 7.21 multiplet carries the residual CHCl3. I set the solvent to CDCl3. (The 13C satellites of CHCl3 were not resolved, so the solvent line itself is not independently confirmed.)
- **Reference:** the sharp singlet at 0.066 ppm (S/N ≈ 1300) is TMS, not grease, so I referenced on it (−0.055 ppm after Mnova's own solvent reference). Everything then lands on literature positions for the compound below; the CHCl3 line reads 7.21 rather than 7.26 because it is buried under a ring proton and its apparent centre is pulled.

Spectrum (processed, referenced, integrated): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191921/spectrum.png`
Mnova document: `…/1H-mnova-191921/processed.mnova`

The data are indole-3-ethanol (tryptophol): 11 H, two mutually coupled triplets (J = 6.3 Hz), an ortho-disubstituted-free indole ring (d 8.1 / d 7.9 / t / t), H-2 as a d with J = 2.3 Hz to NH, NH at 8.08 and OH at 1.61.

## Peak table

1H NMR (500 MHz, CDCl3, TMS ref)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.08 | 8.15–8.01 | br s | – | 1H | indole N**H** |
| 7.62 | 7.64–7.55 | d | 7.9 | 1H | H-4 |
| 7.35 | 7.38–7.31 | d | 8.1 | 1H | H-7 |
| 7.21 | 7.26–7.16 | t (ddd) | 7.5, 1.1 | 1H | H-6 (overlaps residual CHCl3) |
| 7.13 | 7.16–7.08 | td | 7.4, 1.0 | 1H | H-5 |
| 7.04 | 7.07–6.99 | d | 2.3 | 1H | H-2 |
| 3.90 | 3.94–3.82 | t | 6.3 | 2H | C**H**2OH |
| 3.03 | 3.06–2.97 | t | 6.3 | 2H | ArC**H**2 |
| 1.61 | 1.68–1.54 | br s | – | 1H | O**H** |

Integrals sum to 10.9 H against 11 H in the structure. Not compound peaks, excluded: 0.00 (TMS), 1.25 (grease/aliphatic impurity, ~0.03 H), and the 1.67 shoulder Mnova listed separately, which is part of the OH line. The 7.21 integral is slightly inflated by CHCl3; the two CH2 triplets read 2.25/2.31 before rounding, i.e. the aromatic region is marginally under-weighted by baseline at the foot of the broad NH.

```json
{"peaks": [{"shift": 8.08, "range": [8.01, 8.15], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.62, "range": [7.55, 7.64], "mult": "d", "J": [7.9], "integral": 1.0}, {"shift": 7.35, "range": [7.31, 7.38], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 7.21, "range": [7.16, 7.26], "mult": "ddd", "J": [7.5, 7.5, 1.1], "integral": 1.0}, {"shift": 7.13, "range": [7.08, 7.16], "mult": "td", "J": [7.4, 1.0], "integral": 1.0}, {"shift": 7.04, "range": [6.99, 7.07], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 3.90, "range": [3.82, 3.94], "mult": "t", "J": [6.3], "integral": 2.0}, {"shift": 3.03, "range": [2.97, 3.06], "mult": "t", "J": [6.3], "integral": 2.0}, {"shift": 1.61, "range": [1.54, 1.68], "mult": "br s", "J": [], "integral": 1.0}]}
```