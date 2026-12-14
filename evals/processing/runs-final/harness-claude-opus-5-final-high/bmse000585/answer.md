## Processing

One pass in MestReNova: Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 −1.6°, ph1 +0.2°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, D2O.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200032/spectrum.png` (processed document alongside it, `processed.mnova`).

**Referencing / solvent decision.** The header says D2O and Mnova flagged that no residual HDO line at 4.79 appears. That is expected, not an error: this is a BMRB-style metabolite spectrum acquired with water presaturation, which removes the HDO line. The axis was set on the internal DSS/TSP singlet at 0.00. Two independent checks say the axis is right, so I made no corrective call:

- the sharp singlet at 3.34 sits exactly where methanol appears in D2O (3.34); an axis error of even 0.2 ppm would leave it unassignable;
- the aromatic ABX spacings (7.9 and 2.0 Hz) are internally consistent and unaffected by referencing.

**What I changed from the automated table.** Integrals were Mnova-normalized; no structure was supplied, so I rescaled them to the three aromatic CH protons = 3H total and left them as relative values. I reordered the *td* J values so the doubled coupling is first, and I call out two lines that are almost certainly not the analyte: 3.34 (methanol) and 8.63 (sharp singlet, no coupling partners, integral <1H — most likely formate). I left 2.49 and 1.67 as "m"; their fine structure is not resolved well enough to name.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel.) | Note |
|---|---|---|---|---|---|
| 8.63 | 8.65–8.60 | s | – | 0.77 | sharp, uncoupled; likely formate impurity |
| 6.73 | 6.75–6.70 | d | 2.0 | 1.03 | ArH, meta-coupled |
| 6.66 | 6.68–6.63 | d | 7.9 | 0.97 | ArH, ortho-coupled |
| 6.56 | 6.59–6.53 | dd | 8.0, 2.0 | 1.00 | ArH, X of the ABX |
| 4.42 | 4.45–4.39 | t | 5.1 | 0.71 | CH, next to water-presat region |
| 3.74 | 3.77–3.71 | s | – | 3.26 | 3H singlet (OCH3-type) |
| 3.40 | 3.44–3.35 | td | 6.4, 5.0 | 2.28 | CH2 |
| 3.34 | 3.35–3.31 | s | – | 0.91 | methanol |
| 2.49 | 2.53–2.44 | m | – | 2.73 | CH2 |
| 1.67 | 1.72–1.62 | m | – | 2.28 | CH2 |

The three aromatic couplings (7.9 ortho, 2.0 meta, and the 8.0/2.0 dd) define a 1,2,4-trisubstituted benzene on an electron-rich ring. Absolute integrals are not available without the structure; the 4.42 value is suppressed by proximity to the presaturated solvent line, so treat it as ≥1H rather than 0.7H.

```json
{"peaks": [{"shift": 8.63, "range": [8.65, 8.60], "mult": "s", "J": [], "integral": 0.77}, {"shift": 6.73, "range": [6.75, 6.70], "mult": "d", "J": [2.0], "integral": 1.03}, {"shift": 6.66, "range": [6.68, 6.63], "mult": "d", "J": [7.9], "integral": 0.97}, {"shift": 6.56, "range": [6.59, 6.53], "mult": "dd", "J": [8.0, 2.0], "integral": 1.00}, {"shift": 4.42, "range": [4.45, 4.39], "mult": "t", "J": [5.1], "integral": 0.71}, {"shift": 3.74, "range": [3.77, 3.71], "mult": "s", "J": [], "integral": 3.26}, {"shift": 3.40, "range": [3.44, 3.35], "mult": "td", "J": [6.4, 5.0], "integral": 2.28}, {"shift": 3.34, "range": [3.35, 3.31], "mult": "s", "J": [], "integral": 0.91}, {"shift": 2.49, "range": [2.53, 2.44], "mult": "m", "J": [], "integral": 2.73}, {"shift": 1.67, "range": [1.72, 1.62], "mult": "m", "J": [], "integral": 2.28}]}
```