## Processing

One pass through MestReNova: Advised Processing (FT with window/zero-fill), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz, CDCl₃.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202113/spectrum.png`
Processed document (openable in Mnova): `.../1H-mnova-202113/processed.mnova`

**Referencing decision (the two automatic checks disagreed, so I picked one).** Mnova's solvent reference put a line at 7.260, and after that the sharp, very intense singlet near zero sat at −0.005; I set that to 0.000 (TMS). Those two independent references agree to 0.005 ppm. The other check claimed a satellite-confirmed CHCl₃ line at 7.019 (which would demand +0.241 ppm on the whole axis); I rejected it, because that shift would put the intense sharp singlet at +0.241 ppm, where no real line belongs (TMS 0.00, grease ~0.07–0.13). I therefore kept the TMS-referenced axis. If you disagree, every shift below moves +0.241.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 10.68 | 10.74–10.62 | s (sharp, H-bonded OH) | – | 1.0 |
| 7.88 | 7.92–7.85 | dd | 8.0, 1.8 | 1.0 |
| 7.47 | 7.52–7.44 | ddd | 8.4, 7.2, 1.8 | 1.0 |
| 6.99 | 7.04–6.96 | dd | 8.4, 1.1 | 1.0 |
| 6.89 | 6.93–6.86 | ddd | 8.2, 7.2, 1.1 | 1.0 |
| 4.50 | 4.55–4.45 | m (t-like) | ~4.8 | 2.9 |
| 3.99 | 4.03–3.95 | m | – | 3.0 |
| 1.99 | 2.03–1.95 | br m | – | 1.2 |

Notes on the table:
- Integrals are relative, normalised so that each aromatic multiplet = 1.00 H (no structure was supplied, so there is no absolute scale). On that scale the 4.50 and 3.99 signals are ~2.9–3.0 and the 1.99 signal ~1.2.
- J values were reciprocated: the 8.7 Hz Mnova printed at 7.473 is the same coupling as the 8.4 Hz at 6.992, so I report 8.4 for both; 8.0/8.2 is the H5–H6 pair.
- Excluded from the compound list: 0.000 (TMS, S/N 7×10⁴), 0.13 (silicone grease), 1.25 (trace aliphatic/water). All three are <2% of the analyte intensity.
- The four-spin aromatic pattern (one H strongly deshielded at 7.88, two ortho-type and one meta-type coupling set) plus a 10.68 ppm sharp OH is a 1,2-disubstituted phenol with the OH chelated to an adjacent carbonyl, i.e. a salicylate ester. The shifts of the 4.50 / 3.99 / ~2.0 trio match a 2-hydroxyethyl ester (OCH₂ / CH₂OH / CH₂OH's OH, 2:2:1), but the measured 3:3:1 ratio does not. I did not establish the identity and am not asserting one; a ¹³C or COSY/HSQC would settle whether 3.99 is an OCH₃ (singlet) or an OCH₂ (coupled to 4.50).

```json
{"peaks": [{"shift": 10.68, "range": [10.62, 10.74], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.88, "range": [7.85, 7.92], "mult": "dd", "J": [8.0, 1.8], "integral": 1.0}, {"shift": 7.47, "range": [7.44, 7.52], "mult": "ddd", "J": [8.4, 7.2, 1.8], "integral": 1.0}, {"shift": 6.99, "range": [6.96, 7.04], "mult": "dd", "J": [8.4, 1.1], "integral": 1.0}, {"shift": 6.89, "range": [6.86, 6.93], "mult": "ddd", "J": [8.2, 7.2, 1.1], "integral": 1.0}, {"shift": 4.50, "range": [4.45, 4.55], "mult": "m", "J": [], "integral": 2.9}, {"shift": 3.99, "range": [3.95, 4.03], "mult": "m", "J": [], "integral": 3.0}, {"shift": 1.99, "range": [1.95, 2.03], "mult": "br m", "J": [], "integral": 1.2}]}
```