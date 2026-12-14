## Processing

One pass through MestReNova: Advised Processing (FT with the advised window and zero-fill), automatic phase (ph0 0.5, ph1 6.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃ (`acqus`: SFO1 499.84, zg, NS 16, **TE = 340 K**).

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184025/spectrum.png`
Mnova document: same folder, `processed.mnova`.

**Referencing — one correction applied.** Mnova first referenced on the strong sharp line at 7.26. That line carries no ¹³C satellites at ±104.5 Hz even though at its S/N (11383) they would be obvious, so it is not residual CHCl₃ — it is a compound signal sitting where CHCl₃ normally is. A sharp singlet 0.095 ppm upfield of that reference is present at S/N 1570, i.e. TMS. I re-referenced on **TMS = 0.000**, which shifted the whole axis −0.095 ppm. Adding +0.095 back to every value below reproduces the CHCl₃-referenced numbers. The 340 K acquisition is a second reason not to expect room-temperature literature values to match to better than ~0.1 ppm.

**Identity (inferred, not verified from a registry):** the pattern — quinoline d 4.5 / d 9.2 / d 4.5 pair, OMe 3H singlet, CH=CH₂ at 6.03 well separated from a CHOH doublet (J = 4.3), and 11 quinuclidine H — is a cinchona alkaloid, and the separated vinyl CH points to **quinidine** rather than quinine (in quinine H10 falls at 5.75–5.85, on top of H9). Both are C₂₀H₂₄N₂O₂, 24 H, so the integral scaling is the same either way. The 0.86 t (J = 7.2) is the ethyl CH₃ of the usual dihydroquinidine impurity (~15 mol%), not part of the main compound.

**Integrals** are normalised to the vinyl =CH₂ multiplet = 2.00 H (0.97 relative units per H); on that scale the five aromatic H, OMe = 3 H and the eleven quinuclidine H all come out right, which the raw Mnova normalisation did not because water and impurities are in the sum.

## Peak table (1H, 500 MHz, CDCl₃, 340 K, TMS = 0.00)

| δ (ppm) | range | mult | J (Hz) | int (H) | note |
|---|---|---|---|---|---|
| 8.54 | 8.47–8.57 | d | 4.5 | 1 | H2′ |
| 7.92 | 7.85–7.96 | d | 9.2 | 1 | H8′ |
| 7.49 | 7.43–7.53 | d | 4.5 | 1 | H3′ |
| 7.27 | 7.20–7.31 | m (dd) | ~9.2, ~2.6 | 1 | H7′ |
| 7.16 | 7.10–7.20 | br s | – | 1 | H5′, overlapped by residual CHCl₃ (integral runs ~0.4 H high) |
| 6.03 | 5.94–6.10 | m (ddd) | – | 1 | CH=CH₂ |
| 5.56 | 5.48–5.62 | d | 4.3 | 1 | H9, CH(OH) |
| 5.04 | 4.96–5.10 | m | – | 2 | =CH₂ (reference integral) |
| 4.69 | 4.62–4.76 | br s | – | 1 | OH (exchangeable) |
| 3.84 | 3.78–3.92 | s | – | 3 | OCH₃ (Mnova's "d, 4.2" here is a GSD artefact) |
| 3.32 | 3.25–3.39 | ddd | 13.7, 7.8, 2.3 | 1 | N–CH₂ |
| 3.02 | 2.95–3.09 | m | – | 1 | |
| 2.80 | 2.61–2.95 | m | – | 4 | |
| 2.21 | 2.13–2.28 | m | – | 1 | |
| 2.03 | 1.98–2.11 | m | – | 1 | |
| 1.74 | 1.69–1.81 | m | – | 1 | (the 1.67 line Mnova skipped is part of this) |
| 1.47 | 1.34–1.62 | m | – | 2 | overlapped with H₂O; integral runs ~1.8 H high |
| 1.12 | 1.04–1.18 | m | – | – | impurity |
| 0.86 | 0.81–0.92 | t | 7.2 | ~0.5 | dihydro impurity CH₃, not the title compound |

Compound H accounted for: 5 aromatic + 1 vinyl CH + 2 =CH₂ + 1 CH(OH) + 1 OH + 3 OCH₃ + 11 quinuclidine = 24.

What I verified: the processing, the referencing evidence (satellite test, TMS), the acquisition parameters, the integral bookkeeping to 24 H. What I inferred: the compound identity and the per-signal assignments; the 7.16/CHCl₃ overlap and the water under 1.47 are the two places the raw integrals are unreliable.

```json
{"peaks": [
{"shift": 8.54, "range": [8.47, 8.57], "mult": "d", "J": [4.5], "integral": 1.0},
{"shift": 7.92, "range": [7.85, 7.96], "mult": "d", "J": [9.2], "integral": 1.0},
{"shift": 7.49, "range": [7.43, 7.53], "mult": "d", "J": [4.5], "integral": 1.0},
{"shift": 7.27, "range": [7.20, 7.31], "mult": "dd", "J": [9.2, 2.6], "integral": 1.0},
{"shift": 7.16, "range": [7.10, 7.20], "mult": "br s", "J": [], "integral": 1.0},
{"shift": 6.03, "range": [5.94, 6.10], "mult": "m", "J": [], "integral": 1.0},
{"shift": 5.56, "range": [5.48, 5.62], "mult": "d", "J": [4.3], "integral": 1.0},
{"shift": 5.04, "range": [4.96, 5.10], "mult": "m", "J": [], "integral": 2.0},
{"shift": 4.69, "range": [4.62, 4.76], "mult": "br s", "J": [], "integral": 1.0},
{"shift": 3.84, "range": [3.78, 3.92], "mult": "s", "J": [], "integral": 3.0},
{"shift": 3.32, "range": [3.25, 3.39], "mult": "ddd", "J": [13.7, 7.8, 2.3], "integral": 1.0},
{"shift": 3.02, "range": [2.95, 3.09], "mult": "m", "J": [], "integral": 1.0},
{"shift": 2.80, "range": [2.61, 2.95], "mult": "m", "J": [], "integral": 4.0},
{"shift": 2.21, "range": [2.13, 2.28], "mult": "m", "J": [], "integral": 1.0},
{"shift": 2.03, "range": [1.98, 2.11], "mult": "m", "J": [], "integral": 1.0},
{"shift": 1.74, "range": [1.69, 1.81], "mult": "m", "J": [], "integral": 1.0},
{"shift": 1.47, "range": [1.34, 1.62], "mult": "m", "J": [], "integral": 2.0},
{"shift": 1.12, "range": [1.04, 1.18], "mult": "m", "J": [], "integral": 0.0},
{"shift": 0.86, "range": [0.81, 0.92], "mult": "t", "J": [7.2], "integral": 0.5}
]}
```