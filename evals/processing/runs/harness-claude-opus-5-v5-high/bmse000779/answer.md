## Processing

One pass in MestReNova on `./bmse000779/1H` (Bruker, 500 MHz, `zgcppr` = composite‑pulse presaturation, NS = 16, TE = 298 K, header solvent `MeOD`):

- Advised Processing (exponential apodisation, FT, DC/digital‑filter correction)
- automatic phase: ph0 −5.1, ph1 +2.3
- full‑auto Whittaker baseline
- referenced on the CD₃OD residual line, 3.296 → 3.310 ppm
- GSD peak picking → automatic multiplet analysis

Spectrum (plot): `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185042/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185042/processed.mnova`

Checks I made myself, independent of Mnova: `acqus` confirms `SOLVENT = <MeOD>`, so the 3.31 multiplet is the CHD₂OD residual quintet (J ≈ 1.7 Hz) and the referencing is sound. I re‑FT'd the FID separately and recovered all six multiplet positions at the same shifts (within 0.01 ppm after aligning), and confirmed the 7.3 Hz triplet spacing at 1.33 and the 6.0 Hz splitting at 3.74. My hand baseline was worse than Mnova's, so **the integrals below are Mnova's, not mine.**

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 7.83 | 7.87–7.80 | m (Mnova: q, 1.9) | ~1.9 | 0.58 |
| 6.53 | 6.55–6.51 | s | – | 0.85 |
| 3.94 | 3.98–3.91 | s | – | 2.80 |
| 3.74 | 3.78–3.68 | t | 6.1 | 1.90 |
| 3.27 | 3.37–3.19 | m | – | 6.38 |
| 1.33 | 1.37–1.28 | t | 7.3 | 5.42 |

Touch‑ups and caveats, separated from what the software printed:

- **3.27 is not a single species.** The CD₃OD residual quintet (3.31) sits inside this window, so the 6.38 is solvent + compound. Do not use it quantitatively.
- **1.33 (t, 7.3) + part of 3.27** is the classic ethyl pattern of a triethylammonium salt (δ 1.32/3.17 in CD₃OD). That is an inference from shift and J, not something I verified against a reference spectrum — but it is the most likely origin of the excess intensity at 3.19–3.37.
- **3.94**: Mnova's "d, J = 1.7" is spurious — in my independent reprocessing this region is a single line, and 1.7 Hz is exactly the methanol quintet spacing (GSD leakage). Reported as a singlet.
- **3.74**: Mnova wrote "td, 6.1, 1.6". Only two lines, 6.0 Hz apart, are clearly above noise in my check, so d vs t cannot be settled at this S/N; the 6.1 Hz coupling is real, the 1.6 Hz is not trustworthy.
- **7.83 and 6.53** are weak (peak heights ~0.8 % of the 1.33 line). The "q, 1.9" label at 7.83 is at the noise level — I would call it a multiplet and re‑acquire with more scans before quoting a J.
- **Presaturation was on at 4.70 ppm**, so the 4.5–5.2 region (HDO, exchangeable OH/NH) is suppressed and carries no quantitative information. There are no other peaks between 4.0 and 6.5 ppm.
- Integrals are relative (Mnova normalisation); with no structure supplied they cannot be scaled to an H count. If you set 7.83 = 1 H, the set reads 1.0 : 1.5 : 4.8 : 3.3 : 11.0 : 9.3.

```json
{"peaks": [{"shift": 7.83, "range": [7.80, 7.87], "mult": "m", "J": [], "integral": 0.58}, {"shift": 6.53, "range": [6.51, 6.55], "mult": "s", "J": [], "integral": 0.85}, {"shift": 3.94, "range": [3.91, 3.98], "mult": "s", "J": [], "integral": 2.80}, {"shift": 3.74, "range": [3.68, 3.78], "mult": "t", "J": [6.1], "integral": 1.90}, {"shift": 3.27, "range": [3.19, 3.37], "mult": "m", "J": [], "integral": 6.38}, {"shift": 1.33, "range": [1.28, 1.37], "mult": "t", "J": [7.3], "integral": 5.42}]}
```