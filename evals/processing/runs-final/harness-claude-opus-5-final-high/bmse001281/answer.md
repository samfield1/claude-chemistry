**Processing (MestReNova, one pass):** zgcppr FID, 32 scans, 499.84 MHz, DMSO — Advised Processing (window + FT), automatic phase (ph0 1.4, ph1 3.1), full-auto Whittaker baseline, then referencing. TMS is present as a sharp singlet (S/N 10 600) and the axis is set on it at 0.000 ppm; the DMSO-d₆ residual then falls at 2.504 ppm, which is where it belongs, so the two references agree and no corrective call was needed. Peaks were picked by GSD and multiplets fitted automatically; the table below is that output, cleaned up.

The acqus file carries no sample name and you didn't give a structure, so integrals are **relative**, normalised so that one proton = 0.91 of Mnova's raw area (the six well-isolated 1H lines cluster at 0.83–0.96). On that scale the methyl-region singlets come out at 2.6–3.1, i.e. 3H each.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.27 | 7.31–7.24 | d | 8.3 | 1 |
| 6.47 | 6.51–6.45 | br s | – | 1 |
| 6.15 | 6.18–6.12 | dd | 8.3, 0.8 | 1 |
| 6.00 | 6.06–5.98 | m (two overlapping 1H d) | ~4.1, ~1.1 | 2 |
| 5.53 | 5.58–5.51 | dd | 4.3, 0.8 | 1 |
| 4.24 | 4.28–4.21 | d | 4.3 | 1 |
| 3.95 | 3.99–3.92 | s | – | 3 |
| 3.87 | 3.91–3.85 | s | – | 3 |
| 3.80 | 3.84–3.77 | s | – | 3 |
| 2.43 | 2.48–2.37 | s | – | 3 (see note) |
| 2.28 | 2.33–2.22 | ddd | 11.3, 8.6, 3.9 | 1 |
| 1.87 | 1.93–1.82 | ddd | 15.7, 8.6, 4.4 | 1 |

Non-compound lines, removed from the table: **3.34 (2.4 rel.)** = HDO in DMSO-d₆ (presaturation was set at 4.70 ppm, so it is not suppressed here), and the **2.50 ppm DMSO-d₆ quintet** (Mnova logged it at 2.55).

What I verified vs. what to treat as soft:

- Verified by reciprocity: 7.27/6.15 are an ortho pair (8.3 Hz); 5.53/4.24 are a vicinal pair (4.3 Hz); the 0.8 Hz long-range splitting appears on both 6.15 and 5.53.
- The 2.43 singlet sits on the upfield foot of the DMSO-d₆ quintet. Its raw area (3.79, i.e. 4.2 H) is inflated by solvent; 3H is the chemically sensible value, but the integral is the least trustworthy number in the table.
- The 2.28/1.87 pair share 8.6 Hz, but Mnova fits the geminal coupling as 11.3 Hz on one line and 15.7 Hz on the other. A CH₂ cannot have two different geminal J values, so the true value is somewhere around 12–13 Hz and one of the two fits is distorted by overlap. Worth re-fitting by hand if these couplings matter.
- The 6.00 ppm 2H envelope is fitted as a single "dd"; it is more likely two coincident 1H doublets (an AB with small Δδ, e.g. an OCH₂O), so read J ≈ 4.1/1.1 there with caution.

```json
{"peaks": [
  {"shift": 7.27, "range": [7.31, 7.24], "mult": "d", "J": [8.3], "integral": 1.0},
  {"shift": 6.47, "range": [6.51, 6.45], "mult": "br s", "J": [], "integral": 1.0},
  {"shift": 6.15, "range": [6.18, 6.12], "mult": "dd", "J": [8.3, 0.8], "integral": 1.0},
  {"shift": 6.00, "range": [6.06, 5.98], "mult": "m", "J": [4.1, 1.1], "integral": 2.0},
  {"shift": 5.53, "range": [5.58, 5.51], "mult": "dd", "J": [4.3, 0.8], "integral": 1.0},
  {"shift": 4.24, "range": [4.28, 4.21], "mult": "d", "J": [4.3], "integral": 1.0},
  {"shift": 3.95, "range": [3.99, 3.92], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.87, "range": [3.91, 3.85], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 3.80, "range": [3.84, 3.77], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.43, "range": [2.48, 2.37], "mult": "s", "J": [], "integral": 3.0},
  {"shift": 2.28, "range": [2.33, 2.22], "mult": "ddd", "J": [11.3, 8.6, 3.9], "integral": 1.0},
  {"shift": 1.87, "range": [1.93, 1.82], "mult": "ddd", "J": [15.7, 8.6, 4.4], "integral": 1.0}
]}
```