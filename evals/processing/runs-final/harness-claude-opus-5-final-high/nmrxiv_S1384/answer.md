## Processing

One pass in MestReNova on `./nmrxiv_S1384/1H`:

- Advised Processing (apodisation, zero-fill, FT)
- Automatic phase correction: ph0 −1.2, ph1 −1.3
- Full-auto Whittaker baseline
- Referenced on the solvent: residual HDO moved 4.701 → 4.790 ppm (D₂O; no TMS/DSS/TSP singlet near 0 ppm is present, so HDO is the only available reference — it is temperature-sensitive, so treat the absolute axis as ±0.02 ppm)
- GSD peak picking, classification, automatic multiplet analysis

Header solvent (D₂O) is consistent with what the spectrum shows. 600 MHz.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213327/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-213327/processed.mnova`

## Peak table

No structure was supplied, so integrals are relative. I normalised to the anomeric-type doublet at 4.39 ppm = 1.00 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 4.39 | 4.41–4.37 | d | 7.9 | 1.00 |
| 3.75 | 3.77–3.72 | dd | 11.2, 2.1 | 1.01 |
| 3.64 | 3.67–3.61 | m | – | 4.04 |
| 3.54 | 3.60–3.50 | m | – | 10.11 |
| 3.41 | 3.43–3.37 | m | – | 4.07 |
| 3.26 | 3.29–3.23 | t (app., dd) | 9.9, 9.1 | 1.00 |
| 3.08 | 3.11–3.05 | dd | 9.4, 7.9 | 1.01 |

Total 22.2 relative H.

Changes I made to Mnova's automatic output:

- **Removed δ 4.789 (0.33 rel.)** — residual HDO, sitting exactly on the reference point. Mnova itself skipped its multiplet analysis.
- **δ 3.41** Mnova called "d, J = 7.3". With a 4 H integral over a 60 Hz-wide crowded region this is an overlapped envelope, not a doublet; J dropped and relabelled **m**. Same reasoning keeps δ 3.64 and 3.54 as **m**.
- **δ 3.26** reported as dd 9.1/9.9 — the two couplings are equal within the linewidth, so a chemist writes it as an apparent triplet, J ≈ 9.5 Hz.

What I verified vs. inferred: the shifts, J values and relative areas come from the Mnova analysis of the processed FID. The multiplicity relabelling and the water assignment are my reading of that output.

One caveat worth flagging before you use this: the 3.0–3.8 ppm envelope (δ 3.54 alone is 10 H) is a sugar-like ring-proton pile-up, and anything resonating between about 4.70 and 4.85 ppm is buried under HDO — a second anomeric proton could be hidden there. If you need the full count, run it at elevated temperature (shifts HDO upfield) or with presaturation, and give me the SMILES so the integrals can be scaled to the true H count.

```json
{"peaks": [{"shift": 4.39, "range": [4.37, 4.41], "mult": "d", "J": [7.9], "integral": 1.00}, {"shift": 3.75, "range": [3.72, 3.77], "mult": "dd", "J": [11.2, 2.1], "integral": 1.01}, {"shift": 3.64, "range": [3.61, 3.67], "mult": "m", "J": [], "integral": 4.04}, {"shift": 3.54, "range": [3.50, 3.60], "mult": "m", "J": [], "integral": 10.11}, {"shift": 3.41, "range": [3.37, 3.43], "mult": "m", "J": [], "integral": 4.07}, {"shift": 3.26, "range": [3.23, 3.29], "mult": "t", "J": [9.5], "integral": 1.00}, {"shift": 3.08, "range": [3.05, 3.11], "mult": "dd", "J": [9.4, 7.9], "integral": 1.01}]}
```