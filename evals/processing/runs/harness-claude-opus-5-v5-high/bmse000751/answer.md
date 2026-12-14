## Processing

One pass in MestReNova was enough: Advised Processing (zero-fill/apodize → FT), automatic phase (ph0 −1.3, ph1 +0.9), full-auto Whittaker baseline, then referencing on the solvent.

- 500 MHz (SFO1 499.8423), `zg`, NS = 16, TD 19478, SW 12.99 ppm, acqus solvent `CDCl3`.
- Solvent check passed independently of the header: the 7.26 singlet carries its ¹³C satellites at ±104.5 Hz (¹J = 209 Hz), so it is genuine residual CHCl₃ and the axis is correct (7.285 → 7.260).
- There is a very strong sharp singlet at −0.019 ppm (S/N 6.2 × 10⁴). Read as TMS it would imply the axis is 0.019 ppm low; the satellite-confirmed CHCl₃ line says the axis is right. 0.019 ppm = 9 Hz is within normal TMS/CHCl₃ referencing disagreement, so I left the solvent reference in place and did **not** apply a second correction. Treat all shifts as ±0.02 ppm.

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184729/spectrum.png`
Processed document: `.../1H-mnova-184729/processed.mnova`

There is no title file in the dataset and the acqus carries no sample name (`EXP= PROTON-mmcd-clem`, owner `ravi`), so I have no structure to scale the integrals against. Integrals below are relative, normalised so that the three one-proton signals come out at 1H.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.63 | 7.66–7.60 | d | 2.3 | 1 |
| 7.01 | 7.05–6.99 | d | 2.3 | 1 |
| 6.15 | 6.19–6.11 | s | – | 1 |
| 4.19 | 4.23–4.16 | s | – | 3 |
| 4.05 | 4.09–4.03 | s | – | 3 |
| 2.40 | 2.44–2.37 | s | – | 3 |

Not compound peaks: 7.26 (residual CHCl₃), −0.02 (TMS/grease, intense).

What I verified vs. what I judged:

- The 2.3 Hz pair is reciprocal (7.63/7.01), so those two protons are coupled to each other and to nothing else resolvable — a meta-type relationship (four-bond, 2–3 Hz), not ortho.
- Mnova labelled 6.15 a singlet. Its linewidth leaves room for an unresolved coupling < 1 Hz; if the three downfield protons belong to one ring, expect a fine dd here. Worth a zoom/resolution-enhanced look before you write it up.
- Raw relative areas were 1.02 : 1.10 : 1.00 : 3.46 : 3.71 : 4.47. I rounded to 1:1:1:3:3:3. The 2.40 singlet is the one I distrust: it integrates ~25–30% high relative to the other two methyls over an equally narrow window, which usually means an impurity or a baseline roll under it. If the molecule is supposed to have three CH₃ groups, re-integrate that region over a wider range by hand.
- Nothing was detected between 0.1 and 2.3 ppm, including the usual H₂O-in-CDCl₃ line at 1.56.

```json
{"peaks": [{"shift": 7.63, "range": [7.66, 7.60], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.01, "range": [7.05, 6.99], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.15, "range": [6.19, 6.11], "mult": "s", "J": [], "integral": 1.0}, {"shift": 4.19, "range": [4.23, 4.16], "mult": "s", "J": [], "integral": 3.0}, {"shift": 4.05, "range": [4.09, 4.03], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.40, "range": [2.44, 2.37], "mult": "s", "J": [], "integral": 3.0}]}
```