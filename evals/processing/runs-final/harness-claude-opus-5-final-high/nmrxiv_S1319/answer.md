Processed: FT + Advised Processing, autophase (ph0 2.0, ph1 0.2), auto Whittaker baseline, referenced on the CDCl3 singlet at 7.26 ppm (confirmed by its 13C satellites, ±104.5 Hz). The sharp singlet at 0.013 ppm is TMS/grease and the solvent reference already agrees to <0.02 ppm, so I left the referencing alone.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212938/spectrum.png`
Mnova document (for hand touch-up): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212938/processed.mnova`

The pattern is eugenol (4-allyl-2-methoxyphenol): 1,2,4-trisubstituted ring (d 8.5 Hz + 2H overlapped), ArOMe singlet 3H, OH singlet, and a complete allyl set (ddt + 2H terminal vinyl + 2H benzylic d). Integrals below are scaled to 12 H on that assumption.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 6.86 | 6.91–6.81 | d | 8.5 | 1H | H-5 (ArH) |
| 6.70 | 6.73–6.66 | m | — | 2H | H-3, H-6 (ArH, overlapped d + dd) |
| 5.96 | 6.03–5.89 | ddt | 16.8, 10.1, 6.7 | 1H | CH=CH₂ |
| 5.53 | 5.55–5.51 | s (br) | — | 1H | ArOH |
| 5.07 | 5.13–5.02 | m | — | 2H | =CH₂ (both cis/trans ends) |
| 3.88 | 3.90–3.86 | s | — | 3H | OCH₃ |
| 3.33 | 3.37–3.29 | d | 6.7 | 2H | ArCH₂ |

Notes on my edits to the automated table: Mnova called the benzylic CH₂ a "dddd" (6.7, 2.1, 1.4, 0.6) — the small terms are unresolved allylic/homoallylic couplings, so a chemist writes it as d (6.7). The 0.013 ppm singlet is excluded as TMS/grease, not compound. The 6.70 multiplet is a genuine overlap of the H-3 d (~1.9 Hz) and H-6 dd (8.0, 1.9 Hz) and should stay a single 2H region at 400 MHz.

```json
{"peaks": [{"shift": 6.86, "range": [6.81, 6.91], "mult": "d", "J": [8.5], "integral": 1.0}, {"shift": 6.70, "range": [6.66, 6.73], "mult": "m", "J": [], "integral": 2.0}, {"shift": 5.96, "range": [5.89, 6.03], "mult": "ddt", "J": [16.8, 10.1, 6.7], "integral": 1.0}, {"shift": 5.53, "range": [5.51, 5.55], "mult": "s", "J": [], "integral": 1.0}, {"shift": 5.07, "range": [5.02, 5.13], "mult": "m", "J": [], "integral": 2.0}, {"shift": 3.88, "range": [3.86, 3.90], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.33, "range": [3.29, 3.37], "mult": "d", "J": [6.7], "integral": 2.0}]}
```