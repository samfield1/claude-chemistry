## Processing

One pass in MestReNova: Advised Processing (window/FT/zero-fill), automatic phase (ph0 1.1°, ph1 1.8°), full-auto Whittaker baseline, referenced on the solvent. The DMSO-d6 CHD2 quintet (J = 1.9 Hz, S/N 4262) confirms the header solvent, so the axis was set by moving it 2.507 → 2.500 ppm. No corrective call was needed.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163737/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163737/processed.mnova`

## Peak table

1H NMR (500 MHz, DMSO-d6):

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 9.47 | 9.49–9.45 | s (br, exch.) | – | 1 |
| 7.53 | 7.56–7.50 | m | – | 2 |
| 7.40 | 7.46–7.34 | m | – | 3 |
| 7.12 | 7.14–7.10 | d | 3.0 | 1 |
| 7.04 | 7.07–7.01 | dd | 8.8, 3.1 | 1 |
| 6.96 | 6.98–6.93 | d | 8.8 | 1 |
| 5.55 | 5.58–5.52 | dd | 13.1, 2.9 | 1 |
| 3.18 | 3.22–3.13 | dd | 16.9, 13.1 | 1 |
| 2.77 | 2.81–2.73 | dd | 16.9, 2.9 | 1 |

Integrals are Mnova's relative values (sum 11.35) scaled by 1.057 to a 12-H total and rounded; raw values were 0.86, 1.94, 2.79, 0.84, 0.96, 0.90, 0.95, 1.06, 1.05.

## What the pattern says (inferred, not verified against a reference spectrum)

- The 5.55/3.18/2.77 triad with J(2,3ax) = 13.1, J(2,3eq) = 2.9, J(gem) = 16.9 Hz is a flavanone C2-H/C3-H2 spin system: the diastereotopic C3 protons are cleanly resolved, and 16.9 Hz geminal coupling is normal next to the ring carbonyl.
- 2H + 3H in the 7.4–7.6 region is a monosubstituted phenyl (the C2 aryl).
- The three remaining aromatic H form a 1,2,4-pattern (d 3.0; dd 8.8, 3.1; d 8.8), i.e. one extra substituent on the fused ring, and the 9.47 ppm exchangeable singlet is a phenolic OH.

That is consistent with a hydroxyflavanone, most simply 6-hydroxyflavanone (C15H12O3, 12 H — matches the integral sum). I have not confirmed the positional isomer; a 13C spectrum or an HMBC from the OH would settle 6- vs 7-substitution, and the regiochemistry here rests only on the coupling pattern.

```json
{"peaks": [{"shift": 9.47, "range": [9.45, 9.49], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.53, "range": [7.50, 7.56], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.40, "range": [7.34, 7.46], "mult": "m", "J": [], "integral": 3.0}, {"shift": 7.12, "range": [7.10, 7.14], "mult": "d", "J": [3.0], "integral": 1.0}, {"shift": 7.04, "range": [7.01, 7.07], "mult": "dd", "J": [8.8, 3.1], "integral": 1.0}, {"shift": 6.96, "range": [6.93, 6.98], "mult": "d", "J": [8.8], "integral": 1.0}, {"shift": 5.55, "range": [5.52, 5.58], "mult": "dd", "J": [13.1, 2.9], "integral": 1.0}, {"shift": 3.18, "range": [3.13, 3.22], "mult": "dd", "J": [16.9, 13.1], "integral": 1.0}, {"shift": 2.77, "range": [2.73, 2.81], "mult": "dd", "J": [16.9, 2.9], "integral": 1.0}]}
```