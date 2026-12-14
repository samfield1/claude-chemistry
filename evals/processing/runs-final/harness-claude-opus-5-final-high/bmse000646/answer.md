## Processing

One pass in MestReNova: Advised Processing (apodization + FT), automatic phase (ph0 −3.2, ph1 +0.1), full‑auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201120/spectrum.png`
(Mnova document for hand touch‑up: `.../1H-mnova-201120/processed.mnova`)

**Two corrections to what the automation first did**

1. *Referencing.* The header says D2O, so Mnova put the 4.92 ppm line at 4.79 (HDO). That left a sharp, intense singlet at −0.106 ppm. I re‑referenced on that singlet (set to 0.000).
2. *Solvent.* The header is wrong. After TMS referencing, the 3.31 line is a quintet with J = 1.7 Hz — the CHD2 signature of **CD3OD** — and the water line falls at 4.90, both exactly where they belong in methanol‑d4. A bare singlet at 0.00 with no accompanying CH2 multiplets (0.6/1.8/2.9) rules out DSS/TSP, so it is TMS, which also means an organic solvent, not D2O. Two independent lines of evidence agree, so the axis below is right and the sample is in CD3OD.

**Integral scale.** No structure was supplied, so Mnova's integrals are on an arbitrary relative scale. The four resolved aromatic multiplets are each unambiguously one proton (td/ddd patterns), so I set the scale from their average; that makes all six compound lines 1 H, total 6 aromatic H and no aliphatic signals. The 7.94 line reads ~0.8 on that scale because it is broad and Mnova's window was narrow — I widened the region to 7.99–7.88.

## Peak table — 1H NMR (400 MHz, CD3OD)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.94 | 7.99–7.88 | br s | – | 1.0 |
| 7.69 | 7.72–7.65 | td | 7.7, 1.0 | 1.0 |
| 7.38 | 7.41–7.34 | td | 8.1, 1.0 | 1.0 |
| 7.14 | 7.19–7.12 | ddd | 8.1, 7.1, 1.2 | 1.0 |
| 7.09 | 7.12–7.04 | ddd | 8.1, 7.1, 1.2 | 1.0 |
| 6.94 | 6.97–6.91 | br s | – | 1.0 |

Not from the compound: 4.90 (HOD), 3.31 (quintet, J = 1.7, CHD2OD), 0.00 (s, TMS).

What I changed in Mnova's automatic table: it merged 7.04–7.19 into one "dddd, J = 1.2, 7.1, 8.1, 21.4". A 21.4 Hz "coupling" is the tell — that is the 0.053 ppm gap between two overlapping multiplets, not a J. I split it into two 1 H ddd's centred at 7.14 and 7.09 (each td‑like: two ortho + one meta coupling). I also relabelled the "d, J = 0.7" entries at 7.94 and 6.94 as broad singlets (0.7 Hz is below resolution of a real coupling here) and the "dt" entries as td.

Caveat I did not resolve: the 7.94 and 6.94 lines carry no resolved coupling, which is unusual for an aromatic CH with an ortho neighbour. If you want those nailed down, a resolution‑enhanced reprocess (or the structure/formula, so integrals can be scaled absolutely) would settle whether they are genuinely isolated protons or exchange‑broadened.

```json
{"peaks": [{"shift": 7.94, "range": [7.99, 7.88], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.69, "range": [7.72, 7.65], "mult": "td", "J": [7.7, 1.0], "integral": 1.0}, {"shift": 7.38, "range": [7.41, 7.34], "mult": "td", "J": [8.1, 1.0], "integral": 1.0}, {"shift": 7.14, "range": [7.19, 7.12], "mult": "ddd", "J": [8.1, 7.1, 1.2], "integral": 1.0}, {"shift": 7.09, "range": [7.12, 7.04], "mult": "ddd", "J": [8.1, 7.1, 1.2], "integral": 1.0}, {"shift": 6.94, "range": [6.97, 6.91], "mult": "br s", "J": [], "integral": 1.0}]}
```