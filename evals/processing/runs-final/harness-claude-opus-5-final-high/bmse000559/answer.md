## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase ph0 −3.2 / ph1 +0.3, full‑auto Whittaker baseline, solvent referencing), then GSD peak picking and automatic multiplet analysis.

Checks:
- Solvent is CDCl₃, confirmed by the ¹³C satellites (±104.5 Hz, ¹J ≈ 209 Hz) on the 7.26 singlet — not just taken from the header.
- Sharp singlet at −0.007 ppm with S/N 1270 is TMS; the satellite‑confirmed solvent line says the axis is off by <0.01 ppm, so **no re‑referencing was applied**.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195457/spectrum.png` (processed document `processed.mnova` in the same folder).

No structure was supplied, so integrals cannot be scaled to an H count. I normalised to the olefinic proton at 5.70 = 1.00 H; on that scale the compound signals sum to ≈16 H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (vinyl = 1.00) |
|---|---|---|---|---|
| 5.70 | 5.73–5.65 | m (app. d of quint) | 4.7, 1.7 | 1.00 |
| 4.72 | 4.73–4.70 | m | – | 0.52 |
| 4.00 | 4.06–3.94 | tt | 2.2, 1.2 | 2.12 |
| 2.13 | 2.30–2.02 | m | – | 4.73 |
| 1.88 | 2.02–1.68 | m | – | 6.12 |
| 1.48 | 1.55–1.40 | m | – | 1.47 |

Not compound signals, removed from the table above:
- 7.26 (s, CHCl₃), −0.01 (s, TMS).
- 1.60 (s, 0.93 rel.) — H₂O in CDCl₃ (lit. 1.56). Sharp singlet, no coupling; if your compound is a terpenoid with a vinyl methyl this line could be overlapped by it, worth checking against the ¹³C.
- 1.25 (0.07 rel.) — trace aliphatic impurity/grease.

Two things I did not clean up by hand and you should look at in the Mnova document:
- The 4.72 signal: Mnova integrated only a 0.03 ppm window and skipped the multiplet fit. If this is an exocyclic =CH₂ (2 H, broad, allylically coupled) the true region is wider and the integral is under‑reported.
- The 2.30–1.40 envelope is one continuous massif cut into three regions by the automatic analysis; the 2.13/1.88/1.48 division is a reasonable but not unique partition, and the 1.68–2.02 block contains the water line's baseline shoulder.

Multiplicity labels: Mnova's "dp" at 5.70 and the "tt" at 4.00 are both small‑coupling patterns (allylic/homoallylic, 1–5 Hz); I'd write 5.70 as m with apparent J ≈ 4.7 and 1.7, and 4.00 as a narrow tt — it has no large vicinal partner, which is the most structurally informative fact in the spectrum.

```json
{"peaks": [{"shift": 5.70, "range": [5.73, 5.65], "mult": "m", "J": [4.7, 1.7], "integral": 1.00}, {"shift": 4.72, "range": [4.73, 4.70], "mult": "m", "J": [], "integral": 0.52}, {"shift": 4.00, "range": [4.06, 3.94], "mult": "tt", "J": [2.2, 1.2], "integral": 2.12}, {"shift": 2.13, "range": [2.30, 2.02], "mult": "m", "J": [], "integral": 4.73}, {"shift": 1.88, "range": [2.02, 1.68], "mult": "m", "J": [], "integral": 6.12}, {"shift": 1.48, "range": [1.55, 1.40], "mult": "m", "J": [], "integral": 1.47}]}
```