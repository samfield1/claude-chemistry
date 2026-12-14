**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-170311/spectrum.png` (processed Mnova doc in the same folder).

Processing: Advised Processing (window + FT), automatic phase (ph0 0.5, ph1 0.2), full-auto Whittaker baseline, 500 MHz, D₂O. The header solvent is confirmed by the HDO line. A sharp singlet sat at +0.012 ppm after solvent referencing; that is the DSS/TMS line, so I shifted the axis −0.012 ppm and all shifts below are on that scale (HDO consequently at 4.78).

Integrals: Mnova's auto-scaling to the SMILES used 18 H, which includes the 4 OH + CO₂H. Those are exchanged away in D₂O, so I renormalised to the 12 non-exchangeable protons; the raw relative areas (sum 11.2 for 12 H) round cleanly to 1H/1H/.../2H.

| δ (ppm) | range | mult | J (Hz) | int (H) | assignment |
|---|---|---|---|---|---|
| 7.53 | 7.56–7.49 | d | 15.9 | 1 | ArCH= |
| 7.07 | 7.10–7.05 | d | 2.1 | 1 | H-2 (catechol) |
| 7.01 | 7.04–6.97 | dd | 8.2, 2.1 | 1 | H-6 |
| 6.88 | 6.90–6.84 | d | 8.2 | 1 | H-5 |
| 6.26 | 6.30–6.21 | d | 16.0 | 1 | =CHC(O) |
| 5.32 | 5.36–5.27 | ddd | 11.3, 9.8, 4.7 | 1 | CH–O(acyl) |
| 4.26 | 4.28–4.23 | q (≈ddd, narrow) | 3.3 | 1 | CHOH |
| 3.87 | 3.90–3.83 | dd | 9.9, 3.3 | 1 | CHOH |
| 2.19 | 2.25–2.10 | m | – | 2 | ring CH₂ (diastereotopic) |
| 2.04 | 2.09–1.98 | m | – | 2 | ring CH₂ (diastereotopic) |

Not compound peaks, removed from the table: the singlet at 0.00 (DSS/TMS, reference), HDO at 4.78, and the two tiny 0.02 H "signals" at 7.10/7.05 that Mnova picked as separate multiplets — they are shoulders of the aromatic doublets, not extra protons.

What the data support: J = 15.9/16.0 Hz is reciprocal and fixes the *E* (trans) cinnamoyl double bond; the 2.1/8.2 Hz three-proton pattern fixes a 1,2,4-trisubstituted (3,4-dihydroxyphenyl) ring; the 5.32 ppm CH with two large couplings is the ester-bearing carbon of a cyclohexane bearing two more CHOH and two CH₂. That is a caffeoylquinic acid (chlorogenic acid). The regiochemistry of acylation (3- vs 4- vs 5-O) and the absolute configuration are **not** determined by this 1H spectrum alone — I drew the common chlorogenic acid isomer as the working assignment only; confirming it needs the 13C/HSQC or a reference sample.

```json
{"peaks": [{"shift": 7.53, "range": [7.49, 7.56], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.07, "range": [7.05, 7.10], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.01, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.88, "range": [6.84, 6.90], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.26, "range": [6.21, 6.30], "mult": "d", "J": [16.0], "integral": 1.0}, {"shift": 5.32, "range": [5.27, 5.36], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.26, "range": [4.23, 4.28], "mult": "q", "J": [3.3], "integral": 1.0}, {"shift": 3.87, "range": [3.83, 3.90], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.19, "range": [2.10, 2.25], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.04, "range": [1.98, 2.09], "mult": "m", "J": [], "integral": 2.0}]}
```