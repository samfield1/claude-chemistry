## Processing

Done in MestReNova (Advised Processing → auto phase → full‑auto Whittaker baseline → solvent reference), then I re‑derived the phase/line positions myself because Mnova's automatic multiplet analysis bailed out on every signal (no *J* values, and its integration windows were clipped — the two =CH₂ protons came out 0.57 and 0.35 H).

- Solvent **CDCl₃**, confirmed by the ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) on the 7.26 line, not just the header.
- Reference: CHCl₃ 7.304 → 7.260 ppm. The sharp singlet then falls at **−0.014 ppm** (TMS), which is an independent check 7.3 ppm away from the anchor.
- Final lineshape: CHCl₃ FWHM 1.2 Hz, no negative lobes; 0.3 Hz exponential, 256 k zero‑fill.
- Spectrum plot: `.../1H-mnova-174813/spectrum.png` (processed document saved alongside).

**The sample is carvone** (2‑methyl‑5‑(prop‑1‑en‑2‑yl)cyclohex‑2‑en‑1‑one, 14 H) — inferred from the data, not from the file name: enone β‑H at 6.74, two 1 H isopropenyl =CH₂ lines, two 3 H methyl singlets, 5 H ring envelope. NMR cannot tell you which enantiomer.

**Caveat on the integrals, from the acquisition parameters:** `zgpr`, D1 = 1.0 s, NS = 4. With a 1 s recovery the long‑T₁ olefinic protons are partly saturated — raw areas (methyls = 6 H) are H‑3 0.84 and =CH₂ 0.56 + 0.40 instead of 1 + 1 + 1. The ring envelope normalises cleanly to 1:1:1:2, and the valleys at 2.63, 2.50 and 2.38 ppm drop to 1–3 % of the local maximum, so those four windows are real divisions. I report integrals rounded to the structure and give the raw numbers.

## Peak table

1H NMR (500 MHz, CDCl₃)

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | raw area | assignment |
|---|---|---|---|---|---|---|
| 6.74 | 6.79–6.70 | m (br; 6 lines, ~2.0 Hz comb, total width 10 Hz) | ~2 (unresolved ³J + allylic) | 1 | 0.84 | H‑3 |
| 4.79 | 4.82–4.77 | br s (FWHM 3.6 Hz) | – | 1 | 0.56 | =CH₂ |
| 4.74 | 4.77–4.72 | br s (FWHM 3.0 Hz) | – | 1 | 0.40 | =CH₂ |
| 2.70 | 2.74–2.63 | app dd | 4.0; partner splitting ~14 (±2, line obscured by overlap) | 1 | 0.83 | H‑6 (eq) |
| 2.57 | 2.63–2.50 | m | 10.7, plus fine 1.5–2.2 | 1 | 1.07 | H‑5 |
| 2.43 | 2.50–2.38 | m | 18.3 | 1 | 1.11 | H‑6 (ax) / H‑4 |
| 2.32 | 2.38–2.19 | m | 13.4, 2.5 | 2 | 2.16 | H‑4a/H‑4b |
| 1.78 | 1.805–1.757 | s (br, FWHM 3.1 Hz) | – | 3 | 2.90 | 2‑CH₃ |
| 1.74 | 1.757–1.685 | s | – | 3 | 3.10 | =C(CH₃) |

Not compound peaks: 7.26 (CHCl₃), −0.01 (TMS).

What I verified vs. inferred: shifts, integrals, line positions and the splittings quoted above are measured from this FID. The 2.2–2.75 region is a 5‑proton overlapped (partly second‑order) envelope — the splittings listed there are *apparent* spacings between resolved lines, and I would not publish them as first‑order J's without a COSY/decoupling or an iterative spin simulation. The two methyl singlets are 1.78/1.74; if you need them assigned to ring vs. isopropenyl, an HMBC settles it.

```json
{"peaks": [{"shift": 6.74, "range": [6.70, 6.79], "mult": "m", "J": [], "integral": 1.0}, {"shift": 4.79, "range": [4.77, 4.82], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 4.74, "range": [4.72, 4.77], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 2.70, "range": [2.63, 2.74], "mult": "dd", "J": [14.0, 4.0], "integral": 1.0}, {"shift": 2.57, "range": [2.50, 2.63], "mult": "m", "J": [10.7], "integral": 1.0}, {"shift": 2.43, "range": [2.38, 2.50], "mult": "m", "J": [18.3], "integral": 1.0}, {"shift": 2.32, "range": [2.19, 2.38], "mult": "m", "J": [13.4], "integral": 2.0}, {"shift": 1.78, "range": [1.757, 1.805], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.74, "range": [1.685, 1.757], "mult": "s", "J": [], "integral": 3.0}]}
```