## What I did

One pass of MestReNova's pipeline on `./bmse001335/1H`: Advised Processing (FT with the Bruker digital-filter/group-delay handling, window, zero-fill), automatic phase (ph0 1.3, ph1 3.3), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 499.84 MHz, DMSO‑d6, 298 K, `zgcppr` (presat), 32 scans.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213007/spectrum.png`
**Mnova document:** `.../1H-mnova-213007/processed.mnova` — note this document still carries Mnova's solvent reference, so every shift in it reads 0.103 ppm higher than the table below.

## The referencing needed fixing (this is the one thing worth reading)

There is no `procs` in the dataset, so the ppm axis is undetermined by the files and has to be pinned to a peak. The automatic "reference by solvent" step put a line at 2.402 → 2.500 ppm. That line is not DMSO:

- The tallest line in the spectrum (S/N ≈ 1600, FWHM 2.7 Hz) is a **clean singlet with no 1.9 Hz quintet satellites** — it is HDO, not the DMSO‑d6 CHD₂ quintet.
- The line used for the solvent reference sits inside the compound multiplet at 2.24–2.46 ppm.
- A sharp singlet (S/N 147) implied the axis was off by exactly +0.103 ppm.

I re-referenced that singlet to 0.000 (TMS; TMS is the internal standard in this BMRB/NMRFAM DMSO series). The axis then validates itself: the two signals Mnova's multiplet analysis had skipped fall at **3.353 (HDO)** and **2.504 (residual DMSO‑d6)**, both textbook. On the old axis they were 3.456 and 2.607, i.e. 0.10 ppm too high. Shifts below are on the TMS axis.

I also checked the region downfield of 6 ppm, which the automatic analysis leaves empty: in magnitude mode there is ~1 H-equivalent of intensity there, but it decays monotonically away from the 5.96 doublet with no local maximum, which is the Lorentzian wing of that doublet, not a peak. **No aromatic or discrete exchangeable signal is present above ~6 ppm**, though a very broad OH/NH at low level cannot be excluded.

## Peak table

Integrals normalised so that the smallest reproducible unit (0.86 Mnova units) = 1 H; total 36 H. Multiplicities are Mnova's, corrected where its label contradicted its own integral.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 5.96 | 6.00–5.91 | d | 9.6 | 1 | couples to 5.78 |
| 5.78 | 5.84–5.74 | dd | 9.6, 6.0 | 1 | |
| 5.50 | 5.56–5.47 | t | 3.4 | 1 | |
| 5.21 | 5.28–5.15 | m | — | 2 | two overlapped 1H; Mnova's "dd 3.1, 16.7" is a 2H signal, so the J's are unreliable |
| 4.46 | 4.53–4.41 | m | (11.2, 7.2, 3.7) | 1 | fit as ddt; partly overlapped, J's tentative |
| 4.10 | 4.15–4.05 | m | ≈3.5 | 1 | sextet-like |
| 2.62 | 2.69–2.57 | dd | 17.3, 4.5 | 1 | geminal 17.3, partner inside the 2.33 envelope |
| 2.33 | 2.46–2.24 | m | — | 5 | |
| 1.94 | 1.99–1.89 | ddd | 14.8, 8.0, 2.3 | 1 | |
| 1.68 | 1.89–1.48 | m | — | 6 | |
| 1.33 | 1.45–1.20 | m | — | 4 | |
| 1.02 | 1.06–0.97 | m | ≈7 | 6 | overlapping CH₃ doublets; Mnova's "dd" label on a 6H signal is wrong |
| 0.83 | 0.88–0.77 | m | — | 6 | overlapping methyls |

Not compound: 3.35 (HDO, br s, ~7 H-equiv), 2.50 (DMSO‑d6, quint, J = 1.9), 0.00 (TMS).

Two caveats. Any compound protons under HDO at 3.30–3.40 are unmeasurable, so 36 H is a lower bound. And the J values I bracketed come from overlapped envelopes; if they matter, a resolution-enhanced (Gaussian) reprocess or a 500 MHz re-run in a drier solvent lot would settle them.

```json
{"peaks": [{"shift": 5.96, "range": [5.91, 6.00], "mult": "d", "J": [9.6], "integral": 1.0}, {"shift": 5.78, "range": [5.74, 5.84], "mult": "dd", "J": [9.6, 6.0], "integral": 1.0}, {"shift": 5.50, "range": [5.47, 5.56], "mult": "t", "J": [3.4], "integral": 1.0}, {"shift": 5.21, "range": [5.15, 5.28], "mult": "m", "J": [], "integral": 2.0}, {"shift": 4.46, "range": [4.41, 4.53], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.10, "range": [4.05, 4.15], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.62, "range": [2.57, 2.69], "mult": "dd", "J": [17.3, 4.5], "integral": 1.0}, {"shift": 2.33, "range": [2.24, 2.46], "mult": "m", "J": [], "integral": 5.0}, {"shift": 1.94, "range": [1.89, 1.99], "mult": "ddd", "J": [14.8, 8.0, 2.3], "integral": 1.0}, {"shift": 1.68, "range": [1.48, 1.89], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.33, "range": [1.20, 1.45], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.02, "range": [0.97, 1.06], "mult": "m", "J": [], "integral": 6.0}, {"shift": 0.83, "range": [0.77, 0.88], "mult": "m", "J": [], "integral": 6.0}]}
```