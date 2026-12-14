## Processing

One pass in MestReNova: Advised Processing (FT with the acquisition-matched window, zero-fill), automatic phase (ph0 0.7, ph1 0.2), full-auto Whittaker baseline, then referencing.

Referencing needed a decision: the header solvent D2O was confirmed by the HDO line, but the sharp singlet at 0.063 ppm (S/N 417) is an internal standard, and its satellite CH2 multiplets at 2.91/1.75/0.63 identify it as **DSS**, not TMS/grease. Since HDO drifts with temperature, I re-referenced the axis to DSS = 0.000 (−0.063 ppm applied). All shifts below are on that axis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164802/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-164802/processed.mnova`

Two things removed from the compound list: the 4.73 singlet (residual HDO) and the DSS CH2 resonances at 2.91, 1.75 and 0.63 ppm. The 1.78 multiplet is the one region where a DSS line (1.75, 2H) sits on top of compound signal, so its integral is inflated — I quote the compound part only.

Integrals are scaled to the 1.22 singlet = 3H (a methyl); on that scale the resolved one-proton multiplets all come out at 0.8–1.0, which is self-consistent.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 6.47 | 6.50–6.44 | dd | 9.3, 1.0 | 1 |
| 5.93 | 5.96–5.89 | dd | 9.4, 3.6 | 1 |
| 5.16 | 5.18–5.13 | t (narrow, =CH2) | 2.5 | 1 |
| 5.02 | 5.08–5.00 | d (br, =CH2) | 2.2 | 1 |
| 4.16 | 4.19–4.14 | dd | 3.7, 1.0 | 1 |
| 3.09 | 3.12–3.07 | d | 10.6 | 1 |
| 2.57 | 2.60–2.54 | d | 10.6 | 1 |
| 2.28 | 2.33–2.23 | m | – | 2 |
| 2.08 | 2.12–2.04 | dd | 9.7, 7.3 | 1 |
| 1.98 | 2.04–1.89 | m | – | 2 |
| 1.78 | 1.87–1.67 | m (overlaps DSS CH2) | – | ~3 |
| 1.22 | 1.25–1.20 | s | – | 3 |

Not compound: 4.73 (HDO), 2.91 / 1.75 / 0.63 / 0.00 (DSS).

Inference, not verified: the pattern — olefinic AB with J = 9.3 Hz, an exocyclic =CH2 pair at 5.16/5.02, a carbinol dd at 4.16, an isolated AB with J = 10.6 Hz, and a quaternary methyl singlet at 1.22 — is that of gibberellic acid (GA3) in D2O. I did not confirm this against a reference spectrum; if you want, give me the structure and I'll check the assignment signal by signal.

```json
{"peaks": [
  {"shift": 6.47, "range": [6.50, 6.44], "mult": "dd", "J": [9.3, 1.0], "integral": 1.0},
  {"shift": 5.93, "range": [5.96, 5.89], "mult": "dd", "J": [9.4, 3.6], "integral": 1.0},
  {"shift": 5.16, "range": [5.18, 5.13], "mult": "t", "J": [2.5], "integral": 1.0},
  {"shift": 5.02, "range": [5.08, 5.00], "mult": "d", "J": [2.2], "integral": 1.0},
  {"shift": 4.16, "range": [4.19, 4.14], "mult": "dd", "J": [3.7, 1.0], "integral": 1.0},
  {"shift": 3.09, "range": [3.12, 3.07], "mult": "d", "J": [10.6], "integral": 1.0},
  {"shift": 2.57, "range": [2.60, 2.54], "mult": "d", "J": [10.6], "integral": 1.0},
  {"shift": 2.28, "range": [2.33, 2.23], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.08, "range": [2.12, 2.04], "mult": "dd", "J": [9.7, 7.3], "integral": 1.0},
  {"shift": 1.98, "range": [2.04, 1.89], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 1.78, "range": [1.87, 1.67], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 1.22, "range": [1.25, 1.20], "mult": "s", "J": [], "integral": 3.0}
]}
```