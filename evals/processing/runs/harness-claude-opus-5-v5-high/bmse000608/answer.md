**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184406/spectrum.png` (Mnova doc alongside it)

Processing: Advised Processing (FT, window, zero-fill), automatic phase (ph0 −1.6°, ph1 0.1°), full-auto Whittaker baseline, GSD peak picking + automatic multiplets. Referencing: the header solvent (DMSO-d6) is confirmed by the CHD2 quintet at 2.50 and HDO at 3.33, and TMS sits at −0.001 ppm, so the solvent reference and the internal standard agree — no correction applied.

**What it is.** 1,2,4-trisubstituted ring (d 2.0 / d 8.4 / dd 8.4, 2.0), one OCH3, a *trans* CH=CH (J = 15.8), an allylic CH2OH, and a β-pyranosyl unit (anomeric d, J = 7.2, plus three OH doublets and two OH triplets). That is coniferin (coniferyl alcohol 4-O-β-D-glucoside), C16H22O8, 22 H. Integrals below are scaled so that OCH3 = 3.00 H (not to the raw 22 H total, because the HDO singlet at 3.33 falls inside the compound's envelope and distorts a global normalisation).

| δ (ppm) | range | mult | J (Hz) | integral (obs) | H | assignment |
|---|---|---|---|---|---|---|
| 7.06 | 7.08–7.04 | d | 2.0 | 1.02 | 1 | H-2 (Ar) |
| 7.01 | 7.04–6.98 | d | 8.4 | 1.02 | 1 | H-5 (Ar) |
| 6.89 | 6.92–6.86 | dd | 8.4, 2.0 | 0.96 | 1 | H-6 (Ar) |
| 6.47 | 6.50–6.43 | dt | 15.8, 1.6 | 0.97 | 1 | ArCH= (H-7) |
| 6.28 | 6.32–6.23 | dt | 15.8, 5.2 | 1.00 | 1 | =CH–CH2 (H-8) |
| 5.21 | 5.23–5.19 | d | 5.0 | 0.93 | 1 | sugar OH |
| 5.06 | 5.09–5.02 | d | 4.5 | 0.91 | 1 | sugar OH |
| 5.00 | 5.02–4.97 | d | 5.2 | 0.89 | 1 | sugar OH |
| 4.89 | 4.91–4.85 | d | 7.2 | 0.76 | 1 | H-1′ (anomeric, β) |
| 4.81 | 4.84–4.78 | t | 5.4 | 0.46 | 1 | CH2**OH** (allylic) |
| 4.52 | 4.55–4.49 | t | 5.7 | 0.67 | 1 | 6′-OH |
| 4.09 | 4.12–4.06 | td | 5.3, 1.6 | 1.99 | 2 | =CH–C**H2**OH |
| 3.78 | 3.80–3.76 | s | – | 3.00 | 3 | OCH3 |
| 3.66 | 3.70–3.62 | ddd | 11.8, 5.2, 2.0 | 1.05 | 1 | H-6′a |
| 3.44 | 3.48–3.40 | dt | 11.8, 6.0 | 1.05 | 1 | H-6′b |
| 3.26 | 3.32–3.19 | m | – | 3.35 | 3 | H-2′, H-3′, H-5′ |
| 3.15 | 3.19–3.11 | td | 8.8, 5.2 | 1.07 | 1 | H-4′ |

Not from the compound: 3.33 (HDO), 2.50 (DMSO-*d*5), 1.23 (aliphatic impurity, ~0.1 H), −0.00 (TMS).

Two things to note rather than smooth over: the five exchangeable OH signals integrate 0.46–0.93 H because of partial exchange with residual water, and the anomeric doublet at 4.89 reads 0.76 H only because the GSD deconvolution splits its upfield line against the 4.81 OH triplet — the two regions together hold 2 H. The 3.26 multiplet sits on the HDO foot, so its 3.35 H is an upper bound on 3 H.

```json
{"peaks": [
  {"shift": 7.06, "range": [7.08, 7.04], "mult": "d", "J": [2.0], "integral": 1.0},
  {"shift": 7.01, "range": [7.04, 6.98], "mult": "d", "J": [8.4], "integral": 1.0},
  {"shift": 6.89, "range": [6.92, 6.86], "mult": "dd", "J": [8.4, 2.0], "integral": 1.0},
  {"shift": 6.47, "range": [6.50, 6.43], "mult": "dt", "J": [15.8, 1.6], "integral": 1.0},
  {"shift": 6.28, "range": [6.32, 6.23], "mult": "dt", "J": [15.8, 5.2], "integral": 1.0},
  {"shift": 5.21, "range": [5.23, 5.19], "mult": "d", "J": [5.0], "integral": 1.0},
  {"shift": 5.06, "range": [5.09, 5.02], "mult": "d", "J": [4.5], "integral": 1.0},
  {"shift": 5.00, "range": [5.02, 4.97], "mult": "d", "J": [5.2], "integral": 1.0},
  {"shift": 4.89, "range": [4.91, 4.85], "mult": "d", "J": [7.2], "integral": 1.0},
  {"shift": 4.81, "range": [4.84, 4.78], "mult": "t", "J": [5.4], "integral": 1.0},
  {"shift": 4.52, "range": [4.55, 4.49], "mult": "t", "J": [5.7], "integral": 1.0},
  {"shift": 4.09, "range": [4.12, 4.06], "mult": "td", "J": [5.3, 1.6], "integral": 2.0},
  {"shift": 3.78, "range": [3.80, 3.76], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.66, "range": [3.70, 3.62], "mult": "ddd", "J": [11.8, 5.2, 2.0], "integral": 1.0},
  {"shift": 3.44, "range": [3.48, 3.40], "mult": "dt", "J": [11.8, 6.0], "integral": 1.0},
  {"shift": 3.26, "range": [3.32, 3.19], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 3.15, "range": [3.19, 3.11], "mult": "td", "J": [8.8, 5.2], "integral": 1.0}
]}
```