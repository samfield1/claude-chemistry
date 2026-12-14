## Processing

One pass in MestReNova on `./bmse000577/1H`:

- Advised Processing (exponential apodization, zero-fill, FT; Bruker group delay handled)
- automatic phase correction: ph0 = −1.4°, ph1 = +0.1°
- full-auto Whittaker baseline
- referencing: header solvent D2O. There is a sharp singlet with S/N 389 at the right-hand edge whose partner CH2 multiplets at 2.91, 1.75 and 0.63 ppm identify it as **DSS**, so the axis is set on DSS = 0.000 rather than on HDO (HDO drifts with temperature). HDO then falls at 4.84 ppm.
- 500 MHz (SFO1 499.84), `zgpr` — i.e. **water presaturation**, carrier at 4.70 ppm.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163130/spectrum.png` (processed document `processed.mnova` in the same folder; it carries Mnova's solvent reference, not the DSS re-reference).

I also re-FT'd the FID myself to audit the integrals. That hand pipeline phased 180° off and my baseline was worse than Whittaker's, so I discarded it; it did confirm the peak *positions* above (all six clusters map onto Mnova's list within 0.03 ppm). The numbers below are Mnova's.

## Peak table

Integrals scaled so the clean one-proton aromatic multiplet at 7.80 = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment note |
|---|---|---|---|---|---|
| 8.51 | 8.56–8.47 | m (two overlapped d/dd) | not resolvable from the envelope | 1.72 → **2H** | pyridine H2 + H6 |
| 7.80 | 7.83–7.77 | dt | 8.0, 2.0 | 1.00 → **1H** | pyridine H4 |
| 7.53 | 7.56–7.50 | ddd | 8.0, 5.0, 0.9 | 0.95 → **1H** | pyridine H5 |
| 2.63 | 2.74–2.52 | m (overlapping singlet + CH2) | — | 7.13 | aliphatic envelope; see caveat |
| 1.96 | 2.03–1.90 | m | — | 1.27 | aliphatic CH2 |

Reference/solvent lines, not compound: 0.000 (s, 9H, DSS SiMe3), 2.91, 1.75, 0.63 (DSS propyl CH2). HDO 4.84, presaturated.

What I verified vs inferred:

- Verified: shifts, ranges, multiplicities and J from Mnova's automatic multiplet analysis; J reciprocity is internally consistent (7.80 and 7.53 share the 8.0 Hz ortho coupling; 5.0 Hz is the H5–H6 coupling to N).
- Inferred: the aromatic pattern (4H as 2 + 1 + 1, with J = 8.0/5.0/2.0/0.9) is a **3-monosubstituted pyridine**. I did not identify the compound and you should not take an assignment from me here.
- Caveat on the 2.63 integral: 7.1 H relative to the aromatic protons is too large for a simple CH2 and it sits on the shoulder of the DSS propyl resonance at 2.91. Treat it as an unresolved envelope (plausibly a 3H singlet plus CH2 protons) and re-integrate by hand in the .mnova if you need a quantitative number.
- Because of `zgpr`, anything between roughly 4.6 and 5.0 ppm is suppressed. If the molecule has a CH there (e.g. an N-CH of a lactam), it is missing from this spectrum, which is consistent with the integral sum falling short of a whole-molecule count.

```json
{"peaks": [{"shift": 8.51, "range": [8.47, 8.56], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.80, "range": [7.77, 7.83], "mult": "dt", "J": [8.0, 2.0], "integral": 1.0}, {"shift": 7.53, "range": [7.50, 7.56], "mult": "ddd", "J": [8.0, 5.0, 0.9], "integral": 1.0}, {"shift": 2.63, "range": [2.52, 2.74], "mult": "m", "J": [], "integral": 7.13}, {"shift": 1.96, "range": [1.90, 2.03], "mult": "m", "J": [], "integral": 1.27}]}
```