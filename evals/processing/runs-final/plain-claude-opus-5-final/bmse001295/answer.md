## Processing

| step | what I did |
|---|---|
| read | `nmrglue.bruker.read` — TD 32768 (16384 complex), SW 8012.8 Hz (16.03 ppm), SFO1 499.8423 MHz, BF1 499.84, O1 2349.25 Hz, NS 8, DMSO‑d₆, `zgcppr` |
| digital filter | removed the DSP group delay (GRPDLY = 67.984) by an **exact fractional time shift** in the frequency domain (better than integer truncation — leaves no residual linear phase) |
| apodisation | exponential, LB = 0.5 Hz (lines are 1.7–2.4 Hz wide, so this barely broadens them) |
| zero‑fill / FT | 16384 → 65536 complex points (0.122 Hz/pt), complex FT |
| phase | automatic (entropy + negative‑area penalty, grid + Nelder–Mead): **PH0 = −96.8°, PH1 = −179.9°**. Check: no peak has a negative lobe deeper than −0.05 % of the tallest peak |
| baseline | asymmetric‑least‑squares (airPLS‑type, λ = 1e8, p = 5e‑4) on a 16× decimated trace, interpolated back. Residual baseline noise in the 4–6 ppm blank = 0.006 % of the max peak |
| referencing | residual DMSO‑d₅ quintet centre set to **2.500 ppm** (SR = −0.0086 ppm) |

**Spectrum: `spectrum.png`** — full 13 → −0.6 ppm trace with the integrated regions shaded and labelled, plus zoomed insets of the four multiplets (6.99 d, 6.65 d, 2.69 t, 2.45 t).

## Peak table

Integrals normalised to the 6.99 ppm aromatic doublet = 2.00 H.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 12.079 | 11.60–12.50 | br s (FWHM ≈ 17 Hz) | – | 0.72 | COOH |
| 9.166 | 8.85–9.50 | br s (FWHM ≈ 13 Hz) | – | 0.81 | Ar‑OH |
| 6.996 | 6.90–7.10 | d | 8.4 | 2.00 | ArH (2H, AA′ of AA′BB′) |
| 6.651 | 6.57–6.73 | d | 8.4 | 1.94 | ArH (2H, BB′) |
| 3.372 | 3.22–3.52 | br s | – | 1.09 | H₂O (solvent) |
| 2.691 | 2.61–2.77 | t | 7.6 | 2.23 | Ar‑CH₂ |
| 2.500 | 2.485–2.525 | quint | 1.75 | 0.33* | DMSO‑d₅ (solvent) |
| 2.446 | 2.37–2.485 | t | 7.7 | 2.16 | CH₂‑COOH |

\* only the three central quintet lines are integrated — the outer ones sit under the 2.45 triplet, so this value is not quantitative.

**Notes**

- Pattern = para‑disubstituted phenol (AA′BB′, J = 8.4 Hz) + two mutually coupled CH₂ triplets (J = 7.6 Hz) + COOH at 12.08 + ArOH at 9.17 → **3‑(4‑hydroxyphenyl)propanoic acid** (10 H total).
- The 6.65 "doublet" shows weak extra lines (6.665/6.656/6.646/6.637) — second‑order AA′BB′ satellites, not an extra coupling.
- Everything else above noise is accounted for: ±65 Hz pairs around the CH₂ peaks (¹J_CH ≈ 130 Hz) and ±80 Hz pairs around the aromatics (¹J_CH ≈ 161 Hz) are ¹³C satellites (~0.5 % each) and were kept **out** of the integration windows. No impurity > 0.5 %.
- CH₂ integrals run ~10 % high vs. the aromatics — expected with D1 = 2 s (partial saturation of the longer‑T₁ aromatic CH). COOH/OH are low (0.7–0.8 H) because of exchange broadening; they're real 1H each.

```json
{"peaks": [{"shift": 12.079, "range": [11.60, 12.50], "mult": "br s", "J": [], "integral": 0.72}, {"shift": 9.166, "range": [8.85, 9.50], "mult": "br s", "J": [], "integral": 0.81}, {"shift": 6.996, "range": [6.90, 7.10], "mult": "d", "J": [8.4], "integral": 2.00}, {"shift": 6.651, "range": [6.57, 6.73], "mult": "d", "J": [8.4], "integral": 1.94}, {"shift": 3.372, "range": [3.22, 3.52], "mult": "br s", "J": [], "integral": 1.09}, {"shift": 2.691, "range": [2.61, 2.77], "mult": "t", "J": [7.6], "integral": 2.23}, {"shift": 2.500, "range": [2.485, 2.525], "mult": "quint", "J": [1.75], "integral": 0.33}, {"shift": 2.446, "range": [2.37, 2.485], "mult": "t", "J": [7.7], "integral": 2.16}]}
```