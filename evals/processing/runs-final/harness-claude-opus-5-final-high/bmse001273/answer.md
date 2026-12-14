## Processing

One pass in MestReNova (Advised Processing → auto phase → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets):

- 1H, 500 MHz, DMSO-d6
- Phase applied: ph0 1.4, ph1 3.1
- Referenced on the DMSO-d6 residual (2.510 → 2.500), then fine-trimmed on the TMS singlet (line at −0.003 → 0.000; S/N 79). The two references agree to 3 ppb, so the axis is sound.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211708/spectrum.png`
Processed document (openable, hand-editable): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211708/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative**, normalised to the 5.97 doublet = 1.00 H. Total of the listed compound signals ≈ 37 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 5.97 | 6.02–5.93 | d | 9.6 | 1.00 |
| 5.78 | 5.84–5.75 | dd | 9.6, 6.0 | 1.00 |
| 5.50 | 5.56–5.48 | t | 3.3 | 0.99 |
| 5.20 | 5.28–5.17 | dd | 7.9, 3.3 | 1.71 |
| 4.46 | 4.53–4.42 | m (ddt-like) | 11.0, 6.9, 3.5 | 0.83 |
| 4.10 | 4.15–4.06 | m (sextet-like) | 3.4 | 0.99 |
| 2.63 | 2.69–2.58 | dd | 17.3, 4.5 | 1.05 |
| 2.36 | 2.46–2.24 | m | – | 4.06 |
| 1.97 | 2.03–1.92 | ddd | 14.9, 8.3, 2.4 | 0.98 |
| 1.70 | 1.87–1.55 | m | – | 4.94 |
| 1.48 | 1.55–1.41 | m | – | 1.94 |
| 1.27 | 1.37–1.19 | m | – | 2.88 |
| 1.04 | 1.13–0.97 | m | – | 8.83 |
| 0.83 | 0.88–0.80 | d | 6.9 | 2.93 |
| 0.77 | 0.80–0.72 | t | 7.4 | 2.88 |

Removed from the compound list (named non-analyte lines): the 3.35/3.32 pair (HDO, 4.4 + 0.8 rel.), the 2.50 residual DMSO-d5 quintet (1.7 rel.), and TMS at 0.00.

Notes on the automated output that I changed or that you should treat with caution:
- Mnova's "h" at 4.10 and "qt" at 1.48 are not clean patterns at this S/N; I call them multiplets and quote only the dominant spacing.
- 5.20 integrates to 1.7 rel. over a 0.11 ppm window — that region almost certainly holds two overlapping one-proton signals, not one.
- The 1.04 multiplet (8.8 rel.) and the 1.70 multiplet (4.9 rel.) are envelopes, not single resonances.
- The water line sits on top of 3.3–3.4; any analyte proton there is lost, so the 37 H total is a lower bound.
- The 5.9–5.5 one-proton signals with J = 9.6/6.0/3.3 Hz could be either olefinic CH or exchangeable OH (DMSO-d6 resolves sugar/alcohol OH couplings in exactly this range). A D2O shake would settle it in one experiment. Give me the structure and I'll assign the table.

```json
{"peaks": [
  {"shift": 5.97, "range": [6.02, 5.93], "mult": "d", "J": [9.6], "integral": 1.00},
  {"shift": 5.78, "range": [5.84, 5.75], "mult": "dd", "J": [9.6, 6.0], "integral": 1.00},
  {"shift": 5.50, "range": [5.56, 5.48], "mult": "t", "J": [3.3], "integral": 0.99},
  {"shift": 5.20, "range": [5.28, 5.17], "mult": "dd", "J": [7.9, 3.3], "integral": 1.71},
  {"shift": 4.46, "range": [4.53, 4.42], "mult": "m", "J": [11.0, 6.9, 3.5], "integral": 0.83},
  {"shift": 4.10, "range": [4.15, 4.06], "mult": "m", "J": [3.4], "integral": 0.99},
  {"shift": 2.63, "range": [2.69, 2.58], "mult": "dd", "J": [17.3, 4.5], "integral": 1.05},
  {"shift": 2.36, "range": [2.46, 2.24], "mult": "m", "J": [], "integral": 4.06},
  {"shift": 1.97, "range": [2.03, 1.92], "mult": "ddd", "J": [14.9, 8.3, 2.4], "integral": 0.98},
  {"shift": 1.70, "range": [1.87, 1.55], "mult": "m", "J": [], "integral": 4.94},
  {"shift": 1.48, "range": [1.55, 1.41], "mult": "m", "J": [], "integral": 1.94},
  {"shift": 1.27, "range": [1.37, 1.19], "mult": "m", "J": [], "integral": 2.88},
  {"shift": 1.04, "range": [1.13, 0.97], "mult": "m", "J": [], "integral": 8.83},
  {"shift": 0.83, "range": [0.88, 0.80], "mult": "d", "J": [6.9], "integral": 2.93},
  {"shift": 0.77, "range": [0.80, 0.72], "mult": "t", "J": [7.4], "integral": 2.88}
]}
```