## Processing

One pass in MestReNova (Advised Processing → FT, automatic phase, full‑auto Whittaker baseline, solvent reference, GSD peak pick + multiplet analysis):

- 500 MHz, DMSO‑d6
- Phase applied: ph0 = 1.3, ph1 = 3.0
- Referenced on the DMSO line (2.509 → 2.500), then re‑referenced on the TMS singlet (−0.005 → 0.000; S/N 40). TMS and the solvent line agree to 0.005 ppm, so the axis is solid.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210607/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210607/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative**, normalised to the sharp 0.82 ppm methyl singlet = 3.00 H. Total compound integral on that scale is ≈ 21.4 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) | Note |
|---|---|---|---|---|---|
| 8.90 | 8.90–8.89 | br s | – | 0.10 | minor component / exchangeable |
| 8.68 | 8.69–8.67 | br s | – | 0.10 | minor component / exchangeable |
| 8.57 | 8.59–8.55 | br s | – | 0.77 | exchangeable (NH/OH), broadened |
| 8.52 | 8.54–8.50 | br s | – | 0.77 | exchangeable (NH/OH), broadened |
| 6.94 | 6.95–6.94 | br s | – | 0.11 | minor |
| 6.62 | 6.65–6.59 | br s | – | 0.86 | exchangeable, broadened |
| 6.41 | 6.43–6.39 | br s | – | 0.88 | exchangeable, broadened |
| 5.91 | 5.92–5.90 | br s | – | 0.09 | minor |
| 3.37 | 3.41–3.35 | s (br) | – | – | **H2O** — not compound, excluded |
| 2.65 | 2.73–2.58 | m (contains dd) | ≈15.5, 8.4 | 1.96 | 15.5 Hz is geminal |
| 2.50 | 2.52–2.49 | quint | ≈1.9 | – | **DMSO‑d5** — excluded |
| 2.43 | 2.48–2.38 | m | – | 0.98 | |
| 2.12 | 2.24–2.00 | m | – | 3.55 | |
| 1.91 | 1.99–1.84 | m | – | 1.73 | |
| 1.74 | 1.79–1.69 | m | – | 0.85 | |
| 1.42 | 1.64–1.21 | m | – | 5.67 | envelope, several CH2 |
| 0.82 | 0.86–0.79 | s | – | 3.00 | quaternary CH3 (reference for scaling) |
| 0.00 | – | s | – | – | **TMS** — excluded |

Touch‑ups I made to the automated output: Mnova called the 8.57/8.52 and 6.62/6.41 humps "s" — they are broad, partially exchange‑averaged singlets, not resolved singlets; the 2.65 multiplet was labelled "pd, 8.4/15.5", which is not a real pentet‑of‑doublets, it is overlapping dd's with a ~15.5 Hz geminal coupling; and 3.37 (34 relative units), 2.505 and 0.00 were moved out of the compound list as water, residual DMSO‑d5 and TMS.

What I verified vs. inferred: the shifts, ranges, relative integrals and the two J values come from the processed data. The assignment of 3.37/2.50/0.00 to water/DMSO/TMS is mine, from position and lineshape. The "exchangeable" labels on the four broad downfield lines are an inference from their width and from DMSO‑d6 as solvent — a D2O shake would confirm them. If you give me the structure I will rescale the integrals to the true H count and reconcile the 1:1‑looking pairs at 8.57/8.52 and 6.62/6.41 (they look like either two NH environments or a ~1:1 rotamer/epimer pair).

```json
{"peaks": [{"shift": 8.90, "range": [8.90, 8.89], "mult": "br s", "J": [], "integral": 0.10}, {"shift": 8.68, "range": [8.69, 8.67], "mult": "br s", "J": [], "integral": 0.10}, {"shift": 8.57, "range": [8.59, 8.55], "mult": "br s", "J": [], "integral": 0.77}, {"shift": 8.52, "range": [8.54, 8.50], "mult": "br s", "J": [], "integral": 0.77}, {"shift": 6.94, "range": [6.95, 6.94], "mult": "br s", "J": [], "integral": 0.11}, {"shift": 6.62, "range": [6.65, 6.59], "mult": "br s", "J": [], "integral": 0.86}, {"shift": 6.41, "range": [6.43, 6.39], "mult": "br s", "J": [], "integral": 0.88}, {"shift": 5.91, "range": [5.92, 5.90], "mult": "br s", "J": [], "integral": 0.09}, {"shift": 2.65, "range": [2.73, 2.58], "mult": "m", "J": [15.5, 8.4], "integral": 1.96}, {"shift": 2.43, "range": [2.48, 2.38], "mult": "m", "J": [], "integral": 0.98}, {"shift": 2.12, "range": [2.24, 2.00], "mult": "m", "J": [], "integral": 3.55}, {"shift": 1.91, "range": [1.99, 1.84], "mult": "m", "J": [], "integral": 1.73}, {"shift": 1.74, "range": [1.79, 1.69], "mult": "m", "J": [], "integral": 0.85}, {"shift": 1.42, "range": [1.64, 1.21], "mult": "m", "J": [], "integral": 5.67}, {"shift": 0.82, "range": [0.86, 0.79], "mult": "s", "J": [], "integral": 3.00}]}
```