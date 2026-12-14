## What I did

Processed the FID myself (not TopSpin's `1r`):

- Bruker `fid`, 16384 complex points, SW 4807.7 Hz, SFO1 400.1319 MHz, D2O, NS 1 (`acqus` path says `nmr/nicotine/1`).
- Removed the DSP digital filter (DECIM 32, DSPFVS 12), exponential apodization LB = 0.3 Hz, zero-filled to 64k, first point halved, FT.
- Phase: ACME autophase gave a visible dispersive tail on the pyridine lines (negative lobe at 8.53–8.58, positive tail to 8.69). I re-optimized p0/p1 on a minimum-negative-area criterion with the HDO region masked → **p0 = −40.0°, p1 = −22.7°**. The "extra multiplet" at 8.65–8.68 that survives a careless phasing is a phase artifact, not an impurity.
- Baseline: polynomial/`baseline_corrector` (wd 20).
- Referenced residual HDO to 4.79 ppm (+0.090 ppm shift of the axis).
- Linewidths after processing: 1.3–2.2 Hz; digital resolution 0.07 Hz/pt after zero-fill.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/bmse000105_1H_reprocessed.png` (full trace plus expansions of each multiplet; HDO truncated). An auto-generated version from the pipeline's own FT is at `/home/smansfield/.local/share/claude-chemistry/spectra/1H-1H-134353.png`.

## Peaks

Integrals normalized so that the 2.71 singlet = 3.00 H; the ten compound regions then sum to 14.0 H, which is the full H count of nicotine (C₁₀H₁₄N₂, all H on carbon — any N–H would be exchanged in D₂O). J values from Lorentzian multiplet fits (rms residual 3–5 % of peak height) except where noted.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 8.63 | 8.645–8.616 | d | 2.3 | 0.98 | py H2 (J₂,₆ ≈ 0.6 unresolved, line 2.1 Hz wide) |
| 8.60 | 8.616–8.575 | dd | 5.0, 1.4 | 1.07 | py H6 |
| 8.01 | 8.045–7.983 | ddd | 8.1, 2.3, 1.4 | 1.02 | py H4 |
| 7.56 | 7.600–7.535 | dd | 8.1, 5.0 | 1.01 | py H5 |
| 4.38 | 4.420–4.345 | dd | 10.1, 7.7 | 0.99 | H2′ (pyrrolidine CH) |
| 3.77 | 3.815–3.722 | ddd | 11.7, 7.3, 5.5 | 0.99 | H5′a (N–CH₂) |
| 3.28 | 3.325–3.228 | ddd | 11.6, 8.8, 8.2 | 1.01 | H5′b (N–CH₂, reads as td, J ≈ 8.6, 11.6) |
| 2.71 | 2.730–2.655 | s | – | 3.00 | N–CH₃ |
| 2.55 | 2.605–2.500 | m | ~13, 7, 6 (not first order) | 1.03 | H3′a |
| 2.28 | 2.370–2.190 | m | – | 2.89 | H3′b + H4′a,b |
| 4.79 | 4.834–4.753 | s | – | (≈39 H) | residual HDO — excluded |

Notes on the two soft calls:
- **2.55** does not fit a clean dddd (best 4-J fit leaves 10 % rms and cannot reproduce the outer lines at 1041.4 and 1007.8 Hz; the full width is 33.5 Hz). It is either second-order or overlapped at the edges, so I report it as m. The geminal coupling of ~13 Hz is the only J I would quote.
- **2.19–2.37** is three overlapping protons. Splitting it at 2.295 gives 0.96 H (2.370–2.295) and 1.93 H (2.295–2.190), consistent with one H3′ and the two H4′, but the boundary is arbitrary so I kept it as one 3 H multiplet.

Chemistry read, inferred not measured: δ(NCH₃) 2.71 and δ(H2′) 4.38 are ~0.5 and ~1.1 ppm downfield of free-base nicotine, so this sample is the pyrrolidine-N-protonated (monocation) form in acidic D₂O; the pyridine ring is not protonated (H5 at 7.56, not >8).

```json
{"peaks": [{"shift": 8.63, "range": [8.645, 8.616], "mult": "d", "J": [2.3], "integral": 0.98}, {"shift": 8.60, "range": [8.616, 8.575], "mult": "dd", "J": [5.0, 1.4], "integral": 1.07}, {"shift": 8.01, "range": [8.045, 7.983], "mult": "ddd", "J": [8.1, 2.3, 1.4], "integral": 1.02}, {"shift": 7.56, "range": [7.600, 7.535], "mult": "dd", "J": [8.1, 5.0], "integral": 1.01}, {"shift": 4.79, "range": [4.834, 4.753], "mult": "s", "J": [], "integral": 39.0, "note": "residual HDO, excluded from the 14 H normalisation"}, {"shift": 4.38, "range": [4.420, 4.345], "mult": "dd", "J": [10.1, 7.7], "integral": 0.99}, {"shift": 3.77, "range": [3.815, 3.722], "mult": "ddd", "J": [11.7, 7.3, 5.5], "integral": 0.99}, {"shift": 3.28, "range": [3.325, 3.228], "mult": "ddd", "J": [11.6, 8.8, 8.2], "integral": 1.01}, {"shift": 2.71, "range": [2.730, 2.655], "mult": "s", "J": [], "integral": 3.00}, {"shift": 2.55, "range": [2.605, 2.500], "mult": "m", "J": [], "integral": 1.03}, {"shift": 2.28, "range": [2.370, 2.190], "mult": "m", "J": [], "integral": 2.89}]}
```