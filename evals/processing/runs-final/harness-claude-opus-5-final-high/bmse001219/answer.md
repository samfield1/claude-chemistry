**Processed** in MestReNova: Advised Processing → auto phase (ph0 1.4, ph1 3.1) → full-auto Whittaker baseline → referenced on residual CHCl₃ (7.305 → 7.260 ppm).

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210907/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210907/processed.mnova`

Referencing checks, both agreeing: the 7.260 singlet carries its ¹³C satellites (±104.5 Hz, J = 209 Hz), confirming CDCl₃ and the solvent reference; the sharp singlet at −0.007 ppm reads as TMS at 0.00 within 0.007 ppm. No corrective re-referencing needed.

## Peak table (1H, 500 MHz, CDCl₃)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 6.36 | 6.44–6.34 | dd | 3.1, 0.9 | 1 |
| 5.91 | 5.99–5.88 | dd | 2.7, 0.9 | 1 |
| 5.34 | 5.42–5.28 | t (dd, J≈equal) | 10.2 | 1 |
| 5.10 | 5.17–5.04 | d | 9.7 | 1 |
| 4.13 | 4.21–4.07 | m | – | 1 |
| 3.04 | 3.13–3.00 | ddt | 10.3, 6.0, 2.8 | 1 |
| 2.68 | 2.78–2.63 | m | – | 2 |
| 2.28 | 2.42–2.19 | m | – | 2 |
| 2.09 | 2.15–2.00 | s + overlapping m | – | 4 (3H s, e.g. OAc, + 1H) |
| 1.85 | 1.94–1.82 | d (allylic) | 1.4 | 3 |
| 1.55 | 1.64–1.51 | dd | 14.1, 8.8 | 1 |
| 1.44 | 1.51–1.35 | m | – | 1 |
| 1.30 | 1.35–1.26 | s | – | 3 |

Total 22 H for the compound.

Not compound, excluded from the table: 7.26 (residual CHCl₃), −0.01 (TMS), and trace lines at 1.23 and 0.86 (0.1 H and 0.04 H relative — aliphatic/grease impurity).

Notes on what I changed from the automated output:
- Mnova left 7.26, 1.23, 0.86 and −0.01 unanalysed; they are solvent, impurity and TMS.
- The 2.09 region is labelled "s" but integrates to ~4 H: a 3 H methyl singlet with one skeletal proton underneath. The 1.64–1.35 region likewise integrates to ~3 H over two listed multiplets, so one of them may hide a third proton — treat 1.55/1.44 as 1 H each with that caveat.
- Raw relative integrals scatter by up to ~25 % on the narrow GSD regions (5.34, 5.10, 4.13 read 0.6–0.8 before rounding) because the integration windows clip the broad multiplets. Integrals above are rounded to whole H on the self-consistent 22 H set; I did not have a structure to scale against, so if you give me the SMILES I will re-scale properly.
- 1.55 dd: the 14.1 Hz is geminal, so its partner is inside the 2.28 or 1.44 envelope.
- The 6.36/5.91 pair (two 1 H dd, J ≈ 3, with 0.9 Hz allylic coupling to the 3.04 methine) is the signature of an α-methylene-γ-lactone; 5.34 t and 5.10 d (J ≈ 10) are olefinic/oxymethine protons on a ring. That is an inference from the pattern, not a verified assignment.

```json
{"peaks": [{"shift": 6.36, "range": [6.44, 6.34], "mult": "dd", "J": [3.1, 0.9], "integral": 1.0}, {"shift": 5.91, "range": [5.99, 5.88], "mult": "dd", "J": [2.7, 0.9], "integral": 1.0}, {"shift": 5.34, "range": [5.42, 5.28], "mult": "t", "J": [10.2], "integral": 1.0}, {"shift": 5.10, "range": [5.17, 5.04], "mult": "d", "J": [9.7], "integral": 1.0}, {"shift": 4.13, "range": [4.21, 4.07], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.04, "range": [3.13, 3.00], "mult": "ddt", "J": [10.3, 6.0, 2.8], "integral": 1.0}, {"shift": 2.68, "range": [2.78, 2.63], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.28, "range": [2.42, 2.19], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.09, "range": [2.15, 2.00], "mult": "s", "J": [], "integral": 4.0}, {"shift": 1.85, "range": [1.94, 1.82], "mult": "d", "J": [1.4], "integral": 3.0}, {"shift": 1.55, "range": [1.64, 1.51], "mult": "dd", "J": [14.1, 8.8], "integral": 1.0}, {"shift": 1.44, "range": [1.51, 1.35], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.30, "range": [1.35, 1.26], "mult": "s", "J": [], "integral": 3.0}]}
```