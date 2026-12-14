## Processing

One pass in MestReNova did it: Advised Processing (exponential apodization + FT), automatic phase (ph0 = 1.4°, ph1 = 3.1°), full-auto Whittaker baseline, then referencing. 500 MHz (BF1 499.84), CD3OD, `zgcppr` (composite-pulse presaturation at the carrier, 4.70 ppm), NS = 32, D1 = 2 s.

Reference is solid from two independent lines: TMS at 0.003 ppm (S/N 5099) and the CD3OD CHD2 quintet at 3.310 (J = 1.7 Hz). No correction needed.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212104/spectrum.png` (document: `processed.mnova`)

Peak table. I refit the line positions in the two downfield multiplets, since Mnova's automatic analysis left them as bare "m"; integrals below are from a locally baseline-corrected sum and agree with Mnova's to ±0.05 H (both normalized to the 0.94 triplet = 3.00 H).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | nominal H |
|---|---|---|---|---|---|
| 6.70 | 6.76–6.64 | dd | 9.5, 2.4 | 0.88 | 1 |
| 6.52 | 6.58–6.46 | dd | 4.9, 2.0 | 0.86 | 1 |
| 2.76 | 2.88–2.64 | m (two overlapping t) | 7.4 / 8.0 | 2.32 | 2 |
| 1.63 | 1.74–1.54 | m (quintet-like) | ≈7.4 | 2.17 | 2 |
| 1.40 | 1.52–1.28 | m | — | 3.19 | 3–4 |
| 0.94 | 1.02–0.86 | t | 7.3 | 3.00 | 3 |

Not compound: 4.909 (residual HDO, cut down by the 4.70 ppm presaturation — hence the odd 0.37 integral), 3.310 (CD3OD CHD2 quintet), 0.003 (TMS). Trace impurities at or below 2% of the main lines: 6.85, 6.80, 3.90, 2.68, 2.59, 2.04, 1.28, 0.81.

Two things worth your attention, verified from line positions rather than from the automatic multiplet report:

- The 6.70 and 6.52 signals share no common J (9.5/2.4 vs 4.9/2.0), so they are not coupled to each other. The same four-line patterns fit equally well as **two doublets each** (J = 9.5 at 6.704/6.702; J = 4.9 at 6.519/6.516, centres 2.0–2.4 Hz apart, intensities ~50:50). The 2.76 envelope is likewise two triplets (2.775, J 7.4 and 2.739, J 8.0), and the 0.94 triplet shows a 4th line. That pattern reads as a roughly 1:1 pair of close homologs (or one molecule with two inequivalent chains), not a single clean dd/dd.
- The non-integral 1.40 integral (3.19) is consistent with that: a 1:1 mix of a C4 and a C5 chain gives 3H there. Aromatic/olefinic H integrate ~12% low against the CH3, expected with D1 = 2 s plus presaturation; that is why I round them to 1H each.

I did not identify the compound. The acqus path names PubChem CID 233380 / NSC 31867, which I cannot resolve offline — I won't guess a structure from memory.

```json
{"peaks": [{"shift": 6.70, "range": [6.76, 6.64], "mult": "dd", "J": [9.5, 2.4], "integral": 0.88},
           {"shift": 6.52, "range": [6.58, 6.46], "mult": "dd", "J": [4.9, 2.0], "integral": 0.86},
           {"shift": 2.76, "range": [2.88, 2.64], "mult": "m", "J": [7.4, 8.0], "integral": 2.32},
           {"shift": 1.63, "range": [1.74, 1.54], "mult": "m", "J": [7.4], "integral": 2.17},
           {"shift": 1.40, "range": [1.52, 1.28], "mult": "m", "J": [], "integral": 3.19},
           {"shift": 0.94, "range": [1.02, 0.86], "mult": "t", "J": [7.3], "integral": 3.00}]}
```