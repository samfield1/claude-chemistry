## Processing

One pass through MestReNova, then one corrective call:

- **FT/phase/baseline:** Advised Processing (1H), automatic phase (ph0 −1.4, ph1 +0.2), full-auto Whittaker baseline.
- **Solvent:** the acqus header says **D2O, but the spectrum is CDCl3** — the 7.25 ppm singlet carries ¹³C satellites at ±104.5 Hz (¹*J*CH = 209 Hz, diagnostic of CHCl₃). I re-ran with `solvent='CDCl3'`.
- **Reference:** CDCl₃ set to 7.260 put the sharp singlet at 0.009; TMS is clearly present (S/N ~2.8 × 10⁴), so I moved it to 0.000 (a −0.009 ppm shim). The satellite-confirmed solvent line and the TMS line agree to 0.01 ppm, so the axis is sound.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-195437/spectrum.png`
Processed document: `.../1H-mnova-195437/processed.mnova` (carries the solvent reference, not the −0.009 shim)

## Peak table

Integrals are **relative**, normalised to the olefinic proton = 1.00 (no structure was given, so I can't round to whole H).

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral | Note |
|---|---|---|---|---|---|
| 5.46 | 5.49–5.43 | tt | 3.1, 1.5 | 1.00 | one olefinic H; small J's = allylic/homoallylic, trisubstituted or ring alkene |
| 3.98 | 4.02–3.93 | m | – | 2.43 | O–CH₂ / O–CH region |
| 2.40 | 2.43–2.35 | m (dt-like) | ~8.6, 5.6 | 1.45 | overlapped with the envelope below |
| 2.25 | 2.34–2.18 | m | – | 2.79 | |
| 2.11 | 2.16–2.07 | m | – | 2.12 | |
| 1.17 | 1.19–1.14 | m | – | 1.29 | Mnova called this "d, 8.6"; it shares its J with the 2.40 line and sits on the grease envelope — I would not quote a J here |
| **1.28** | 1.31–1.24 | s (br) | – | 4.33 | **not compound**: aliphatic hydrocarbon/grease CH₂ |
| **0.83** | 0.86–0.78 | s | – | 4.43 | **not compound**: chain-terminal CH₃ of the same contaminant |
| **0.00** | 0.03–−0.03 | s | – | 8.90 | **TMS** |
| **7.25** | – | s | (¹³C sat. 209) | – | **residual CHCl₃** |

Why I call 1.28/0.83 contaminant rather than two methyl singlets: at any integer assignment for them (3H or 6H each) the olefinic line comes out at 0.7–1.5 H, i.e. non-integral. As a non-stoichiometric impurity pair they are self-consistent, and their appearance together with a very large TMS line says the sample is dilute. The 2.43–2.07 region is really one overlapped envelope (total 6.36 relative); I kept Mnova's three sub-multiplets, but only the 5.46 tt has J values I would quote in an SI.

What I did not do: assign a structure. With a SMILES I can rescale the integrals to the H count and re-check the multiplets.

```json
{"peaks": [{"shift": 5.46, "range": [5.49, 5.43], "mult": "tt", "J": [3.1, 1.5], "integral": 1.0}, {"shift": 3.98, "range": [4.02, 3.93], "mult": "m", "J": [], "integral": 2.43}, {"shift": 2.4, "range": [2.43, 2.35], "mult": "m", "J": [], "integral": 1.45}, {"shift": 2.25, "range": [2.34, 2.18], "mult": "m", "J": [], "integral": 2.79}, {"shift": 2.11, "range": [2.16, 2.07], "mult": "m", "J": [], "integral": 2.12}, {"shift": 1.17, "range": [1.19, 1.14], "mult": "m", "J": [], "integral": 1.29}]}
```
(TMS 0.00, CHCl₃ 7.25, and the grease lines at 1.28/0.83 are excluded from the JSON as non-compound.)