## Processing

One pass in MestReNova on `./bmse000754/1H` (Bruker, 500 MHz, CDCl₃, NS 16, D1 2 s, AQ 1.5 s):

- Advised Processing (window + FT + zero-fill), automatic phase (ph0 −1.4, ph1 +0.9), full-auto Whittaker baseline, then solvent referencing.
- Reference checks both agree: residual CHCl₃ at 7.260 ppm confirmed by its ¹³C satellites (±104.5 Hz, J = 209 Hz), and TMS lands at 0.001 ppm (S/N 5.8 × 10⁴). No manual re-referencing needed.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-202306/spectrum.png`; processed document (open to touch up by hand): `.../1H-mnova-202306/processed.mnova`

I also tried an independent nmrglue FT/autophase as a cross-check on the integrals; its ACME phasing failed (negative peak areas), so the numbers below are the MestReNova ones. That attempt is reported, not used.

## Peak table

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral (H) |
|---|---|---|---|---|
| 6.88 | 6.93–6.84 | d | 8.2 | 1 |
| 6.39 | 6.44–6.32 | m (two overlapped: ~dd 8.2, 2.5 + d 2.5) | — | 2 |
| 6.27 | 6.32–6.22 | d | 9.8 | 1 |
| 5.47 | 5.53–5.43 | d | 9.8 | 1 |
| 3.77 | 3.79–3.70 | s | — | 3 |
| 1.42 | 1.48–1.33 | s | — | 6 |
| 0.00 | 0.01–−0.01 | s | — | (TMS, internal standard) |

Integrals: raw automated areas, normalized so the 1.42 singlet = 6 H, give 0.61 / 1.24 / 0.63 / 0.60 / 2.65 H for the five downfield signals. The CH signals read systematically ~35% low against the methyls, which is a relaxation artifact, not a composition issue: recycle time is only D1 + AQ ≈ 3.5 s, so the olefinic/aromatic CH protons (T₁ of several seconds) are partially saturated while the methyls (T₁ ≈ 1 s) are fully recovered. The four CH signals are internally consistent at 1 : 2 : 1 : 1, so I rounded to whole H. Don't use this dataset for quantitation without a longer D1.

## What the pattern says (inferred, not verified against a reference spectrum)

The 1:2:1 aromatic set (d 8.2 Hz + overlapped dd/d with 2.5 Hz meta coupling) is a 1,2,4-trisubstituted ring; the mutually coupled pair at 6.27/5.47 with J = 9.8 Hz is a cis-disubstituted ring alkene; 3.77 s (3H) is an ArOCH₃ and 1.42 s (6H) a gem-dimethyl on oxygen. That is 14 H total and fits 7-methoxy-2,2-dimethyl-2H-chromene (precocene I), with H-5 at 6.88, H-6/H-8 at ~6.39, H-4 6.27, H-3 5.47. Treat the identification as consistent-with, not proven, from ¹H alone.

```json
{"peaks": [{"shift": 6.88, "range": [6.84, 6.93], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.39, "range": [6.32, 6.44], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.27, "range": [6.22, 6.32], "mult": "d", "J": [9.8], "integral": 1.0}, {"shift": 5.47, "range": [5.43, 5.53], "mult": "d", "J": [9.8], "integral": 1.0}, {"shift": 3.77, "range": [3.70, 3.79], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.42, "range": [1.33, 1.48], "mult": "s", "J": [], "integral": 6.0}]}
```