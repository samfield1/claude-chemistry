## Processing

One pass in MestReNova on `./bmse000586/1H`: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.5, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis. 500 MHz.

**Solvent correction (important).** The acqus header says D2O, but there is no HDO line at 4.79. The spectrum instead shows a sharp line at 2.50 (quintet-topped, DMSO-d6 residual) and a broad line at 3.33 (HDO in DMSO), and — decisively — an exchangeable triplet at 4.43 (J = 5.1 Hz) that is reciprocally coupled into the 3.40 CH2 (td, 6.4/5.1). Resolved OH–CH2 coupling cannot survive in D2O. I re-referenced to DMSO-d6 (2.507 → 2.500, a −0.007 ppm shift only, so the axis barely moved).

Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200233/spectrum.png`
Processed document: `…/1H-mnova-200233/processed.mnova`

## Peak table

Integrals are relative — no structure was given, so there is no H count to scale to. I normalised to the 1.68 multiplet = 2.00 H, justified internally: the 3.40 and 1.68 multiplets are mutually coupled (6.4 Hz) and integrate equally (2.54 vs 2.56 raw), so they are a 2H/2H pair.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | note |
|---|---|---|---|---|---|
| 8.00 | 8.02–7.99 | s | – | 0.49 | sharp 1-line singlet; sub-stoichiometric, likely formate/formamide-type impurity or a fast-exchanging NH |
| 6.42 | 6.44–6.40 | br s | – | 1.81 (≈2H) | exchangeable (NH2-type) |
| 4.43 | 4.45–4.40 | t | 5.1 | 0.65 (≈1H) | OH; broad lines are under-integrated by GSD |
| 3.72 | 3.74–3.67 | m | – | 5.81 (≈6H) | Mnova labels this "s", but the envelope is 35 Hz wide — overlapping signals, not one singlet |
| 3.40 | 3.44–3.36 | td | 6.4, 5.1 | 1.99 (2H) | CH2–OH: t to the adjacent CH2, d to the OH at 4.43 |
| 1.68 | 1.73–1.64 | m (quintet-like) | ≈6.8 | 2.01 (2H) | central CH2 of a –CH2CH2CH2– unit |

Solvent/water lines, excluded from the compound list: 3.33 (HDO; Mnova's "d, J = 1.0" is a GSD artifact on a broad line) and 2.50 (DMSO-d6).

What I verified vs inferred: shifts, J values, multiplet ranges and relative areas come from the processed data. The DMSO-d6 assignment is inferred from fine structure (OH coupling + 2.50/3.33 pair) against the header. Two caveats worth knowing before you use the integrals quantitatively: a compound resonance could be hidden under the 2.50 DMSO or 3.33 water lines (in the first, D2O-referenced pass Mnova lumped a 2.53–2.46 multiplet as compound), and the 3.72 "6H" is an unresolved envelope that may be two or three distinct environments. Give me the SMILES and I'll re-run with integrals scaled to the H count and deconvolve that region.

```json
{"peaks": [
  {"shift": 8.00, "range": [8.02, 7.99], "mult": "s", "J": [], "integral": 0.49},
  {"shift": 6.42, "range": [6.44, 6.40], "mult": "br s", "J": [], "integral": 1.81},
  {"shift": 4.43, "range": [4.45, 4.40], "mult": "t", "J": [5.1], "integral": 0.65},
  {"shift": 3.72, "range": [3.74, 3.67], "mult": "m", "J": [], "integral": 5.81},
  {"shift": 3.40, "range": [3.44, 3.36], "mult": "td", "J": [6.4, 5.1], "integral": 1.99},
  {"shift": 1.68, "range": [1.73, 1.64], "mult": "m", "J": [], "integral": 2.01}
]}
```