## Processing

One pass in MestReNova on `./nmrxiv_S1321/1H`: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 −2.1, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

Spectrum (700 MHz): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212951/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212951/processed.mnova`

**One check resolved from the acqus file.** Mnova flagged that the CDCl₃ residual at 7.26 was absent and warned the solvent reference might be unverified. It is a false alarm: SW = 3.433 ppm with O1/SFO1 = 1.400 ppm, i.e. the acquired window is only about −0.32 to 3.12 ppm. 7.26 was never excited/recorded. The header solvent (CDCl₃) is fine and the axis is the Bruker spectral reference, unmodified, so I made no corrective call. Consequence for you: **this spectrum shows only the aliphatic region**; any downfield protons (aromatic, olefinic, OH/NH, CHO) are outside the window and are not missing from the compound.

Integrals are relative (no structure given). Scaling so that the one-proton lines are 1.00 gives a self-consistent 16 H in this window.

## Peak table

| δ (ppm) | Range | Mult. | J (Hz) | Int. |
|---|---|---|---|---|
| 2.54 | 2.57–2.51 | ddd | 18.8, 2.6, 1.3 | 1H |
| 2.21 | 2.25–2.18 | qd | 7.5, 1.3 | 1H |
| 2.07 | 2.09–2.05 | m | – | 1H |
| 1.35 | 1.40–1.31 | m (sept-like) | ≈6.8 | 1H |
| 1.15 | 1.18–1.12 | d | 7.6 | 3H |
| 1.08 | 1.11–1.05 | dd | 8.1, 4.0 | 1H |
| 1.00 | 1.04–0.97 | d | 7.0 | 3H |
| 0.95 | 0.97–0.92 | d | 6.9 | 3H |
| 0.76 | 0.78–0.73 | ddd | 8.1, 5.6, 2.5 | 1H |
| 0.12 | 0.14–0.09 | dd | 5.7, 4.0 | 1H |

Edits I made to Mnova's automatic output, so you can audit them:

- Mnova split the 2.09–2.05 feature into a "s" (0.46) plus a leftover "m" (0.39). That is one 1H multiplet; merged.
- A 0.04-integral "m" at 0.921 is the inner line of the 0.95 doublet; merged into it.
- Mnova wrote the three methyls as "dd" with a spurious 1.0 Hz partner. They are clean doublets (7.6, 7.0, 6.9 Hz).

What the couplings tell you without any structure: δ 1.08 / 0.76 / 0.12 are a mutually coupled three-spin set (8.1 shared between 1.08 and 0.76; 4.0 shared between 1.08 and 0.12; 5.7/5.6 shared between 0.76 and 0.12) with all J ≤ 8 and shifts below 1.1 ppm — a cyclopropane CH–CH₂ unit, the 0.12/0.76 pair being the geminal cyclopropyl protons. The 18.8 Hz at δ 2.54 is a geminal coupling in a CH₂ flanked by a carbonyl or alkene; its partner is the unresolved 1H at 2.07. The 7.5 Hz qd at 2.21 is the methine belonging to the 1.15 methyl doublet.

```json
{"peaks": [
  {"shift": 2.54, "range": [2.51, 2.57], "mult": "ddd", "J": [18.8, 2.6, 1.3], "integral": 1.0},
  {"shift": 2.21, "range": [2.18, 2.25], "mult": "qd", "J": [7.5, 1.3], "integral": 1.0},
  {"shift": 2.07, "range": [2.05, 2.09], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 1.35, "range": [1.31, 1.40], "mult": "m", "J": [6.8], "integral": 1.0},
  {"shift": 1.15, "range": [1.12, 1.18], "mult": "d", "J": [7.6], "integral": 3.0},
  {"shift": 1.08, "range": [1.05, 1.11], "mult": "dd", "J": [8.1, 4.0], "integral": 1.0},
  {"shift": 1.00, "range": [0.97, 1.04], "mult": "d", "J": [7.0], "integral": 3.0},
  {"shift": 0.95, "range": [0.92, 0.97], "mult": "d", "J": [6.9], "integral": 3.0},
  {"shift": 0.76, "range": [0.73, 0.78], "mult": "ddd", "J": [8.1, 5.6, 2.5], "integral": 1.0},
  {"shift": 0.12, "range": [0.09, 0.14], "mult": "dd", "J": [5.7, 4.0], "integral": 1.0}
]}
```