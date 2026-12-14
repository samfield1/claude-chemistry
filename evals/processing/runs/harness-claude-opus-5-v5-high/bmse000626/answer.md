**Processing.** One pass in MestReNova (Advised Processing → autophase ph0 −1.5/ph1 0.2 → full-auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets). Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184454/spectrum.png` (Mnova doc `processed.mnova` in the same folder).

**One correction was needed:** the acqus header says D2O, but there is no HDO line at 4.79 and there is an exchangeable singlet at 10.63 — impossible in D2O. The residual solvent quintet sits at 2.507, so the sample is in DMSO-d6; I re-ran with `solvent=DMSO-d6`, which moved the axis by only 7 ppb (2.507 → 2.500). 500 MHz.

**What the sample is (inferred, not given):** the pattern — NH 10.63, ABX aromatic set d(8.7)/dd(2.5, 8.7)/d(2.5) plus an isolated d(2.4), OCH3 3.75, two 2H aliphatic multiplets, broad 2H at 1.35 — is 5-methoxytryptamine (C11H14N2O, 14 H). I used that only to scale the integrals; treat the identification as inference from this spectrum alone.

| # | δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---------|-------------|------|--------|--------------|------------|
| 1 | 10.63 | 10.68–10.57 | s (br) | – | 1 | indole N**H** |
| 2 | 7.22 | 7.25–7.18 | d | 8.7 | 1 | H-7 |
| 3 | 7.08 | 7.10–7.05 | d | 2.4 | 1 | H-2 |
| 4 | 6.99 | 7.01–6.95 | d | 2.5 | 1 | H-4 |
| 5 | 6.70 | 6.74–6.67 | dd | 2.5, 8.7 | 1 | H-6 |
| 6 | 3.75 | 3.79–3.70 | s | – | 3 | OC**H**3 |
| 7 | 2.80 | 2.84–2.75 | t (app) | not extracted | 2 | C**H**2N |
| 8 | 2.71 | 2.75–2.67 | t (app) | not extracted | 2 | ArC**H**2 |
| 9 | 1.35 | 1.42–1.28 | s (br) | – | 2 (obs. 1.2) | N**H**2 |

Notes on the touch-ups I made to the automated table:
- Mnova labelled peaks 7 and 8 "m". They are the AA'BB' of ArCH2CH2N and read as apparent triplets (expected J ≈ 7.3 Hz); the auto-analysis returned no J, so I am not quoting one.
- Raw scaled integrals were aromatics 0.86–0.97, OCH3 3.35, CH2 2.39/2.41, NH2 1.15. The tight aromatic windows clip the doublet wings and the broad NH2 is under-integrated by exchange; rounded values above are the structure-consistent ones.
- Peaks 2/3 vs H-2/H-4 is the one assignment I would not defend without an HSQC; the two meta-coupled doublets are close and the order is reported inconsistently in the literature.
- DMSO-d6 (2.50) and its water (~3.3) were classified as solvent and are not in the compound list.
- δ 10.63 and 1.35 are exchangeable; they will vanish on D2O shake.

```json
{"peaks": [{"shift": 10.63, "range": [10.57, 10.68], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.22, "range": [7.18, 7.25], "mult": "d", "J": [8.7], "integral": 1.0}, {"shift": 7.08, "range": [7.05, 7.10], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 6.99, "range": [6.95, 7.01], "mult": "d", "J": [2.5], "integral": 1.0}, {"shift": 6.70, "range": [6.67, 6.74], "mult": "dd", "J": [2.5, 8.7], "integral": 1.0}, {"shift": 3.75, "range": [3.70, 3.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.80, "range": [2.75, 2.84], "mult": "t", "J": [], "integral": 2.0}, {"shift": 2.71, "range": [2.67, 2.75], "mult": "t", "J": [], "integral": 2.0}, {"shift": 1.35, "range": [1.28, 1.42], "mult": "s", "J": [], "integral": 2.0}]}
```