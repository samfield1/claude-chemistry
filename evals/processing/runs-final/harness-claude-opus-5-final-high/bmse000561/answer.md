## Processing

One `nmr_process` pass plus one correction. 500 MHz, Advised Processing → automatic phase (ph0 −1.4, ph1 +0.1) → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplet analysis.

**One thing I changed:** the acquisition header says **D2O**, but the spectrum shows a sharp singlet at 7.26 flanked by ¹³C satellites with J = 209 Hz — that is residual CHCl₃, not anything that exists in a D₂O sample. The fine structure outranks the header, so I re-ran with `solvent='CDCl3'`. Consequences:

- The reference is now the satellite-confirmed CDCl₃ line at 7.260 ppm.
- The sharp singlet near 0 ppm is therefore **TMS**, not DSS. It reads −0.007 ppm on the CDCl₃-referenced axis, i.e. the two references agree to 0.007 ppm (3.5 Hz). No further correction applied.
- In the first (D₂O) pass the axis had been pinned to that singlet as if it were DSS; the shifts moved by only 0.007 ppm between the two passes, so nothing of substance depends on this choice.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195646/spectrum.png`
Processed document (open in MestReNova to touch up by hand): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195646/processed.mnova`

## Peak table

No structure was supplied, so the integrals cannot be scaled to a proton count. They are normalised so that the two sharp 3H-looking singlets at 1.27 and 0.64 come out at 3.00 — on that scale every other line sits near 1, which is self-consistent but is my inference, not a measurement.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 4.99 | 5.01–4.94 | br s | – | 0.76 |
| 4.81 | 4.84–4.77 | br s | – | 0.60 |
| 4.42 | 4.45–4.36 | d | 7.6 | 0.60 |
| 2.51 | 2.54–2.45 | t | 5.5 | 0.75 |
| 2.39 | 2.43–2.31 | dtd | 9.9, 5.9, 1.9 | 1.03 |
| 2.23 | 2.28–2.17 | ddt | 14.7, 7.6, 2.0 | 0.98 |
| 1.99 | 2.03–1.94 | q | 6.1 | 0.77 |
| 1.84 | 1.88–1.78 | dd | 14.6, 4.2 | 0.92 |
| 1.71 | 1.77–1.68 | d (m) | 9.9 | 1.05 |
| 1.66 | 1.68–1.59 | m | – | 0.45 |
| 1.27 | 1.30–1.21 | s | – | 3.01 |
| 0.64 | 0.66–0.57 | s | – | 2.89 |

Solvent/standard lines, excluded from the compound list: 7.260 (CDCl₃) and −0.007 (TMS).

What the couplings support, and what I would not claim:

- **Geminal pair, confirmed by reciprocity:** 2.23 (J = 14.7) and 1.84 (J = 14.6) are the two protons of one diastereotopic CH₂.
- **Second reciprocal pair:** 9.9 Hz appears at both 2.39 and 1.71.
- **7.6 Hz** appears at both 4.42 and 2.23, consistent with a CH–CH₂ relationship.
- Mnova labelled 4.99, 4.81 and 1.66 as singlets. The first two are broad and in the =CH₂ region; I have relabelled them "br s" and 1.66 as "m", because an unresolved narrow multiplet is the more honest description than a singlet. The 1.71 "d" is on the edge of the 1.66 envelope and is likely one line of a larger multiplet, which is also why 1.71 and 1.66 split 1.05/0.45 rather than cleanly.
- I did **not** round integrals to whole protons, because 0.60 at 4.81 and 4.42 versus 1.05 at 1.71 is too large a spread to assign without knowing the molecule. Give me the SMILES and I will rescale to the H count and tighten the integration limits.

```json
{"peaks": [{"shift": 4.99, "range": [4.94, 5.01], "mult": "br s", "J": [], "integral": 0.76}, {"shift": 4.81, "range": [4.77, 4.84], "mult": "br s", "J": [], "integral": 0.60}, {"shift": 4.42, "range": [4.36, 4.45], "mult": "d", "J": [7.6], "integral": 0.60}, {"shift": 2.51, "range": [2.45, 2.54], "mult": "t", "J": [5.5], "integral": 0.75}, {"shift": 2.39, "range": [2.31, 2.43], "mult": "dtd", "J": [9.9, 5.9, 1.9], "integral": 1.03}, {"shift": 2.23, "range": [2.17, 2.28], "mult": "ddt", "J": [14.7, 7.6, 2.0], "integral": 0.98}, {"shift": 1.99, "range": [1.94, 2.03], "mult": "q", "J": [6.1], "integral": 0.77}, {"shift": 1.84, "range": [1.78, 1.88], "mult": "dd", "J": [14.6, 4.2], "integral": 0.92}, {"shift": 1.71, "range": [1.68, 1.77], "mult": "d", "J": [9.9], "integral": 1.05}, {"shift": 1.66, "range": [1.59, 1.68], "mult": "m", "J": [], "integral": 0.45}, {"shift": 1.27, "range": [1.21, 1.30], "mult": "s", "J": [], "integral": 3.01}, {"shift": 0.64, "range": [0.57, 0.66], "mult": "s", "J": [], "integral": 2.89}]}
```