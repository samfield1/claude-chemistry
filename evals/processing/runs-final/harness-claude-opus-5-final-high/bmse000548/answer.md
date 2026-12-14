## Processing

One pass through MestReNova: Advised Processing (window + FT), automatic phase (ph0 2.5, ph1 0.3), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 400 MHz.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195204/spectrum.png` (Mnova doc `processed.mnova` alongside it).

### Two referencing/solvent decisions I had to make

- **The header says D2O, and that is wrong.** There is no HDO line at 4.79. Instead there is a sharp singlet at 0.00 (S/N 807 = TMS), a small line at 7.24, and a small line at 1.53 — residual CHCl₃ and water in CDCl₃. I re-processed with `solvent=CDCl3`.
- **Reference set on TMS, not on the satellite-flagged line.** The second pass warned that a line at 7.473 carries ±104.5 Hz ¹³C satellites and asked for CHCl₃ to be put there. I rejected that: 7.473 sits inside the strong 1H *ddd* multiplet (GSD can split spurious lines out of an overlapped multiplet), and referencing to it would put TMS at −0.213 and water at 1.32, both chemically impossible. With TMS = 0.000, residual CHCl₃ falls at 7.24 and water at 1.53 — both within 0.03 ppm of their book values. TMS referencing wins on two independent lines.

Net axis shift applied vs. Mnova's own solvent reference: −0.019 ppm.

## Peak table

Compound integrals scaled to 4 ArH (raw relative values 0.98 : 0.94 : 0.99 : 1.01).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.95 | 7.99–7.90 | dd (fine long-range ~0.6) | 7.7, 1.3 | 1.00 |
| 7.57 | 7.61–7.52 | dt | 8.4, 0.8 | 0.96 |
| 7.45 | 7.50–7.41 | ddd | 8.5, 7.4, 1.4 | 1.01 |
| 7.34 | 7.38–7.30 | td | 7.5, 1.0 | 1.03 |

Not the compound: 7.24 (residual CHCl₃), 1.53 (H₂O), 0.00 (TMS, internal standard).

**What the pattern says:** four aromatic H in a 1,2-disubstituted (ortho) benzene. Two "outer" protons each with a single large ortho coupling (7.95, J = 7.7; 7.57, J = 8.4) and two "inner" protons with two ortho couplings each (7.45, 8.5/7.4; 7.34, 7.5/7.5). J reciprocity checks out across both pairs (8.4↔8.5 and 7.7↔7.5). No aliphatic compound resonances and no observed exchangeable H, so either the substituents carry no protons or NH/OH is too broad to see. I did not try to identify the BMRB compound — nothing in the spectrum pins the two substituents, and I will not name it from memory.

```json
{"peaks": [{"shift": 7.95, "range": [7.90, 7.99], "mult": "dd", "J": [7.7, 1.3], "integral": 1.0}, {"shift": 7.57, "range": [7.52, 7.61], "mult": "dt", "J": [8.4, 0.8], "integral": 0.96}, {"shift": 7.45, "range": [7.41, 7.50], "mult": "ddd", "J": [8.5, 7.4, 1.4], "integral": 1.01}, {"shift": 7.34, "range": [7.30, 7.38], "mult": "td", "J": [7.5, 1.0], "integral": 1.03}]}
```