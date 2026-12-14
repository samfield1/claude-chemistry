## Processing

One pass in MestReNova on `./bmse000762/1H` (Bruker, 499.84 MHz, D2O, `zgcppr` — presaturation on the HDO line, NS = 16):

- Advised Processing (apodization, zero-fill, FT), automatic phase (ph0 1.0, ph1 2.4), full-auto Whittaker baseline.
- Referencing: Mnova first put HDO at 4.79, but the spectrum contains a sharp, intense singlet (S/N 1865) with partner CH₂ multiplets at 2.91 / 1.75 / 0.63 — that is **DSS**, the MMCD/BMRB internal standard. Since HDO drifts with temperature, the axis was re-referenced to the DSS singlet at 0.000 ppm (+0.148 ppm applied). This is the referencing the BMRB entry uses.
- Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-184930/spectrum.png`; processed document: `.../processed.mnova`.

Non-compound signals, excluded from the table: DSS at 0.00 (9H), 0.63, 1.75, 2.91; residual HDO at ~4.79 (presaturated, distorted).

## Peak table

No structure was supplied and the dataset carries no title/SMILES, so integrals are **relative**, normalized to the 7.77 dd = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) | nominal H |
|---|---|---|---|---|---|
| 7.77 | 7.80–7.74 | dd | 8.5, 2.7 | 1.00 | 1 |
| 7.70 | 7.73–7.64 | m | – | 1.92 | 2 |
| 7.39 | 7.42–7.35 | dd | 8.3, 2.0 | 0.82 | 1 |
| 3.67 | 3.69–3.62 | s | – | 11.06 | ~9–11 |
| 3.15 | 3.17–3.08 | m (unresolved) | – | 3.08 | 3 |
| 3.01 | 3.06–2.94 | m (unresolved) | – | 3.12 | 3 |

Touch-ups and caveats on Mnova's automatic output:

- The aromatic pattern integrates 1 : 2 : 1 with two outer dd's — consistent with a four-spin ring (ortho-disubstituted benzene or a 2,3-type naphthalene edge), the two inner protons overlapped at 7.70. The small couplings extracted by GSD (2.7, 2.0 Hz) are at the upper end of a meta/para coupling and are the least reliable numbers in the table; treat them as ~1–3 Hz.
- Mnova labels 3.15 and 3.01 as singlets, but they are 0.09 and 0.12 ppm wide (45–60 Hz at 500 MHz). That is far too broad for a methyl singlet, so I have relabelled them "m (unresolved)" — most likely a CH₂CH₂ (AA'BB') or a diastereotopic/exchange-broadened pair rather than two N-CH₃ groups. A resolution-enhanced reprocess (Gaussian or a longer acquisition) would settle it.
- The 3.67 singlet is the only genuinely sharp aliphatic line; at ~3.6× one of the 3.0–3.15 envelopes it would be 9H if those are 3H each (e.g. an aryl-N(CH₃)₃⁺ type methyl set). Integral precision here is ±10–15 % because of the baseline under the suppressed water and the GSD normalization, so don't read the H count off it alone.
- I verified the processing and the referencing; I did **not** identify the compound — nothing in the acqus file names it, and I won't guess a structure from the pattern.

```json
{"peaks": [{"shift": 7.77, "range": [7.74, 7.80], "mult": "dd", "J": [8.5, 2.7], "integral": 1.0}, {"shift": 7.7, "range": [7.64, 7.73], "mult": "m", "J": [], "integral": 1.92}, {"shift": 7.39, "range": [7.35, 7.42], "mult": "dd", "J": [8.3, 2.0], "integral": 0.82}, {"shift": 3.67, "range": [3.62, 3.69], "mult": "s", "J": [], "integral": 11.06}, {"shift": 3.15, "range": [3.08, 3.17], "mult": "m", "J": [], "integral": 3.08}, {"shift": 3.01, "range": [2.94, 3.06], "mult": "m", "J": [], "integral": 3.12}]}
```