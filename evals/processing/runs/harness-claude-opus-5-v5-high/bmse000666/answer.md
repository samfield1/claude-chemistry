## Processing

One pass in MestReNova (Advised Processing → autophase → full‑auto Whittaker baseline → solvent/TMS reference → GSD peak pick + automatic multiplets):

- 500 MHz (SFO1 499.8423), acetone‑d6 (`SOLVENT Acetone`), zg30, NS 16, AQ 1.50 s, D1 2 s.
- Autophase ph0 −1.1, ph1 0.5; Whittaker baseline; referenced on the internal standard (TMS, S/N 924).
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184637/spectrum.png`; document `processed.mnova` in the same folder.

One caveat I had to resolve: the trace Mnova exported alongside the table came out mirrored in ppm, so I could not use it to check the automatic multiplets. I re‑processed the FID independently (nmrglue: digital‑filter removal, 0.3 Hz EM, zero‑fill to 128 K, ACME autophase, TMS referenced to 0.000) purely as a cross‑check. Shifts from the two processings agree to ≤0.01 ppm (e.g. 8.117 vs 8.115, 2.962 vs 2.961, 10.378 vs 10.376), so the Mnova peak picking is sound; the J values and integrals below are measured from the verified spectrum (line positions in Hz, local‑baseline trapezoidal integration, converged over window width). My verification plot: `spectrum_check.png` in the session folder.

## Peak table

1H NMR (500 MHz, acetone‑d6, TMS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 10.38 | 10.18–10.58 | br s (fwhm ≈ 21 Hz) | – | 0.4 (1 exchangeable H) |
| 8.12 | 8.05–8.18 | d | 7.8 | 1.0 |
| 7.51 | 7.44–7.57 | d | 8.1 | 1.0 |
| 7.39 | 7.32–7.44 | t (app., ddd with unresolved meta) | 7.3 | 1.0 |
| 7.18 | 7.10–7.27 | t (app.) | 7.5 | 1.0 |
| 2.96 | 2.88–3.02 | s | – | 1.9 (2 H) |

Not from the compound: 2.05 (quin, J = 2.1, acetone‑d6 CHD2), 0.00 (s, TMS), and three trace singlets at 8.54 (0.01), 2.93 (0.1), 2.48 (0.01).

Notes on the numbers, separating measured from inferred:

- Integrals are relative, normalised so the four aromatic multiplets = 1 H each (they measure 1.00/0.99/0.99/1.02, i.e. equal to within 2%). That normalisation is the inference; the ratios are measured.
- The 2.96 singlet integrates to 1.94 on that scale. With zg30 and a 3.5 s recycle, differential saturation can cost at most ~20% even for a long‑T1 methyl, so this is a 2 H signal, not a 3 H methyl. It is a clean singlet (fwhm 2.4 Hz, no resolved splitting), so no vicinal partner.
- The 10.38 signal is broad (21 Hz) and integrates low (0.4 H): an exchangeable NH/OH/COOH, partly exchange‑broadened. Treat it as 1 H nominal.
- Pattern read‑out (inference, not identification): d/d/t/t with two ortho couplings of 7.8–8.1 Hz is a 1,2‑disubstituted benzene; total non‑exchangeable H = 6. I did not attempt to name the compound from one 1H spectrum, and nothing in the dataset (no title file) identifies it.

```json
{"peaks": [{"shift": 10.38, "range": [10.18, 10.58], "mult": "br s", "J": [], "integral": 0.4}, {"shift": 8.12, "range": [8.05, 8.18], "mult": "d", "J": [7.8], "integral": 1.0}, {"shift": 7.51, "range": [7.44, 7.57], "mult": "d", "J": [8.1], "integral": 1.0}, {"shift": 7.39, "range": [7.32, 7.44], "mult": "t", "J": [7.3], "integral": 1.0}, {"shift": 7.18, "range": [7.10, 7.27], "mult": "t", "J": [7.5], "integral": 1.0}, {"shift": 2.96, "range": [2.88, 3.02], "mult": "s", "J": [], "integral": 2.0}]}
```