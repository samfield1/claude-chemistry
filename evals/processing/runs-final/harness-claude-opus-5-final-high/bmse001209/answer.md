## Processing

One pass in MestReNova: Advised Processing (FT with the acqus parameters), automatic phase (ph0 −4.8, ph1 +2.9), full-auto Whittaker baseline, then referencing. 500 MHz, DMSO-d6.

Referencing note: the header solvent (DMSO) is confirmed by the residual CHD2 line at 2.50 ppm, and there is a sharp TMS singlet (S/N 3532) at 0.000 after a +0.009 ppm shift was applied. Both references agree to 0.009 ppm, so the axis is solid.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211013/spectrum.png`
**Mnova document (for hand touch-up):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-211013/processed.mnova`

## Corrections I made to the automatic table

- **1.25 ppm**: Mnova fitted one "dd, J = 6.5, 12.3". That is wrong — 12.3 Hz is the 0.025 ppm separation between two doublet *centres*, not a coupling. It is two overlapping 3H doublets, J = 6.5 (the diastereotopic isopropyl methyls). Split into 1.25 and 1.23.
- **4.82 ppm**: the integration window (4.83–4.80) was clipped to a sliver and returned 0.17 H. With the window opened over the whole multiplet this is 1 H. Taking one H = 0.81 (unscaled units), the corrected total over all compound signals is 18.0 H, which is self-consistent.
- **3.41 / 3.30 ppm**: merged into one region 3.42–3.23. It integrates to ~1.3 H, i.e. 1 H of compound plus residual HDO.
- **2.87 ppm**: labelled "t, 11.2" by Mnova; it is the second limb of the diastereotopic N–CH₂ and is an apparent triplet from a dd with two similar couplings (J_gem ≈ 12, J_vic ≈ 10). Its partner at 2.94 shows only the 12.1 Hz geminal coupling resolved.
- **2.509 ppm** removed from the compound list: residual DMSO-d5.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 9.19 | 9.26–9.13 | s (br) | – | 1 H |
| 9.03 | 9.10–9.01 | s (br) | – | 1 H |
| 8.99 | 9.01–8.93 | s (br) | – | 1 H |
| 8.53 | 8.59–8.46 | s (br) | – | 1 H |
| 6.81 | 6.87–6.79 | d | 2.1 | 1 H |
| 6.74 | 6.79–6.71 | d | 8.0 | 1 H |
| 6.63 | 6.68–6.59 | dd | 8.1, 2.1 | 1 H |
| 5.96 | 6.03–5.90 | d (br) | ~4 (poorly resolved) | 1 H |
| 4.82 | 4.88–4.76 | m | – | 1 H |
| 3.42–3.23 | 3.42–3.23 | m | – | 1 H (+ residual H₂O) |
| 2.94 | 3.02–2.91 | dd | 12.1, small (unresolved) | 1 H |
| 2.87 | 2.91–2.77 | dd (app. t) | 11.2 | 1 H |
| 1.25 | 1.33–1.21 | d | 6.5 | 3 H |
| 1.23 | 1.21–1.16 | d | 6.5 | 3 H |

Total 18 H. Residual DMSO-d5 at 2.50, TMS at 0.00.

## What the spectrum says about the compound (inferred, not requested)

The data read cleanly as isoprenaline (isoproterenol) hydrochloride, C₁₁H₁₈ClNO₃, MW 247.72, InChIKey IROWCYIEJAOFOW-UHFFFAOYSA-N (formula and key computed, not recalled):

- 1,2,4-trisubstituted ring (d 8.0 / d 2.1 / dd 8.1, 2.1) = 3,4-dihydroxyphenyl
- 2 × ArOH at 9.19 and 9.03; NH₂⁺ as two broad lines at 8.99 and 8.53 (slow exchange, consistent with a salt, and the reason the H count is 18 rather than 17)
- benzylic CH–OH: OH d at 5.96, CH m at 4.82
- diastereotopic N–CH₂ at 2.94/2.87, J_gem 12.1
- isopropyl: CH in the 3.3 envelope, two 3H doublets J = 6.5

The CH(CH₃)₂ methyls being inequivalent (two doublets rather than one) is the expected consequence of the adjacent stereocentre. The sample itself is racemic as far as 1H can tell — NMR does not distinguish the enantiomers.

```json
{"peaks": [{"shift": 9.19, "range": [9.26, 9.13], "mult": "s", "J": [], "integral": 1.0}, {"shift": 9.03, "range": [9.10, 9.01], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.99, "range": [9.01, 8.93], "mult": "s", "J": [], "integral": 1.0}, {"shift": 8.53, "range": [8.59, 8.46], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.81, "range": [6.87, 6.79], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 6.74, "range": [6.79, 6.71], "mult": "d", "J": [8.0], "integral": 1.0}, {"shift": 6.63, "range": [6.68, 6.59], "mult": "dd", "J": [8.1, 2.1], "integral": 1.0}, {"shift": 5.96, "range": [6.03, 5.90], "mult": "d", "J": [4.0], "integral": 1.0}, {"shift": 4.82, "range": [4.88, 4.76], "mult": "m", "J": [], "integral": 1.0}, {"shift": 3.30, "range": [3.42, 3.23], "mult": "m", "J": [], "integral": 1.0}, {"shift": 2.94, "range": [3.02, 2.91], "mult": "dd", "J": [12.1], "integral": 1.0}, {"shift": 2.87, "range": [2.91, 2.77], "mult": "dd", "J": [11.2, 11.2], "integral": 1.0}, {"shift": 1.25, "range": [1.33, 1.21], "mult": "d", "J": [6.5], "integral": 3.0}, {"shift": 1.23, "range": [1.21, 1.16], "mult": "d", "J": [6.5], "integral": 3.0}]}
```