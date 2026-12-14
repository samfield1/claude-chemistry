## Processing

One pass in MestReNova: Advised Processing (zero-fill/apodise, FT), automatic phase (ph0 −4.7, ph1 +2.9), full-auto Whittaker baseline, then referencing. 500 MHz, CD3OD.

Referencing checks both came back clean and agreeing: the sharp singlet at 0.007 ppm is TMS (S/N 31000), and the solvent is confirmed as CD3OD by its CHD2 quintet (J = 1.7 Hz) at 3.303 ppm. I kept the TMS reference (−0.007 ppm applied), which puts the CHD2 line within 0.01 ppm of 3.31.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211322/spectrum.png`
(processed document, for hand touch-up: `.../processed.mnova`)

## Peak table

Two of Mnova's lines are not compound and I removed them:

- **4.97–4.80 (2.5 rel. units)** — HDO. Water in CD3OD sits at 4.85–4.90; this is the solvent water line plus its shoulder, not a signal.
- **3.31–3.30** — CD3OD residual CHD2 quintet.

No structure was supplied, so integrals are relative. I normalised to the olefinic signal at 5.30 = 1.00 (Mnova's raw relative numbers in the last column).

| # | δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel. to 5.30 = 1) | Mnova raw |
|---|---------|-------------|-------|--------|------|------|
| 1 | 5.30 | 5.35–5.25 | m | – | 1.00 | 1.05 |
| 2 | 2.38 | 2.57–2.24 | m | – | 3.15 | 3.31 |
| 3 | 2.19 | 2.24–2.15 | td | 11.0, 5.5 | 0.93 | 0.98 |
| 4 | 2.00 | 2.15–1.85 | m | – | 4.92 | 5.17 |
| 5 | 1.72 | 1.79–1.65 | m | – | 1.52 | 1.60 |
| 6 | 1.53 | 1.65–1.41 | m | – | 8.61 | 9.04 |
| 7 | 1.01 | 1.09–0.94 | m | – | 8.43 | 8.85 |

Notes on what I did and did not change:

- All of 2–7 are genuinely overlapped envelopes in a crowded aliphatic region; "m" is the honest label. Only the 2.19 line is resolved enough for Mnova to fit a multiplet, and I rewrote its J in the conventional order (triplet part 11.0, doublet part 5.5) — consistent with an axial proton on a six-membered ring.
- The 1.09–0.94 envelope almost certainly contains several methyl singlets and/or doublets stacked on each other; it integrates as ~8 H but I cannot split it from this 1D without resolution enhancement or a 2D.
- Total compound integral is ~28.6 relative units. Scaled against a 1 H olefinic reporter that is close to a C27–C30 skeleton (one trisubstituted olefin, many methyls) — consistent with a sterol or triterpenoid — but I am not assigning a structure from a 1D alone. If you give me the SMILES I will re-run with `smiles` so the integrals are scaled to the real H count and the regions snapped to whole protons.

```json
{"peaks": [{"shift": 5.30, "range": [5.25, 5.35], "mult": "m", "J": [], "integral": 1.00}, {"shift": 2.38, "range": [2.24, 2.57], "mult": "m", "J": [], "integral": 3.15}, {"shift": 2.19, "range": [2.15, 2.24], "mult": "td", "J": [11.0, 5.5], "integral": 0.93}, {"shift": 2.00, "range": [1.85, 2.15], "mult": "m", "J": [], "integral": 4.92}, {"shift": 1.72, "range": [1.65, 1.79], "mult": "m", "J": [], "integral": 1.52}, {"shift": 1.53, "range": [1.41, 1.65], "mult": "m", "J": [], "integral": 8.61}, {"shift": 1.01, "range": [0.94, 1.09], "mult": "m", "J": [], "integral": 8.43}]}
```