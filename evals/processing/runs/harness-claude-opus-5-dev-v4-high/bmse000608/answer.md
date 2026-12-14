## Processing

One pass in MestReNova on `./bmse000608/1H`: Advised Processing (FT with the acquisition's window/zero-fill), automatic phase (ph0 −1.6°, ph1 0.1°), full-auto Whittaker baseline, then referencing on the solvent (residual DMSO multiplet moved 2.508 → 2.500 ppm). Header solvent DMSO is confirmed by the CHD2 multiplet at 2.50 and the HDO singlet at 3.33, so no corrective re-reference was needed.

Spectrum (500 MHz, DMSO-d6): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171000/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-171000/processed.mnova`

Mnova's relative integrals came out at ≈1.0 per proton already, so I rounded to whole H; the five exchangeable OH signals read low (0.44–0.90) as expected for exchanging protons.

## Peak table (500 MHz, DMSO-d6)

| δ (ppm) | range (ppm) | mult | J (Hz) | int (H) | assignment (inferred) |
|---|---|---|---|---|---|
| 7.06 | 7.08–7.04 | d | 2.0 | 1 | Ar H, meta-coupled only |
| 7.01 | 7.04–6.98 | d | 8.4 | 1 | Ar H ortho to O-glycoside |
| 6.89 | 6.92–6.86 | dd | 8.4, 2.0 | 1 | Ar H |
| 6.47 | 6.50–6.43 | dt | 15.9, 1.7 | 1 | ArCH= (trans) |
| 6.28 | 6.32–6.23 | dt | 15.9, 5.2 | 1 | =CH–CH2 |
| 5.21 | 5.23–5.19 | d | 5.0 | 1 | sugar OH (exch.) |
| 5.06 | 5.09–5.02 | d | 4.5 | 1 | sugar OH (exch.) |
| 5.00 | 5.02–4.97 | d | 5.2 | 1 | sugar OH (exch.) |
| 4.89 | 4.91–4.85 | d | 7.2 | 1 | anomeric H-1′ (β) |
| 4.81 | 4.84–4.78 | t | 5.4 | 1 | allylic CH2–OH (exch.) |
| 4.52 | 4.55–4.49 | t | ~5.7 | 1 | H-6′ OH (exch.) |
| 4.09 | 4.12–4.06 | td | 5.3, 1.7 | 2 | =CH–CH2OH |
| 3.78 | 3.80–3.76 | s | – | 3 | OCH3 |
| 3.66 | 3.70–3.62 | ddd | 11.8, 5.2, 2.0 | 1 | H-6′a |
| 3.44 | 3.48–3.40 | ddd (≈dt) | 11.8, 6.0, 6.0 | 1 | H-6′b |
| 3.26 | 3.32–3.19 | m | – | 3 | H-3′, H-4′, H-5′ |
| 3.15 | 3.19–3.11 | ddd (≈td) | 8.8, 8.8, 5.2 | 1 | H-2′ |

Not compound: 3.33 (s, HDO), 2.50 (quintet, DMSO-d5), 1.23 (trace aliphatic impurity/grease).

Compound integrals sum to 22 H. Changes I made to Mnova's automatic output: merged nothing, but relabelled 4.52 as a triplet (its 5.2/6.3 Hz pair is one unresolved t), 3.44 and 3.15 from dt/td to ddd-type patterns with the J values written reciprocally (11.8 Hz geminal shared with 3.66; 8.8 Hz ring vicinal), and moved HDO/DMSO/grease out of the compound list.

## Structure

The pattern — a 1,2,4-trisubstituted guaiacyl ring (d 2.0 / d 8.4 / dd), one OCH3, a trans-propenyl with CH2OH (J = 15.9 Hz, CH2 at 4.09 coupled to an OH triplet at 4.81), a β-anomeric doublet at 4.89 (J = 7.2 Hz) and four exchangeable sugar OH — matches coniferin (coniferyl alcohol 4-O-β-D-glucoside), C16H22O8, MW 342.34, InChIKey SFLMUHDGSQZDOW-FAOXUISGSA-N (computed, shown above). This assignment is inferred from the spectrum, not from the dataset metadata; the 1H data alone fix the glucose anomeric configuration (β, J1′,2′ = 7.2 Hz) but not the full sugar stereochemistry, which I took from the common natural product.

```json
{"peaks": [
  {"shift": 7.06, "range": [7.04, 7.08], "mult": "d", "J": [2.0], "integral": 1.0},
  {"shift": 7.01, "range": [6.98, 7.04], "mult": "d", "J": [8.4], "integral": 1.0},
  {"shift": 6.89, "range": [6.86, 6.92], "mult": "dd", "J": [8.4, 2.0], "integral": 1.0},
  {"shift": 6.47, "range": [6.43, 6.50], "mult": "dt", "J": [15.9, 1.7], "integral": 1.0},
  {"shift": 6.28, "range": [6.23, 6.32], "mult": "dt", "J": [15.9, 5.2], "integral": 1.0},
  {"shift": 5.21, "range": [5.19, 5.23], "mult": "d", "J": [5.0], "integral": 1.0},
  {"shift": 5.06, "range": [5.02, 5.09], "mult": "d", "J": [4.5], "integral": 1.0},
  {"shift": 5.00, "range": [4.97, 5.02], "mult": "d", "J": [5.2], "integral": 1.0},
  {"shift": 4.89, "range": [4.85, 4.91], "mult": "d", "J": [7.2], "integral": 1.0},
  {"shift": 4.81, "range": [4.78, 4.84], "mult": "t", "J": [5.4], "integral": 1.0},
  {"shift": 4.52, "range": [4.49, 4.55], "mult": "t", "J": [5.7], "integral": 1.0},
  {"shift": 4.09, "range": [4.06, 4.12], "mult": "td", "J": [5.3, 1.7], "integral": 2.0},
  {"shift": 3.78, "range": [3.76, 3.80], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.66, "range": [3.62, 3.70], "mult": "ddd", "J": [11.8, 5.2, 2.0], "integral": 1.0},
  {"shift": 3.44, "range": [3.40, 3.48], "mult": "ddd", "J": [11.8, 6.0, 6.0], "integral": 1.0},
  {"shift": 3.26, "range": [3.19, 3.32], "mult": "m", "J": [], "integral": 3.0},
  {"shift": 3.15, "range": [3.11, 3.19], "mult": "ddd", "J": [8.8, 8.8, 5.2], "integral": 1.0}
]}
```