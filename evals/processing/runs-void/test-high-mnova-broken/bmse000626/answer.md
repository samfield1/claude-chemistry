## Processing

One pass in MestReNova: Advised Processing (zero-fill to 64k, apodization, FT), automatic phase (ph0 −1.5, ph1 0.2), full-auto Whittaker baseline, then peak picking/multiplet analysis. Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180050/spectrum.png` (processed document in the same folder).

**The acqus solvent field is wrong.** It says D2O, and the first pass flagged the missing 4.79 residual. The spectrum says DMSO-d6:

- residual peak at 2.507 is a multiplet with 1.7–1.9 Hz line spacing — the CHD2 quintet of DMSO-d5, not a singlet impurity;
- a sharp line at 0.007 ppm (TMS) puts the same axis within 0.007 ppm of DMSO = 2.50, so two independent references agree;
- a 1H at 10.63 that is coupled (2.1 Hz) to the 7.08 ppm line cannot exist in D2O.

I re-referenced on DMSO (2.507 → 2.500 ppm); everything below is on that axis. The pulse program is `zgpr` with presaturation at 4.70 ppm, which is why no water/HDO line appears — this was clearly a sequence set up for a D2O sample and used on a DMSO one.

## What the spectrum is

The data are self-consistent with **5-methoxytryptamine free base** (C11H14N2O, 14 H). This is inferred from the spectrum, not recalled: broad NH at 10.63 with J = 2.1 Hz to the 7.08 d (indole N-H/H-2), a 1,2,4-pattern (8.65 / 2.35 Hz) whose 8.65 Hz doublet sits at 7.22 rather than 7.4 (5-OMe, not 6-OMe), an OCH3 singlet whose ¹³C satellites give ¹J(CH) = 143 Hz, an A2B2 CH2CH2 with ¹J(CH) = 126 Hz, and a 44 Hz-wide 2H hump at 1.35 (free NH2). ¹³C satellites also account for the small lines at 7.39/7.37, 3.90/3.61, 2.94/2.67 and 2.59 — they are not impurities.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.63 | 10.72–10.55 | br s (fwhm 8 Hz) | – | 1.0 | N1-H |
| 7.22 | 7.26–7.17 | d | 8.6 | 0.9 (1) | H-7 |
| 7.08 | 7.11–7.05 | d | 2.1 | 0.9 (1) | H-2 (to N-H) |
| 6.99 | 7.02–6.96 | d | 2.3 | 0.9 (1) | H-4 |
| 6.70 | 6.75–6.66 | dd | 8.6, 2.3 | 0.8 (1) | H-6 |
| 3.75 | 3.82–3.69 | s | – | 3.3 (3) | OCH3 |
| 2.80 | 2.88–2.76 | t (A2B2, roofed) | 7.2 | 2.3 (2) | CH2NH2 |
| 2.71 | 2.76–2.65 | t (A2B2, roofed) | 7.1 | 2.4 (2) | ArCH2 |
| 1.35 | 1.68–1.02 | br s (fwhm 45 Hz) | – | 1.5 (2) | NH2 |

Notes an experimentalist needs:

- **Integrals are not quantitative.** D1 = 1 s with AQ = 2.34 s (3.3 s recycle) and only 4 scans: the aromatic CH (T1 ~3–5 s) read ~0.85–0.9 H while OCH3/CH2 read high. Parenthetical values are the structure's H counts. The broad NH2 also loses area to the baseline fit, hence 1.5 instead of 2.
- The 2.80/2.71 pair is a second-order A2B2 (Δν = 43 Hz, J = 7.1 Hz), not two clean triplets — inner lines are enhanced ~2.5:1 over outer. Mnova labelled both "m"; "t" with the roofing noted is what I'd write.
- The 2.80 vs 2.71 assignment (CH2N vs ArCH2) is by analogy to phenethylamine free base and is the one soft point; an HSQC settles it (CH2N ≈ 42 ppm, ArCH2 ≈ 27 ppm).
- Residual DMSO (2.50) and TMS (0.00) are excluded from the compound table.

```json
{"peaks": [{"shift": 10.63, "range": [10.55, 10.72], "mult": "br s", "J": [], "integral": 1.0}, {"shift": 7.22, "range": [7.17, 7.26], "mult": "d", "J": [8.6], "integral": 1.0}, {"shift": 7.08, "range": [7.05, 7.11], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.99, "range": [6.96, 7.02], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 6.70, "range": [6.66, 6.75], "mult": "dd", "J": [8.6, 2.3], "integral": 1.0}, {"shift": 3.75, "range": [3.69, 3.82], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.80, "range": [2.76, 2.88], "mult": "t", "J": [7.2], "integral": 2.0}, {"shift": 2.71, "range": [2.65, 2.76], "mult": "t", "J": [7.1], "integral": 2.0}, {"shift": 1.35, "range": [1.02, 1.68], "mult": "br s", "J": [], "integral": 2.0}]}
```