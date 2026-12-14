**Processed.** 500 MHz, CD₃OD, Advised Processing → autophase (ph0 −1.3, ph1 +0.9) → full‑auto Whittaker baseline → referenced on the CD₃OD quintet (3.329 → 3.310 ppm). A sharp singlet sits at 0.005 ppm (S/N 4911), i.e. TMS 5 ppb off — that confirms the reference, so I made no second correction.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171857/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171857/processed.mnova`

Integrals are relative (no structure given). I scaled them so the two methyl singlets are 3H each; that makes every other line fall within 0.05 H of an integer, and the total is 29 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 5.91 | 5.94–5.88 | d | 1.9 | 1 |
| 4.98 | 5.03–4.95 | d (see note) | 1.9 | 1 |
| 4.05 | 4.09–4.02 | m (quintet‑like) | ~2.8 | 1 |
| 3.39 | 3.44–3.36 | dd | 11.9, 4.2 | 1 |
| 2.15 | 2.21–2.08 | m | — | 1 |
| 1.94 | 2.05–1.85 | m | — | 4 |
| 1.76 | 1.84–1.69 | m | — | 4 |
| 1.63 | 1.69–1.57 | m | — | 3 |
| 1.51 | 1.57–1.43 | m | — | 3 |
| 1.30 | 1.41–1.20 | m | — | 4 |
| 0.98 | 1.03–0.93 | s | — | 3 |
| 0.79 | 0.84–0.74 | s | — | 3 |

Excluded as non‑compound: 4.91 (HDO/CD₃OD‑OH) and 3.33 (CD₃OD CHD₂ quintet), plus 0.005 (TMS).

Notes, separating measurement from judgement:
- The 4.98 signal sits on the edge of the HDO/methanol envelope at 4.91. Mnova fitted it as dd (1.8, 18.4 Hz); the 18.4 Hz component is almost certainly an artefact of that overlap, since the small 1.9 Hz coupling pairs it cleanly with the 5.91 d. Treat it as a 1.9 Hz doublet and treat its integral (raw 0.91 before scaling) as the least reliable in the table.
- 1.63 and 1.51 were reported by Mnova as "ddt" and "qt"; those J sets come from overlapped envelopes in a crowded methylene region and I would not quote them. Same for the 2.15–1.20 region generally: those are unresolved multiplets, and the 4/4/3/3/4 H partition depends on where the integral boundaries are drawn, so individual values carry ±0.5 H.
- Two 3H singlets, one CHOH‑type proton at 4.05, one dd at 3.39, one olefinic/anomeric pair at 5.91/4.98 and ~19 aliphatic H is consistent with a polycyclic terpenoid-type skeleton, but I did not identify the compound and that assignment is unsourced.

```json
{"peaks": [{"shift": 5.91, "range": [5.88, 5.94], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 4.98, "range": [4.95, 5.03], "mult": "d", "J": [1.9], "integral": 1.0}, {"shift": 4.05, "range": [4.02, 4.09], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.39, "range": [3.36, 3.44], "mult": "dd", "J": [11.9, 4.2], "integral": 1.0}, {"shift": 2.15, "range": [2.08, 2.21], "mult": "m", "J": [], "integral": 1.0}, {"shift": 1.94, "range": [1.85, 2.05], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.76, "range": [1.69, 1.84], "mult": "m", "J": [], "integral": 4.0}, {"shift": 1.63, "range": [1.57, 1.69], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.51, "range": [1.43, 1.57], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.30, "range": [1.20, 1.41], "mult": "m", "J": [], "integral": 4.0}, {"shift": 0.98, "range": [0.93, 1.03], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.79, "range": [0.74, 0.84], "mult": "s", "J": [], "integral": 3.0}]}
```