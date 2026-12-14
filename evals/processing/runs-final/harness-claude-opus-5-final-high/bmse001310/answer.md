## Processing

One pass in MestReNova on `./bmse001310/1H`: Advised Processing (apodisation, zero-fill, FT), automatic phase (ph0 1.4°, ph1 3.0°), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz, DMSO‑d6.

Referencing: the header solvent (DMSO) is confirmed by the residual multiplet at 2.51. There is also a sharp singlet at −0.007 ppm with S/N 8532 — TMS, as expected for a BMRB/BMSE reference sample — so the axis was shifted +0.007 ppm to put TMS exactly at 0.000. The two readings agree to 0.007 ppm, so the scale is solid.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212125/spectrum.png`
**Processed document:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212125/processed.mnova`

## Peak table

No structure was supplied, so integrals are **relative only** — normalised here to the 10.23 singlet = 1.00. They cannot be rounded to whole protons until you tell me the molecular formula.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 10.48 | 10.52–10.42 | s (br) | – | 1.60 |
| 10.23 | 10.26–10.19 | s | – | 1.00 |
| 8.22 | 8.27–8.18 | d | 8.4 | 1.24 |
| 7.11 | 7.17–7.09 | m | – | 2.01 |
| 6.63 | 6.69–6.58 | m (contains t) | ~7.0 | 1.83 |
| 3.92 | 3.96–3.89 | s | – | 5.99 |
| 2.45 | 2.48–2.43 | d | 6.1 | 0.59 |
| 2.20 | 2.26–2.14 | s (br) | – | 5.74 |

Not compound (removed from the list above):
- **2.51** — DMSO‑d6 residual CHD2 quintet (Mnova classified it as solvent; confirmed by position and fine structure).
- **3.36** — H2O in DMSO‑d6. Mnova listed this as compound with 3.53 relative integral and skipped the multiplet fit; at 3.33–3.36 in DMSO with no resolvable J it is water, not substrate.

Where I changed Mnova's labels and why:
- **7.11** and **6.63** were called "s" and "t". Both regions are 40–55 Hz wide and integrate ~2H each, which no singlet or clean triplet does. They are overlapped aromatic multiplets; the 6.63 envelope does carry a ~7 Hz triplet core, so I kept that J as approximate.
- **8.22** is reported as a clean d, J = 8.4 — consistent with an aromatic ortho coupling. An unresolved meta coupling (~1–2 Hz) would make it a dd; the digital resolution here does not settle it.
- **2.20** is 60 Hz wide for a "singlet" with ~6H. Treat it as two coincident singlets (e.g. two methyls) rather than one.
- **2.45** (d, 6.1 Hz) is *not* part of the DMSO quintet — it sits 29 Hz away, far outside the ±4 Hz quintet. It is a genuine small line, either a minor impurity or a real coupled CH. Kept in the table.

The 10.48/10.23 pair are exchangeables (NH and/or OH). Their non-integral 1.6:1.0 ratio means either partial exchange or overlap of more than one exchangeable in the 10.48 envelope — don't build an assignment on those two integrals.

If you give me the structure or formula I will rescale the integrals to the H count and re-examine the 7.11 / 6.63 / 2.20 envelopes against the expected spin system.

```json
{"peaks": [{"shift": 10.48, "range": [10.42, 10.52], "mult": "s", "J": [], "integral": 1.60}, {"shift": 10.23, "range": [10.19, 10.26], "mult": "s", "J": [], "integral": 1.00}, {"shift": 8.22, "range": [8.18, 8.27], "mult": "d", "J": [8.4], "integral": 1.24}, {"shift": 7.11, "range": [7.09, 7.17], "mult": "m", "J": [], "integral": 2.01}, {"shift": 6.63, "range": [6.58, 6.69], "mult": "m", "J": [7.0], "integral": 1.83}, {"shift": 3.92, "range": [3.89, 3.96], "mult": "s", "J": [], "integral": 5.99}, {"shift": 2.45, "range": [2.43, 2.48], "mult": "d", "J": [6.1], "integral": 0.59}, {"shift": 2.20, "range": [2.14, 2.26], "mult": "s", "J": [], "integral": 5.74}]}
```