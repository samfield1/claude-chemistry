## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 −3.5, ph1 +2.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211134/spectrum.png`
(Mnova document, if you want to touch it up by hand: `.../processed.mnova`)

**Referencing.** 500 MHz, D2O (confirmed by the strong HDO line at 4.86 ppm). The sharp singlet at the right edge is an internal standard, not grease: its partner CH2 lines at 2.91 and 0.63 ppm identify it as **DSS**, so the axis is referenced to DSS = 0.000 ppm rather than to HDO (which drifts with temperature). That moved the axis +0.075 ppm from the solvent reference.

**Lines removed from the compound list:** 4.865 (residual HDO) and 0.000 (DSS CH3); the DSS CH2 multiplets at 2.91/1.75/0.63 are also excluded.

## Peak table

Integrals scaled to 11 H total (the three aromatic lines come out 1 H each, giving a clean 1:1:1:2:3:3).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 8.52 | 8.58–8.49 | d | 2.2 | 1 H |
| 8.35 | 8.42–8.32 | dd | 8.2, 2.2 | 1 H |
| 7.27 | 7.33–7.24 | d | 8.3 | 1 H |
| 4.40 | 4.49–4.34 | q | 7.2 | 2 H |
| 2.60 | 2.67–2.55 | s | – | 3 H |
| 1.39 | 1.47–1.33 | t | 7.2 | 3 H |

Where I overrode the automated labels, and why:

- **8.52 / 8.35 / 7.27** are one three-spin set with a single ortho coupling (8.2–8.3 Hz) and a single meta coupling (~2 Hz) — the standard 1,2,4-type pattern of a 3,6-disubstituted pyridine ring. Mnova's GSD fitted both 1.5 and 3.1 Hz into *two* of the three lines, which violates J reciprocity; those numbers are one meta coupling (~2 Hz) plus fitting error at the digital resolution. Any additional long-range splitting is <1 Hz and not resolved here.
- **4.40** was listed as "qd, 2.4, 7.5" and **1.39** as "tdd": these are the ester OCH2/CH3 pair, a clean q/t with a common J of 7.2 Hz. The extra sub-3 Hz components are GSD artifacts.
- **2.60** was listed as "dd, 1.5, 3.0". A 3 H signal with no coupling partner in the spectrum is a singlet (an isolated ring CH3).

Not asked, but worth stating: the data are consistent with an ethyl ester of a methyl-substituted pyridinecarboxylic acid (OCH2CH3 at 4.40/1.39, ArCH3 at 2.60, 3 ring H in a 1,2,4 pattern). I have not confirmed the identity — give me the structure or SMILES and I'll check the assignment signal by signal.

```json
{"peaks": [{"shift": 8.52, "range": [8.49, 8.58], "mult": "d", "J": [2.2], "integral": 1.0}, {"shift": 8.35, "range": [8.32, 8.42], "mult": "dd", "J": [8.2, 2.2], "integral": 1.0}, {"shift": 7.27, "range": [7.24, 7.33], "mult": "d", "J": [8.3], "integral": 1.0}, {"shift": 4.40, "range": [4.34, 4.49], "mult": "q", "J": [7.2], "integral": 2.0}, {"shift": 2.60, "range": [2.55, 2.67], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.39, "range": [1.33, 1.47], "mult": "t", "J": [7.2], "integral": 3.0}]}
```