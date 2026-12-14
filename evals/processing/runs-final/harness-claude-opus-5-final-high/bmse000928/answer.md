## Processing

One pass through MestReNova on `./bmse000928/1H` (Bruker, `zgcppr`, 16k complex points, SW 8012.8 Hz, SFO1 499.842 MHz): Advised Processing (apodisation + zero-fill + FT), automatic phase (ph0 2.2, ph1 0.0 — the FID was essentially in phase), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis.

**Referencing** — one correction applied. Mnova first put the reference on the residual CHCl₃ (satellite-confirmed, ¹J_CH = 209 Hz) at 7.26; that left the sharp, intense TMS line at −0.016 ppm. TMS is present at S/N ≈ 1.2 × 10⁴ and is the primary standard, so I re-referenced onto TMS = 0.000 (+0.016 ppm to the axis). Residual CHCl₃ then sits at 7.276, which is within the normal range for CHCl₃ in CDCl₃. The whole shift scale below therefore carries a ±0.016 ppm referencing ambiguity (on the CHCl₃ = 7.26 convention the compound doublet reads 3.610 instead of 3.626).

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-210513/spectrum.png`
Processed document: `…/1H-mnova-210513/processed.mnova`

## Peak table

This sample gives **one** compound resonance. I checked the full width of the spectrum (−1 to 12 ppm) at 0.1 % of the main peak height: nothing else above noise except solvent, water, TMS and a trace of grease/aliphatic.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 3.63 | 3.56–3.70 | d | 17.8 | 1.00 |

Non-compound lines, excluded from the table above (areas on the same scale): CHCl₃ 7.276 (s, 0.010); H₂O 1.61 (br s, 0.029); silicone grease/aliphatic 1.26 and 0.85 (traces, <0.004); TMS 0.000 (s, 0.016). Mnova's automatic analysis also listed a "multiplet" at 3.54 (0.09) — that is the low-frequency ¹³C satellite pair, not a compound signal, so I folded it out.

## Two things worth knowing about that doublet

- **J measured from the line positions** (65k zero-fill, 0.12 Hz/point): lines at 1826.91 and 1809.06 Hz → J = 17.8 Hz. Mnova printed 17.6 Hz from its lower-resolution pick; use 17.8.
- **The pairs at 3.78/3.74 and 3.53/3.49 (0.6 % height each) are the ¹³C satellites**: ¹J_CH = 140.2 Hz, ¹³C isotope shift −1.1 Hz, and each satellite pair carries the same 17.8 Hz splitting.
- **There is no coupling partner for 17.8 Hz anywhere in the ¹H spectrum.** So either (i) it is a genuine doublet from coupling to a heteronucleus — 17.8 Hz is the classic ²J_PH of a P–CH₂ (or a ³J_HF), and δ 3.63 with ¹J_CH 140 fits a heteroatom-substituted CH₂ — or (ii) it is two coincidentally equal-intensity singlets 17.8 Hz apart. The satellite pattern fits both readings identically (both give the same six lines with ¹J ≈ 140 Hz), so the spectrum alone cannot decide. If you know the compound has P or F, read it as the doublet; if you expect two inequivalent singlets (e.g. two OCH₃/CH₂ of equal count), report 3.65 and 3.61 as two singlets. A ³¹P or ¹⁹F spectrum, or a ¹H decoupling experiment, settles it in minutes.
- Absolute proton count cannot be set from this spectrum (single resonance, no internal reference of known stoichiometry). If it is a CH₂, the entry is 2H.

```json
{"peaks": [{"shift": 3.63, "range": [3.56, 3.70], "mult": "d", "J": [17.8], "integral": 1.0}]}
```