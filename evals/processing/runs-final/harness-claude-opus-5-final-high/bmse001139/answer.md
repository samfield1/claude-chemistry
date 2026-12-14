## Processing

One pass in MestReNova: Advised Processing (FT, window, zero-fill), automatic phase (ph0 1.5, ph1 3.1), full-auto Whittaker baseline, then referencing. The sample contains TMS (sharp singlet, S/N 1464) and the axis sits exactly on it after a +0.005 ppm shift; DMSO-d5 then falls at 2.505 and HDO at 3.37, so the referencing is self-consistent.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210641/spectrum.png`
**Mnova document (for hand touch-up):** `.../1H-mnova-210641/processed.mnova`

500 MHz, DMSO-d6. The pattern is estriol: ArOH 9.00, a 1,2,4-trisubstituted ring (7.03 d / 6.50 dd / 6.43 d), angular CH3 at 0.66, and two carbinol H (3.83, 3.29) with their OH doublets near 4.6. I scaled integrals to C18H24O3 (24 H); the 21 non-exchangeable H round cleanly, which is the main evidence for the assignment.

## Peak table (touched up from the automatic analysis)

| δ (ppm) | Range | Mult | J (Hz) | Int (H) | Assignment |
|---|---|---|---|---|---|
| 8.998 | 9.05–8.98 | s (br) | – | 1.0 | 3-OH (phenol) |
| 7.029 | 7.10–6.99 | d | 8.5 | 1.0 | H1 |
| 6.498 | 6.56–6.47 | dd | 8.4, 2.7 | 1.0 | H2 |
| 6.425 | 6.47–6.40 | d | 2.6 | 1.0 | H4 |
| 4.63 | 4.70–4.59 | d (br) | 5.2 | 0.6 | 16-/17-OH (exchangeable, see note) |
| 3.834 | 3.91–3.79 | m (app dt, J ≈ 9.5, 5.4) | 9.5, 5.4 | 1.0 | H16 |
| 3.288 | 3.35–3.25 | t | 5.2 | 1.0 | H17 |
| 2.697 | 2.80–2.62 | m | – | 2.0 | H6a/H6b (ArCH2) |
| 2.213 | 2.30–2.16 | m | – | 1.0 | ring CH/CH2 |
| 2.097 | 2.16–2.04 | td | 10.4, 4.0 | 1.0 | ring CH/CH2 |
| 1.721 | 1.83–1.61 | m | – | 3.0 | ring CH2 |
| 1.416 | 1.48–1.35 | m | – | 2.0 | ring CH2 |
| 1.253 | 1.35–1.14 | m | – | 4.0 | ring CH/CH2 |
| 0.657 | 0.73–0.60 | s | – | 3.0 | C18 CH3 |

Changes I made to the automatic output:
- Removed 2.505 (0.36 H) as DMSO-d5 and 3.367 (0.33 H) as residual HDO. The water line overlaps the upfield edge of the H17 triplet, so that integral carries ~0.1 H of slop.
- Merged the 4.686 and 4.621 entries into one exchangeable region. It integrates to only ~0.6 H instead of 2 H, so the 16- and 17-OH are partly H/D-exchanged and broadened; treat the value as a lower bound and do not use it for quantitation.
- Relabelled the "qd 2.2, 7.7" at 1.416 and the "dtd" at 3.834 as m / apparent dt — those J sets are GSD deconvolution artefacts in a crowded envelope, not couplings I would print.
- Aliphatic envelope boundaries (1.14–2.30) are partly arbitrary; the 1.0/1.0/3.0/2.0/4.0 split is the automatic one and sums correctly, but individual regions there are ±0.2 H.

```json
{"peaks": [{"shift": 8.998, "range": [9.05, 8.98], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.029, "range": [7.10, 6.99], "mult": "d", "J": [8.5], "integral": 1.0}, {"shift": 6.498, "range": [6.56, 6.47], "mult": "dd", "J": [8.4, 2.7], "integral": 1.0}, {"shift": 6.425, "range": [6.47, 6.40], "mult": "d", "J": [2.6], "integral": 1.0}, {"shift": 4.63, "range": [4.70, 4.59], "mult": "d", "J": [5.2], "integral": 0.6}, {"shift": 3.834, "range": [3.91, 3.79], "mult": "m", "J": [9.5, 5.4], "integral": 1.0}, {"shift": 3.288, "range": [3.35, 3.25], "mult": "t", "J": [5.2], "integral": 1.0}, {"shift": 2.697, "range": [2.80, 2.62], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.213, "range": [2.30, 2.16], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.097, "range": [2.16, 2.04], "mult": "td", "J": [10.4, 4.0], "integral": 1.0}, {"shift": 1.721, "range": [1.83, 1.61], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.416, "range": [1.48, 1.35], "mult": "m", "J": [], "integral": 2.0}, {"shift": 1.253, "range": [1.35, 1.14], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.657, "range": [0.73, 0.60], "mult": "s", "J": [], "integral": 3.0}]}
```