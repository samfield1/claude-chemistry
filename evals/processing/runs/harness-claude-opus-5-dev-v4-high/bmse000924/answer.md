## Processing

One pass in MestReNova (Advised Processing → auto phase → full‑auto Whittaker baseline → reference), 500 MHz (BF1 499.84), DMSO‑d6, 298 K, 8 scans, TD 32768, SW 16.03 ppm.

- Phase: ph0 1.1, ph1 2.1 (auto).
- Referencing: a very sharp, very intense singlet sits at −0.011 ppm (S/N ≈ 5100). That is TMS, not grease (grease in DMSO‑d6 would be at −0.06, i.e. a 0.049 ppm error, and would not be that sharp/strong). I set TMS to 0.000, which puts the DMSO‑d6 residual at 2.511 rather than 2.500 — a 0.011 ppm (5.5 Hz) difference, well inside the spread of quoted DMSO residual values. All shifts below are on the TMS axis.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172554/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172554/processed.mnova` (note: the saved document carries Mnova's solvent reference; add +0.011 ppm to match the table).

## Peak table

Integrals are relative, normalised so the two clean one‑proton doublets (7.75, 7.60) = 1.00 H. No structure was supplied, so I have not forced them to integers.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.075 | 9.11–9.05 | t (br) | 1.5 | 1.78 |
| 7.751 | 7.77–7.73 | d | 2.1 | 1.00 |
| 7.676 | 7.72–7.64 | m (overlap) | — | 3.38 |
| 7.604 | 7.62–7.57 | d | 1.7 | 1.00 |
| 7.547 | 7.57–7.52 | dd | 8.4, 2.1 | 1.60 |
| 7.430 | 7.47–7.40 | m | — | 5.25 |
| 5.211 | 5.25–5.18 | dd | 7.8, 3.6 | 1.87 |
| 4.541 | 4.62–4.47 | m | — | 2.49 |
| 4.456 | 4.47–4.43 | s | — | 2.91 |

Excluded as non‑compound: 2.511 (DMSO‑d6 residual, quintet) and 0.000 (TMS).

Touch‑ups I made to Mnova's automatic output, and the caveats:

- 7.676: Mnova fitted this as "dt, J = 1.7, 11.8 Hz". An 11.8 Hz coupling is not physical in this aromatic region; the signal is two overlapping multiplets fitted as one. Reported as m.
- 7.547 (dd, 8.4, 2.1) together with 7.751 (d, 2.1) is a 1,2,4‑trisubstituted ring pattern; its J = 8.4 partner is buried in the 7.47–7.40 envelope, which is why that envelope integrates high and 7.547 integrates above 1 H.
- 9.075 integrates for ~1.8 H as a narrow "t, 1.5": more likely two coincident narrow lines (e.g. meta‑coupled aromatic H or exchangeable H) than a genuine triplet.
- 5.211 (dd, 7.8, 3.6, ~2 H) may equally be two overlapping doublets rather than one dd — in DMSO‑d6 this region is typical of OH doublets.
- Total compound integral ≈ 21.3 relative H. The non‑integer pattern (1.78, 1.60, 3.38, 5.25) comes from the overlap at 7.40–7.72 and possibly a minor second species. Give me the SMILES and I will rescale the integrals to the H count and re‑cut the integral boundaries.
- No water peak was picked near 3.3 ppm; check the plot there before quoting the spectrum as dry.

```json
{"peaks": [{"shift": 9.075, "range": [9.05, 9.11], "mult": "t", "J": [1.5], "integral": 1.78}, {"shift": 7.751, "range": [7.73, 7.77], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.676, "range": [7.64, 7.72], "mult": "m", "J": [], "integral": 3.38}, {"shift": 7.604, "range": [7.57, 7.62], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 7.547, "range": [7.52, 7.57], "mult": "dd", "J": [8.4, 2.1], "integral": 1.6}, {"shift": 7.43, "range": [7.4, 7.47], "mult": "m", "J": [], "integral": 5.25}, {"shift": 5.211, "range": [5.18, 5.25], "mult": "dd", "J": [7.8, 3.6], "integral": 1.87}, {"shift": 4.541, "range": [4.47, 4.62], "mult": "m", "J": [], "integral": 2.49}, {"shift": 4.456, "range": [4.43, 4.47], "mult": "s", "J": [], "integral": 2.91}]}
```