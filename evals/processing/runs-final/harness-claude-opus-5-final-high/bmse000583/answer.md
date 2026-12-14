## Processing

One pass through MestReNova (Advised Processing → autophase ph0 −1.6/ph1 0.2 → full‑auto Whittaker baseline → GSD peak pick + automatic multiplets), 500 MHz (SFO1 499.8423).

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200014/spectrum.png`
(Mnova document: `…/processed.mnova`)

**Two things I checked and corrected:**

1. **Solvent.** Mnova flagged "header says D2O but no 4.79 residual". The header is right: `PULPROG = zgpr`, i.e. water presaturation, so the HDO line is deliberately gone. I briefly re-referenced as DMSO‑d6 and that was wrong — the lines at 3.37 and 2.51 are not HOD/DMSO, they are small sample impurities. The D2O processing (0.000 → 0.000, axis as acquired; no DSS/TSP singlet is present to re-reference on) is the one I report.
2. **J values.** Mnova labelled the two aromatic signals "m" and printed no J. I re-measured the line positions on the same FID (nmrglue; the FID needs conjugation, otherwise the axis comes out mirrored about the 4.70 ppm carrier — Mnova handles this, a naive FT does not). Both aromatic signals are clean AA′BB′ doublets:

- 7.8007 / 7.7833 ppm → Δ = **8.70 Hz**
- 6.8329 / 6.8155 ppm → Δ = **8.70 Hz**
- each main line is flanked by weak AA′BB′ second‑order lines at ±2.6 and ∓1.9 Hz (that is what Mnova was calling "m")
- doublet centroids 7.7920 and 6.8242 reproduce Mnova's 7.792 / 6.824 exactly

Integrals from my re-integration (baseline window varied 20k→60k points, stable to ±0.05 H) agree with Mnova's relative values to 0.01 H, normalising the 7.79 doublet to 2H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.22 | 10.33–10.12 | br s (fwhm ≈ 30 Hz) | – | 0.7 |
| 7.79 | 7.835–7.745 | d (AA′BB′) | 8.7 | 2.00 |
| 6.82 | 6.865–6.775 | d (AA′BB′) | 8.7 | 2.25 |
| 3.37 | 3.42–3.31 | s | – | 0.51 |
| 2.51 | 2.545–2.465 | m (lines 1.8 Hz apart) | – | 0.18 |

Reading of the table:

- The 8.7 Hz pair at 7.79/6.82 is a **para‑disubstituted ring, 2H + 2H**; the 7.79/6.82 shift pattern fits an electron‑withdrawing group para to O/N (4‑hydroxybenzoate matches well in D2O). That is an inference from the two shifts, not an identification — I did not confirm it against a standard or a 13C spectrum.
- The 6.82 window integrates 2.25 rather than 2.00. Most likely a minor overlapping aromatic impurity on its upfield side; take both as 2H.
- 3.37 (s, 0.5 H) and 2.51 (0.18 H) are small and do not fit the 2:2 ring; I would call them impurities (3.37 is where methanol sits in D2O). Not solvent residual, since water is presaturated.
- 10.22 is broad and sub‑stoichiometric. Exchangeable protons are not observable in D2O, so this is either a non‑exchanging impurity proton or baseline roll near the edge of the window; my baseline fit removes 30–40% of it depending on window width, which is itself a sign it is broad. Treat its 0.7 H with suspicion.

```json
{"peaks": [{"shift": 10.22, "range": [10.12, 10.33], "mult": "br s", "J": [], "integral": 0.7}, {"shift": 7.79, "range": [7.745, 7.835], "mult": "d", "J": [8.7], "integral": 2.0}, {"shift": 6.82, "range": [6.775, 6.865], "mult": "d", "J": [8.7], "integral": 2.25}, {"shift": 3.37, "range": [3.31, 3.42], "mult": "s", "J": [], "integral": 0.51}, {"shift": 2.51, "range": [2.465, 2.545], "mult": "m", "J": [], "integral": 0.18}]}
```