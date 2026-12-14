## Processing

One pass in MestReNova (Advised Processing → auto phase → full‑auto Whittaker baseline → solvent reference → GSD peak pick + automatic multiplets):

- 1H, 499.84 MHz (500 MHz), DMSO‑d6, 298 K, pulse program `zgcppr` (presaturation), NS = 32, TD = 32768.
- Autophase: ph0 = 1.4, ph1 = 3.2 (small — the FID was clean).
- Referencing: DMSO‑d6 residual put at 2.500, then re‑referenced on the TMS singlet (S/N 113) at 0.000 ppm. The two readings differ by only 0.004 ppm, so the axis is solid.

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212320/spectrum.png`
Processed document (phase/baseline/multiplets, editable): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212320/processed.mnova`

I also tried an independent FT/phase in nmrglue as a cross‑check; my own autophase failed on this dataset (gave an inverted, mis‑referenced spectrum), so the numbers below are Mnova's, not mine.

## What is compound and what is not

- 0.00 ppm, sharp singlet — TMS internal standard.
- 2.50 ppm — DMSO‑d6 residual quintet (Mnova's narrow 2.51–2.50 window only catches part of it, hence the 0.33 integral).
- 3.86–3.35 ppm — a broad, flat envelope that GSD sliced into four components of essentially equal area (relative 5.4, 5.1, 5.5, 5.6 ≈ 6 H each, ~24 H total) with mutually inconsistent "J" values (7.7, 2.4, 9.5 Hz). That is a fitted hump, not four multiplets: it is the H2O/HDO line of wet DMSO‑d6, distorted by the presaturation. I have kept it out of the compound table and list it separately. The 4.02 signal sits on its downfield shoulder, so its integral is the least reliable number here.

Integrals are scaled to the 0.70 ppm methyl doublet = 3.00 H; on that scale every other compound line lands within 0.06 H of an integer, which is a good internal consistency check. Total 14 H.

## Peak table (compound)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 6.73 | 6.78–6.71 | s (br) | – | 1.0 |
| 6.67 | 6.71–6.64 | s (br) | – | 1.1 |
| 4.02 | 4.07–3.99 | s (br) | – | 1.0 |
| 2.71 | 2.77–2.66 | dd | 13.8, 2.1 | 1.0 |
| 2.37 | 2.46–2.33 | d | 13.3 | 1.0 |
| 2.27 | 2.33–2.19 | dt | 13.8, 4.4 | 2.0 |
| 1.68 | 1.75–1.62 | m | – | 1.0 |
| 1.12 | 1.19–1.07 | s | – | 3.0 |
| 0.70 | 0.78–0.63 | d | 7.1 | 3.0 |

Non-compound lines: 3.86–3.35 (H2O/HDO envelope, ~24 H relative), 2.50 (DMSO‑d6), 0.00 (TMS).

Notes an experimentalist should act on:
- 2.71 (dd, 13.8) and 2.27 (dt, 13.8) are geminal partners — J reciprocity checks out. The 2.27 signal integrates to 2 H, so a second proton is overlapping there; worth expanding.
- 2.37 (d, 13.3) is one half of a second isolated CH2; its partner is probably buried under the DMSO residual at 2.5. A COSY or a run in a different solvent would recover it.
- 0.70 (d, 7.1) and 1.68 (m) are a CH3–CH pair; 1.12 is a quaternary methyl singlet.
- 6.73/6.67 as two sharp-ish 1 H singlets with no coupling, in DMSO, are most likely exchangeable (NH2 of a primary amide, or OH); a D2O shake would confirm in two minutes.

```json
{"peaks": [{"shift": 6.73, "range": [6.78, 6.71], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.67, "range": [6.71, 6.64], "mult": "s", "J": [], "integral": 1.1}, {"shift": 4.02, "range": [4.07, 3.99], "mult": "s", "J": [], "integral": 1.0}, {"shift": 2.71, "range": [2.77, 2.66], "mult": "dd", "J": [13.8, 2.1], "integral": 1.0}, {"shift": 2.37, "range": [2.46, 2.33], "mult": "d", "J": [13.3], "integral": 1.0}, {"shift": 2.27, "range": [2.33, 2.19], "mult": "dt", "J": [13.8, 4.4], "integral": 2.0}, {"shift": 1.68, "range": [1.75, 1.62], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.12, "range": [1.19, 1.07], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.70, "range": [0.78, 0.63], "mult": "d", "J": [7.1], "integral": 3.0}]}
```