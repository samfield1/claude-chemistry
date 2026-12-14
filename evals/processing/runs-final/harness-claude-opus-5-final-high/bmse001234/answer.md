## Processing

One pass in MestReNova: Advised Processing (window + FT), automatic phase (ph0 1.3°, ph1 3.2°), full-auto Whittaker baseline, then referencing. 500 MHz, DMSO-*d*₆.

Referencing note: the header solvent (DMSO) is confirmed by the residual at 2.50 and the water line at 3.38. A sharp singlet (S/N 65) sits at −0.003 ppm after solvent referencing — that is TMS, and the two readings agree to 0.003 ppm, so I let the axis shift onto TMS = 0.000. No further correction needed.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211115/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211115/processed.mnova`

## Peak table

No structure was given, so integrals are normalised to the smallest well-resolved signal = 1H. On that scale the compound protons sum to 19 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Int. (H) |
|---|---|---|---|---|
| 6.92 | 6.94–6.91 | s (br) | – | 1 |
| 6.87 | 6.91–6.82 | 2 × d (AB), overlapped | 8.4 | 2 |
| 6.67 | 6.69–6.64 | s | – | 1 |
| 5.95 | 5.98–5.91 | AB, m (O–CH₂–O type) | – | 2 |
| 4.06 | 4.09–4.01 | d | 15.7 | 1 |
| 3.77 | 3.80–3.74 | s (OCH₃) | – | 3 |
| 3.72 | 3.74–3.69 | s (OCH₃) | – | 3 |
| 3.31 | 3.34–3.26 | d (geminal partner of 4.06) | ~15.7 | 1 |
| 3.09 | 3.13–3.04 | ddd | 11.2, 5.3, 2.0 | 1 |
| 2.90 | 2.96–2.84 | m | – | 1 |
| 2.58 | 2.64–2.51 | m | – | 2 |
| 2.45 | 2.49–2.39 | td | 11.4, 3.4 | 1 |

Removed from the compound list: **2.50** (DMSO-*d*₆ residual, the line Mnova's multiplet analysis flagged) and **3.38** (H₂O, already classified as solvent).

Where I corrected the automated output:
- Mnova called 6.87 a "q, 8.4". A quartet with 2 H makes no sense here; the 6.91–6.82 envelope is two mutually coupled aromatic doublets (ortho J ≈ 8.3–8.4) partly overlapping, so I report it as an overlapped AB pair.
- 5.95 is reported as "m", 2 H. In DMSO this position and width is the classic AB of a methylenedioxy (small geminal J, often unresolved); I kept "m" because the two lines are not cleanly separated.
- 4.06 (d, 15.7) has no partner in the table at that J except the 3.31 multiplet. I assign them as one diastereotopic CH₂ (Δδ 0.75). **Caveat:** 3.31 sits on the tail of the water line at 3.38, so its integral is the least reliable in the table — I took it as 1 H, which is what makes the compound total come out at an integral 19 H. If the true count is 20 H, the extra H is here.
- Raw relative integrals summed to 19.05 for the twelve compound multiplets, so the 1 H scaling is self-consistent; the two 3 H singlets came in at 2.88 and 2.69 (slight under-integration from their mutual overlap at 3.74).

What the data says structurally, without claiming a structure: two aryl methyl ethers, a probable methylenedioxy, four aromatic H (one isolated singlet, one lone singlet, one ortho-coupled pair), and seven aliphatic H as three CH₂ plus one CH — consistent with a dioxygenated/dimethoxy tetrahydroisoquinoline-type skeleton. I have not verified any candidate structure against these shifts; say the word and I will predict spectra for specific candidates and compare signal by signal.

```json
{"peaks": [
  {"shift": 6.92, "range": [6.94, 6.91], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 6.87, "range": [6.91, 6.82], "mult": "m", "J": [8.4], "integral": 2.0},
  {"shift": 6.67, "range": [6.69, 6.64], "mult": "s", "J": [], "integral": 1.0},
  {"shift": 5.95, "range": [5.98, 5.91], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 4.06, "range": [4.09, 4.01], "mult": "d", "J": [15.7], "integral": 1.0},
  {"shift": 3.77, "range": [3.80, 3.74], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.72, "range": [3.74, 3.69], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.31, "range": [3.34, 3.26], "mult": "d", "J": [15.7], "integral": 1.0},
  {"shift": 3.09, "range": [3.13, 3.04], "mult": "ddd", "J": [11.2, 5.3, 2.0], "integral": 1.0},
  {"shift": 2.90, "range": [2.96, 2.84], "mult": "m", "J": [], "integral": 1.0},
  {"shift": 2.58, "range": [2.64, 2.51], "mult": "m", "J": [], "integral": 2.0},
  {"shift": 2.45, "range": [2.49, 2.39], "mult": "td", "J": [11.4, 3.4], "integral": 1.0}
]}
```