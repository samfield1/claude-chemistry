## Processing

One pass in MestReNova: Advised Processing (FT with the advised window/zero-fill), automatic phase (ph0 −5.0, ph1 +2.3), full-auto Whittaker baseline, referenced on the solvent (CD₃OD residual 3.304 → 3.310 ppm). 500 MHz, CD₃OD (header `MeOD`, confirmed by the residual quintet at 3.31).

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180700/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180700/processed.mnova`

Mnova's **automatic multiplet analysis was skipped on every signal** (it returned regions and integrals but no J). So I took the line positions out of the transformed data myself and measured the splittings; that is the one place I departed from the standard pipeline, and I say so because it is not Mnova's output. The shifts and integral regions below are Mnova's; the J values are measured line spacings.

## What the spectrum is

The integral pattern 2:2:1 aromatic, an anomeric-region 1H near 4.9, a pair of mutually coupled dd at 3.89/3.70 with Jgem = 12.0 Hz, and 4H bunched at 3.37–3.50, totalling 12 non-exchangeable H, is phenyl β-D-glucopyranoside. nmrshiftdb experimental analogs (r = 3–5) give 7.27 / 6.99 / 7.01 for meta/ortho/para, 4.86 anomeric, 3.77 for H6, 3.38–3.47 for H2–H5 — every observed line is accounted for. The four OH are invisible (exchange with CD₃OD). This is an assignment inferred from the data, not a stated provenance of the file.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.28 | 7.31–7.25 | t | 7.9 | 2 | m-ArH |
| 7.09 | 7.12–7.06 | d | 8.1 | 2 | o-ArH |
| 7.00 | 7.04–6.97 | t | 7.3 | 1 | p-ArH |
| 4.91 | 4.95–4.88 | d | ~7 | 1 | H-1 (anomeric), sits on HDO |
| 3.89 | 3.93–3.86 | dd | 12.0, 2.0 | 1 | H-6a |
| 3.70 | 3.75–3.66 | dd | 12.0, 5.3 | 1 | H-6b |
| 3.44 | 3.50–3.37 | m | — | 4 | H-2, H-3, H-4, H-5 |
| 3.31 | 3.32–3.30 | quint | 1.7 | — | CD₃OD residual |
| 2.15 | 2.16–2.13 | s | — | 0.3 | acetone impurity |

Sum over compound signals = 12 H, matching C₁₂H₁₆O₆ minus 4 exchangeable OH.

Caveats worth knowing before you quote this:
- The 4.95–4.88 region integrates to 3.3 H as drawn, because HDO (sharp, 4.919) lies on top of H-1. Deconvolving the region as water + a doublet puts H-1 at 4.908 with J = 6.4 Hz and ~1 H of area; the true J1,2 for a β-pyranoside is 7.4 Hz and I would quote "d, J ≈ 7" rather than either number. The pulse program is `zgcppr` (composite-pulse presaturation) with the carrier at 4.700 ppm, i.e. presaturation was set 110 Hz off the water line and did essentially nothing to it.
- 7.09 and 7.00 carry unresolved meta coupling (~1.1 Hz); strictly dd (8.6, 1.1) and tt (7.4, 1.1). The 2H "t" at 7.28 is the AA'BB'C inner line pattern, apparent J 7.6/8.2.
- The 4H multiplet at 3.37–3.50 shows resolved spacings of 8.6 and 9.1 Hz (the axial-axial ring couplings) but the four protons overlap too much to separate into individual dd; do not report individual J there without a COSY/HSQC.
- The 2.15 signal is 0.3 H of acetone, not part of the compound.

```json
{"peaks": [{"shift": 7.28, "range": [7.31, 7.25], "mult": "t", "J": [7.9], "integral": 2.0}, {"shift": 7.09, "range": [7.12, 7.06], "mult": "d", "J": [8.1], "integral": 2.0}, {"shift": 7.00, "range": [7.04, 6.97], "mult": "t", "J": [7.3], "integral": 1.0}, {"shift": 4.91, "range": [4.95, 4.88], "mult": "d", "J": [7.0], "integral": 1.0}, {"shift": 3.89, "range": [3.93, 3.86], "mult": "dd", "J": [12.0, 2.0], "integral": 1.0}, {"shift": 3.70, "range": [3.75, 3.66], "mult": "dd", "J": [12.0, 5.3], "integral": 1.0}, {"shift": 3.44, "range": [3.50, 3.37], "mult": "m", "J": [], "integral": 4.0}]}
```