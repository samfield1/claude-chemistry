## Processing

One pass in MestReNova: Advised Processing (FT + window), automatic phase (ph0 1.5, ph1 0.1), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 700 MHz, CDCl3.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212934/spectrum.png`
(processed document, open in Mnova to touch up: `.../1H-mnova-212934/processed.mnova`)

Two things about this dataset you need to know before reading the table:

- **It is a narrow-window acquisition.** From `acqus`: SW = 2.50 ppm, O1 = 805.17 Hz on SFO1 700.1508 MHz, i.e. centre 1.150 ppm, **window −0.10 to 2.40 ppm only**. That is why Mnova flagged "residual CDCl3 at 7.26 not in the spectrum" — the solvent line was never acquired, not an evidence problem with the header. It also means this spectrum says nothing about anything downfield of 2.4 ppm, and any out-of-window resonance would fold in; the integrals below are not a whole-molecule H count.
- **Referencing is on TMS**, a sharp singlet at 0.017 ppm with S/N 147, shifted by −0.017 ppm to 0.000. Since the CDCl3 line is outside the window, TMS is the only available reference and I kept it. No corrective call needed.

## Peak table

Integrals are relative (no structure supplied), normalised to the 1.37 signal = 1.00. In-window total ≈ 24–25 H.

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (raw) | H |
|---|---|---|---|---|---|
| 1.97 | 2.01–1.93 | ddd | 15.5, 6.9, 4.3 | 0.87 | 1 |
| 1.87 | 1.92–1.80 | m | — | 1.86 | 2 |
| 1.72 | 1.75–1.69 | dd | 12.8, 5.7 | 0.91 | 1 |
| 1.48 | 1.53–1.42 | m | — | 3.62 | 4 |
| 1.37 | 1.42–1.33 | m | — | 1.00 | 1 |
| 1.27 | 1.33–1.23 | m | — | 1.88 | 2 |
| 1.20 | 1.23–1.15 | m | — | 0.94 | 1 |
| 1.06 | 1.13–1.02 | m | — | 7.26 | 7 |
| 0.85 | 0.89–0.83 | s | — | 2.82 | 3 |
| 0.80 | 0.83–0.78 | d | 6.7 | 2.74 | 3 |
| 0.00 | TMS | s | — | (0.19) | — |

Changes I made to Mnova's automatic output:

- Dropped the 0.000 ppm line from the compound list: that is the TMS reference, not the analyte.
- Relabelled δ 1.20 from "p, J = 3.2" to **m**. A 3.2 Hz "pentet" at 700 MHz is GSD fitting an unresolved envelope, not a real quintet.
- δ 1.97 (ddd, 15.5/6.9/4.3) and δ 1.72 (dd, 12.8/5.7) are both ring-CH2 protons with geminal-sized couplings; they are almost certainly partners of diastereotopic CH2 groups whose other lines sit under the 1.87 and 1.48 envelopes, so the 12.8 Hz is probably a truncated geminal coupling. Treat those J values as fitted, not reciprocity-checked.
- δ 1.06 integrates to ~7 H in a 0.11 ppm window: this is an overlap, very likely a methyl singlet (3H or 6H) plus one or two CH/CH2 protons. It should not be quoted as a single resolved multiplet in an SI.

Diagnostic content: a 3H singlet (0.85) and a 3H doublet, J = 6.7 (0.80, secondary methyl), with everything else methylene/methine between 1.0 and 2.0 — a saturated polycyclic or terpenoid-type aliphatic fragment. I did not attempt a structure; with only the −0.10 to 2.40 ppm region there is not enough to constrain one.

```json
{"peaks": [{"shift": 1.97, "range": [1.93, 2.01], "mult": "ddd", "J": [15.5, 6.9, 4.3], "integral": 1.0}, {"shift": 1.87, "range": [1.80, 1.92], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.72, "range": [1.69, 1.75], "mult": "dd", "J": [12.8, 5.7], "integral": 1.0}, {"shift": 1.48, "range": [1.42, 1.53], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.37, "range": [1.33, 1.42], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.27, "range": [1.23, 1.33], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.20, "range": [1.15, 1.23], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.06, "range": [1.02, 1.13], "mult": "m", "J": [], "integral": 7.0}, {"shift": 0.85, "range": [0.83, 0.89], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.80, "range": [0.78, 0.83], "mult": "d", "J": [6.7], "integral": 3.0}]}
```