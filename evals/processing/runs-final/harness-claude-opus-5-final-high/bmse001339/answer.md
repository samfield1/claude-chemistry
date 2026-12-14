## Processing

One pass in MestReNova on `./bmse001339/1H`:

- Advised Processing (apodisation → zero-fill → FT) on the 32K FID, SW 8012.8 Hz, SFO1 499.842 MHz
- Automatic phase correction (ph0 1.4°, ph1 3.1°)
- Full-auto Whittaker baseline
- Referenced on the internal standard: a sharp singlet at −0.006 ppm, S/N 57, set to 0.000 (TMS). This agrees with the DMSO-d5 residual landing at 2.506 ppm, so the axis is consistent from both ends.
- GSD peak picking + Mnova automatic multiplet analysis, then hand-corrected labels below

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212546/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-212546/processed.mnova`

Two things from the acquisition parameters that matter for reading the spectrum:

- `PULPROG = zgcppr` — presaturation, with the transmitter at O1 = 2349.2 Hz = **4.70 ppm**. Any resonance within roughly ±0.1 ppm of 4.70 is bleached. Water in DMSO sits at 3.33, so the presat did *not* hit it (the 3.36 line is enormous, 16.4 relative units). Do not interpret the absence of signal near 4.7 ppm as absence of protons there.
- Solvent header `<DMSO>`, 298 K, NS 32 — consistent with the residual 2.50 quintet observed.

No structure was supplied, so integrals are relative. I have scaled them so the three sharp singlets at 3.86/3.82/3.76 read ~3H each; if the methyl assignment is wrong, every number scales together.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 12.36 | 12.43–12.29 | br s | – | 0.6 |
| 9.02 | 9.06–8.99 | d | 8.5 | 0.8 |
| 8.95 | 8.99–8.91 | s | – | 0.9 |
| 8.37 | 8.42–8.34 | d | 8.4 | 0.7 |
| 6.95 | 7.02–6.88 | m | – | 2.0 |
| 6.72 | 6.79–6.68 | m (app. q) | ~8.6 | 1.8 |
| 3.86 | 3.90–3.84 | s | – | 3.0 |
| 3.82 | 3.84–3.80 | s | – | 2.6 |
| 3.76 | 3.80–3.72 | s | – | 3.0 |
| 2.18 | 2.24–2.11 | s | – | 2.9 |

Not compound (excluded from the table and the JSON):

- 3.36 (very broad, 16.4 rel.) — HDO in DMSO-d6
- 2.506 (quintet) — DMSO-d5 residual
- 1.06 (0.1 rel.) — trace aliphatic impurity (ethanol CH3 or grease); too small to assign
- 0.00 — TMS

Corrections I made to Mnova's automatic output, so you know what was changed: it labelled 6.95 and 2.18 as singlets over 0.13–0.14 ppm windows, which is a region not a singlet — 6.95 is a multiplet (2H), and 2.18 is a singlet whose integration window was just drawn wide. The "q, 8.6" at 6.72 is not a true quartet; it is the inner, roofed half of an ortho-coupled pattern (J ≈ 8.6 Hz), reported as a multiplet. Mnova skipped multiplet analysis on 3.36, 2.51 and 1.06, correctly — those are solvent/water/impurity.

Interpretive note, offered as inference rather than fact: 12.36, 9.02, 8.95 and 8.37 all integrate low (0.6–0.9 against 3H methyls), which is the signature of exchangeable protons partially lost to the water. The 9.02 and 8.37 doublets with J ≈ 8.5 Hz look like amide NH coupled to an α-CH — and an α-CH would fall near 4.3–4.7 ppm, i.e. in or next to the presat hole. If you need those protons, re-run as a plain `zg30` without presaturation.

```json
{"peaks": [{"shift": 12.36, "range": [12.43, 12.29], "mult": "br s", "J": [], "integral": 0.6}, {"shift": 9.02, "range": [9.06, 8.99], "mult": "d", "J": [8.5], "integral": 0.8}, {"shift": 8.95, "range": [8.99, 8.91], "mult": "s", "J": [], "integral": 0.9}, {"shift": 8.37, "range": [8.42, 8.34], "mult": "d", "J": [8.4], "integral": 0.7}, {"shift": 6.95, "range": [7.02, 6.88], "mult": "m", "J": [], "integral": 2.0}, {"shift": 6.72, "range": [6.79, 6.68], "mult": "m", "J": [8.6], "integral": 1.8}, {"shift": 3.86, "range": [3.90, 3.84], "mult": "s", "J": [], "integral": 3.0}, {"shift": 3.82, "range": [3.84, 3.80], "mult": "s", "J": [], "integral": 2.6}, {"shift": 3.76, "range": [3.80, 3.72], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.18, "range": [2.24, 2.11], "mult": "s", "J": [], "integral": 2.9}]}
```