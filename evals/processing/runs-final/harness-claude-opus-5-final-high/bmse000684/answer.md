## Processing

One pass in MestReNova on `./bmse000684/1H` (Bruker, 499.84 MHz, zg30, NS = 16, header solvent EtOD = ethanol‑d6):

- Advised Processing (window + FT + zero‑fill), automatic phase (ph0 −1.2, ph1 +0.6)
- full‑auto Whittaker baseline
- referenced on the TMS singlet (S/N 7836), which sat at +0.029 ppm after solvent referencing; −0.029 ppm applied to the axis and all tables
- GSD peak picking, classification, automatic multiplet analysis

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-201508/spectrum.png`
Processed document: `.../processed.mnova` (carries Mnova's solvent reference, not the TMS re‑reference above)

## Peak table

No structure was supplied, so integrals are relative; I normalised the 6.92 line to 1.00 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 6.92 | 6.95–6.90 | t | 1.4 | 1.00 | compound, ArH |
| 6.75 | 6.80–6.70 | m (two overlapping d) | – | 2.09 | compound, 2 ArH |
| 5.36 | 5.52–5.20 | br s | – | 6.3 | OH / HDO (exchange), not compound |
| 4.94 | 4.97–4.92 | s | – | 1.00 | compound (or a second exchangeable H) |
| 3.56 | 3.59–3.54 | m | – | 1.03 | residual ethanol‑d6 CH2 |
| 1.11 | 1.14–1.08 | m | – | 1.25 | residual ethanol‑d6 CH3 |
| 0.00 | 0.02–−0.01 | s | – | 1.14 | TMS, internal reference |

What I changed from the automated output: the three lines Mnova listed at 5.425 / 5.357 / 5.289 are shoulders of one broad exchange envelope, so I merged them into a single 5.52–5.20 integral and called it br s rather than "s"; 1.11, 3.56 and 0.00 are assigned as ethanol‑d6 residual and TMS (the 1.11/3.56 pair matches the published ethanol‑d6 residual values exactly, and ethanol‑d6 OH sits at ~5.2), so they are not compound signals; 0.00 is relabelled s.

Points to be aware of:
- The 6.80–6.70 multiplet is a two‑proton envelope; Mnova did not fit J. With 6.92 appearing as a 1.4 Hz triplet (meta/para couplings only), the aromatic set looks like three protons on a 1,2,4‑ or 1,3,5‑pattern ring, but I did not resolve the ortho coupling and I will not quote a J I cannot see.
- The 4.94 singlet has the same area as the 6.92 proton. Whether it is a real CH (e.g. anomeric) or an exchangeable OH cannot be decided from this one spectrum; a D2O shake or a 13C/HSQC would settle it.
- Anything between ~3.4 and 5.5 that belongs to the sample is buried under the ethanol CH2 and the exchange envelope. If the sample has aliphatic/sugar protons there, this spectrum cannot integrate them — rerun in D2O or methanol‑d4.
- I did not verify a compound identity; the dataset carries no title file and I am not inferring one from the shifts.

```json
{"peaks": [{"shift": 6.92, "range": [6.95, 6.90], "mult": "t", "J": [1.4], "integral": 1.0}, {"shift": 6.75, "range": [6.80, 6.70], "mult": "m", "J": [], "integral": 2.09}, {"shift": 5.36, "range": [5.52, 5.20], "mult": "br s", "J": [], "integral": 6.3}, {"shift": 4.94, "range": [4.97, 4.92], "mult": "s", "J": [], "integral": 1.0}, {"shift": 3.56, "range": [3.59, 3.54], "mult": "m", "J": [], "integral": 1.03}, {"shift": 1.11, "range": [1.14, 1.08], "mult": "m", "J": [], "integral": 1.25}, {"shift": 0.0, "range": [0.02, -0.01], "mult": "s", "J": [], "integral": 1.14}]}
```