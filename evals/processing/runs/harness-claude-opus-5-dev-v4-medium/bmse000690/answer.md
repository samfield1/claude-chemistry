**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-172410/spectrum.png` (Mnova doc: `.../processed.mnova`)

Processing (all in MestReNova, nothing hand-rolled): Advised Processing (apodization/zero-fill/FT), automatic phase (ph0 −1.2, ph1 +0.6), full-auto Whittaker baseline, then GSD peak picking + automatic multiplet analysis.

**Referencing decision.** There is a sharp, intense singlet at +0.028 ppm (S/N ~8800) — added TMS. I set it to 0.00. That is corroborated by the solvent: the header says EtOD, and after the shift the residual ethanol lines fall at 1.11 (CH₃) and 3.56 (CH₂), exactly the literature values for ethanol-d₆ residual (1.11 / 3.56 / OH 5.19); before the shift they sat 0.03 ppm too high. So the −0.028 ppm correction is applied in the table below.

**Integrals.** No structure was given, so Mnova's normalisation is arbitrary. I scaled so the 8.06–7.37 aromatic envelope = 7H; the absolute H count is unverified.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | note |
|---|---|---|---|---|---|
| 8.08 | 8.11–8.06 | d | 8.2 | 1.0 | |
| 7.80 | 7.87–7.72 | m (2 overlapping d) | — | 2.0 | |
| 7.47 | 7.57–7.37 | m | — | 4.0 | |
| 5.33 | 5.35–5.28 | s, very broad | — | (14) | **HDO / OD–H exchange peak, not compound** |
| 5.07 | 5.11–5.04 | s (br) | — | 2.1 | sits on the water foot; integral ±0.3 |
| 4.59 | 4.63–4.56 | s (br) | — | 1.3 | |
| 3.56 | 3.59–3.53 | q | 7.0 | (1.1) | **residual ethanol CH₂, solvent** |
| 1.11 | 1.14–1.08 | t | 7.0 | (1.3) | **residual ethanol CH₃, solvent** |
| 0.00 | — | s | — | — | TMS, reference |

Touch-ups I made to the automated table: Mnova labelled 1.11 a "pentet, J 1.8" and 3.56 a singlet — those are the ethanol triplet/quartet (J ≈ 7 Hz), mis-fitted because of their low intensity; and the 5.33 line is the exchangeable water/OH peak, which I removed from the compound list. The 7.80 and 7.47 envelopes are genuinely overlapped and stay as "m". The 5.07/4.59 singlets are broad and partly buried under the water signal, so their J (if any) is not resolvable and their integrals are the least reliable numbers here.

```json
{"peaks": [{"shift": 8.08, "range": [8.11, 8.06], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 7.80, "range": [7.87, 7.72], "mult": "m", "J": [], "integral": 2.0}, {"shift": 7.47, "range": [7.57, 7.37], "mult": "m", "J": [], "integral": 4.0}, {"shift": 5.07, "range": [5.11, 5.04], "mult": "br s", "J": [], "integral": 2.1}, {"shift": 4.59, "range": [4.63, 4.56], "mult": "br s", "J": [], "integral": 1.3}]}
```