## Processing

One pass in MestReNova on `./bmse000501/1H` (Bruker, XWIN‑NMR, `zgpr`, NS = 4, SFO1 499.8423 MHz, solvent flag `D2O`, presaturation at O1 = 2349.75 Hz = 4.70 ppm):

- Advised Processing (apodisation + zero-fill + FT)
- automatic phase (ph0 = 0.9, ph1 = 0.0)
- full-auto Whittaker baseline
- referencing: Mnova first put HDO at 4.790; the spectrum contains a sharp S/N ≈ 790 singlet at 0.067, which in D2O is DSS/TSP, so the axis was re-referenced to that line at 0.000 (HDO then falls at 4.74, where the presat hole is — consistent)
- GSD peak picking + automatic multiplet analysis

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-193053/spectrum.png` (document `processed.mnova` in the same folder).

I also re-transformed the FID independently with nmrglue to check the automated output, because Mnova's table is dominated by a huge 1.25 ppm envelope and that is worth verifying. Positions and relative areas reproduce (1.25 region = 31.5 H vs Mnova 31.1 H on the same CH3 = 3 H scale), so the table below is real signal, not a processing artifact. The same check says there is **nothing above the baseline hump between 2.4 and 4.6 ppm** and the 7.0–8.5 ppm "lines" in a raw transform are baseline roll, which Mnova's baseline correctly removed.

## Peak table

No structure was supplied, so integrals are relative, normalised to the terminal-CH3 triplet = 3.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel. H) |
|---|---|---|---|---|
| 6.64 | 6.70–6.58 | m (two overlapping d) | ~11.3 | 0.4 |
| 6.28 | 6.40–6.24 | d (+ overlap) | 15.2 | 0.6 |
| 6.12 | 6.24–6.04 | m (overlapping olefinic) | ~9–16 | 1.9 |
| 5.61 | 5.70–5.55 | m (apparent t) | ~7.2 | 0.2 |
| 2.30 | 2.39–2.18 | m, contains t at 2.31 | 7.5 | 2.9 |
| 1.97 | 2.07–1.90 | m with sharp line at 1.96 | – | 4.4 |
| 1.89 | 1.90–1.81 | s | – | 2.5 |
| 1.67 | 1.81–1.51 | m | – | 10.1 |
| 1.46 | 1.51–1.36 | m | – | 2.7 |
| 1.25 | 1.36–1.18 | br m (CH2 envelope) | – | 31.1 |
| 1.13 | 1.18–1.07 | m (on envelope skirt) | – | 1.0 |
| 1.02 | 1.07–0.92 | m with sharp s at 1.02 | – | 7.0 |
| 0.88 | 0.92–0.80 | t | 6.9 | 3.0 |

Not compound peaks, removed from the list: 0.000 (DSS/TSP internal standard, the reference line) and 4.74 (residual HDO, presaturated; Mnova had listed it as a 0.2 H multiplet).

Two things to be aware of:

1. **This is not one small molecule.** The relative integrals sum to ~68 H against a single terminal CH3, with a 31 H methylene envelope at 1.25 and only ~3 H of olefinic signal. The spectrum is a long-chain aliphatic component (0.88 t, 1.25 envelope, 1.6, 2.30 t) plus a minor conjugated-polyene component (6.6/6.3/6.1/5.6 with 11–16 Hz couplings, sharp allylic/vinyl methyl singlets at 1.89 and 1.96, gem-dimethyl-like singlet at 1.02). I did not try to name either; that needs the sample record, not the FID.
2. **Multiplicity confidence.** The 0.88 triplet (6.9 Hz) and the 15.2 Hz doublet at 6.28 are solid. Everything between 6.0 and 6.7 is overlapped at S/N 80–460 with only 4 scans, so the J values there are apparent spacings, not fitted couplings. Integrals on the regions that sit on the skirt of the 1.25 envelope (1.07–1.18) or under the sharp 1.89/1.96 lines carry ±20%; Mnova and my independent integration disagree most there.

```json
{"peaks": [{"shift": 6.64, "range": [6.58, 6.70], "mult": "m", "J": [11.3], "integral": 0.4}, {"shift": 6.28, "range": [6.24, 6.40], "mult": "d", "J": [15.2], "integral": 0.6}, {"shift": 6.12, "range": [6.04, 6.24], "mult": "m", "J": [], "integral": 1.9}, {"shift": 5.61, "range": [5.55, 5.70], "mult": "m", "J": [7.2], "integral": 0.2}, {"shift": 2.30, "range": [2.18, 2.39], "mult": "m", "J": [7.5], "integral": 2.9}, {"shift": 1.97, "range": [1.90, 2.07], "mult": "m", "J": [], "integral": 4.4}, {"shift": 1.89, "range": [1.81, 1.90], "mult": "s", "J": [], "integral": 2.5}, {"shift": 1.67, "range": [1.51, 1.81], "mult": "m", "J": [], "integral": 10.1}, {"shift": 1.46, "range": [1.36, 1.51], "mult": "m", "J": [], "integral": 2.7}, {"shift": 1.25, "range": [1.18, 1.36], "mult": "br m", "J": [], "integral": 31.1}, {"shift": 1.13, "range": [1.07, 1.18], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.02, "range": [0.92, 1.07], "mult": "m", "J": [], "integral": 7.0}, {"shift": 0.88, "range": [0.80, 0.92], "mult": "t", "J": [6.9], "integral": 3.0}]}
```