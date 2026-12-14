## Processing

One pass in MestReNova: Advised Processing (apodization/zero‑fill/FT), automatic phase (ph0 −5.1°, ph1 2.2°), full‑auto Whittaker baseline, then solvent referencing.

**Checks, and what I decided**
- Solvent is confirmed CDCl₃, not just from the header: the 7.26 singlet carries its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz). Referenced 7.286 → 7.260 ppm.
- There is a sharp, very intense singlet at −0.006 ppm. On the satellite‑confirmed CDCl₃ axis it lands 0.006 ppm from 0.00, i.e. it is TMS and the two references agree to within 0.006 ppm. No corrective re‑referencing applied, and the TMS line is excluded from the compound table.
- Acquisition: 500 MHz (SFO1 499.84), `zgcppr` (presaturation), NS = 16, 298 K.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203739/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-203739/processed.mnova`

## Peak table

No structure was supplied, so integrals are scaled to the 0.88 ppm triplet = 3H (terminal CH₃ of a chain — the only safe internal anchor). Total accounted ≈ 34 H.

| δ (ppm) | Range (ppm) | Mult | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 5.76 | 5.81–5.71 | dtd | 14.8, 6.8, 1.1 | 1.04 (1H) |
| 5.47 | 5.51–5.43 | ddt | 15.4, 7.3, 1.5 | 1.01 (1H) |
| 4.04 | 4.07–4.00 | ddd | 7.1, 5.8, 1.0 | 1.05 (1H) |
| 3.65 | 3.72–3.59 | m | – | 2.31 (2H) |
| 2.86 | 2.90–2.82 | m (app td) | ≈5.8, 4.6 | 1.10 (1H) |
| 2.05 | 2.11–1.95 | m | – | 2.81 (2–3H) |
| 1.37 | 1.42–1.33 | quint | 7.3 | 2.28 (2H) |
| 1.26 | 1.33–1.18 | m (br env.) | – | 22.5 (~22H) |
| 0.88 | 0.91–0.79 | t | 6.9 | 3.00 (3H) |

Touch‑ups I made to Mnova's automatic output:
- Merged its two "s" lines at 1.29 and 1.25 into one broad methylene envelope, 1.33–1.18. They are not singlets; it is the unresolved (CH₂)ₙ chain.
- Dropped the −0.006 ppm line (TMS) from the compound list.
- Reordered the J lists large‑to‑small, as a chemist would write them.
- Relabelled the 2.86 multiplet: Mnova called it "td, 4.6, 5.8", which is self‑contradictory (the triplet J must be the repeated one). It is better reported as a narrow m/ddd with J ≈ 5.8 and 4.6.
- The two olefinic signals must share one coupling; Mnova fits 14.8 and 15.4 Hz to the same partner. Take **J(trans) = 15.1 ± 0.3 Hz** — an E double bond.

Inferred, not verified: the pattern (E alkene, one CHOH-type proton at 4.04, 2H at 3.65, one isolated CH at 2.86, long CH₂ envelope, chain CH₃) is consistent with a long-chain oxygenated lipid with an E-alkene and an epoxide or ether CH. The 2.05 integral above 2H suggests an exchangeable OH overlapping the allylic CH₂. Give me the structure and I will rescale the integrals to the true H count and assign.

```json
{"peaks": [{"shift": 5.76, "range": [5.81, 5.71], "mult": "dtd", "J": [14.8, 6.8, 1.1], "integral": 1.0}, {"shift": 5.47, "range": [5.51, 5.43], "mult": "ddt", "J": [15.4, 7.3, 1.5], "integral": 1.0}, {"shift": 4.04, "range": [4.07, 4.00], "mult": "ddd", "J": [7.1, 5.8, 1.0], "integral": 1.0}, {"shift": 3.65, "range": [3.72, 3.59], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.86, "range": [2.90, 2.82], "mult": "m", "J": [5.8, 4.6], "integral": 1.0}, {"shift": 2.05, "range": [2.11, 1.95], "mult": "m", "J": [], "integral": 2.8}, {"shift": 1.37, "range": [1.42, 1.33], "mult": "quint", "J": [7.3], "integral": 2.3}, {"shift": 1.26, "range": [1.33, 1.18], "mult": "m", "J": [], "integral": 22.5}, {"shift": 0.88, "range": [0.91, 0.79], "mult": "t", "J": [6.9], "integral": 3.0}]}
```