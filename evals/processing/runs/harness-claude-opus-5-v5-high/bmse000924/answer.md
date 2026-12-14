## Processing

One pass in MestReNova on `./bmse000924/1H` (Bruker, 499.84 MHz, DMSO-d6, `zgcppr` = presaturation, NS = 8):

- Advised Processing (exponential window + zero-fill, FT)
- Automatic phase: ph0 = 1.1°, ph1 = 2.1° (essentially in phase already)
- Full-auto Whittaker baseline
- Referencing: DMSO-d5 found at 2.509 → set to 2.500; a sharp singlet then sat at −0.011 ppm with S/N 5084, i.e. real TMS, so the axis was shifted +0.011 ppm to put TMS at 0.000. DMSO then reads 2.511, which is within normal scatter. Both references agree to ~0.01 ppm, so the scale is sound.
- GSD peak picking + automatic multiplet analysis

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185148/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185148/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative**: I normalised to the two cleanest one-proton doublets (7.751 and 7.604, raw area 0.97 each) = 1.00 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (rel. H) |
|---|---|---|---|---|
| 9.075 | 9.11–9.05 | t | 1.5 | 1.8 |
| 7.751 | 7.77–7.73 | d | 2.1 | 1.0 |
| 7.676 | 7.72–7.64 | m | — | 3.4 |
| 7.604 | 7.62–7.57 | d | 1.7 | 1.0 |
| 7.547 | 7.57–7.52 | dd | 8.4, 2.1 | 1.6 |
| 7.430 | 7.47–7.40 | m | — | 5.2 |
| 5.211 | 5.25–5.18 | dd | 7.8, 3.6 | 1.9 |
| 4.541 | 4.62–4.47 | m | — | 2.5 |
| 4.456 | 4.47–4.43 | s | — | 2.9 |

Not compound peaks: 2.511 (quintet, DMSO-d5), 0.000 (s, TMS reference).

Where I overrode the automated output, and the caveats:

- Mnova fitted 7.676 as "dt, J = 1.7, 11.8 Hz". An 11.8 Hz coupling inside a 0.08 ppm aromatic envelope is a fitting artefact of overlapping lines, so I relabelled it **m**. Same for the 7.47–7.40 envelope (5.2 H) — that is a multi-proton overlap, not one multiplet. The whole 7.77–7.40 block integrates to ~12.2 H; the way it is partitioned between the five listed regions is the least reliable part of this table.
- 7.751 (d, 2.1), 7.547 (dd, 8.4, 2.1) and a 8.4 Hz doublet buried in the 7.68 envelope are a consistent 1,2,4-trisubstituted ring; 9.075 (t, 1.5) is a lone H flanked by two meta partners.
- The pulse program is `zgcppr` with the presaturation/carrier at O1 = 2374.1 Hz = 4.750 ppm. Anything within ~0.1 ppm of 4.75 is partially saturated. Nothing sits in the hole, but the downfield edge of the 4.62–4.47 multiplet is the closest and its 2.5 H may be slightly low. The non-integer ratios overall (1.8, 1.6, 2.5, 2.9) are consistent with either this attenuation plus the aromatic overlap, or with the sample not being a single pure component — I would not force them to integers without the structure.
- Give me the SMILES and I will rescale the integrals to the true H count and reassign the overlapped aromatic region.

```json
{"peaks": [{"shift": 9.075, "range": [9.11, 9.05], "mult": "t", "J": [1.5], "integral": 1.8}, {"shift": 7.751, "range": [7.77, 7.73], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.676, "range": [7.72, 7.64], "mult": "m", "J": [], "integral": 3.4}, {"shift": 7.604, "range": [7.62, 7.57], "mult": "d", "J": [1.7], "integral": 1.0}, {"shift": 7.547, "range": [7.57, 7.52], "mult": "dd", "J": [8.4, 2.1], "integral": 1.6}, {"shift": 7.430, "range": [7.47, 7.40], "mult": "m", "J": [], "integral": 5.2}, {"shift": 5.211, "range": [5.25, 5.18], "mult": "dd", "J": [7.8, 3.6], "integral": 1.9}, {"shift": 4.541, "range": [4.62, 4.47], "mult": "m", "J": [], "integral": 2.5}, {"shift": 4.456, "range": [4.47, 4.43], "mult": "s", "J": [], "integral": 2.9}]}
```