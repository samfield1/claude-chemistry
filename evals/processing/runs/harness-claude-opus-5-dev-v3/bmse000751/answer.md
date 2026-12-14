## Processing

One pass in MestReNova on `./bmse000751/1H` (Bruker `zg`, 500 MHz, TD 19478, NS 16, 298 K, header solvent CDCl₃):

- Advised Processing (apodization, zero-fill, FT)
- Automatic phase: ph0 −1.3°, ph1 +0.9°
- Full-auto Whittaker baseline
- Referenced on the residual solvent: 7.285 → 7.260 ppm

Reference check passed independently — the residual CHCl₃ singlet at 7.267 ppm carries its ¹³C satellites at ±104.5 Hz (¹J = 209 Hz), which confirms both the line assignment and that the header solvent (CDCl₃) is correct. No corrective re-processing needed.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163652/spectrum.png`
**Processed document (open to inspect/adjust by hand):** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-163652/processed.mnova`

## Peak table

No structure was supplied and the dataset carries no title file, so integrals are **relative**. I scaled them so that the three one-proton-sized signals average to 1.00 H.

| δ (ppm) | Range (ppm) | Mult. | J (Hz) | Integral |
|---|---|---|---|---|
| 7.63 | 7.65–7.60 | d | 2.3 | 1.00 (1H) |
| 7.01 | 7.04–6.99 | d | 2.3 | 1.07 (1H) |
| 6.15 | 6.17–6.13 | s | – | 0.92 (1H) |
| 4.19 | 4.20–4.16 | s | – | 3.36 (3H) |
| 4.05 | 4.07–4.03 | s | – | 3.61 (3H) |
| 2.40 | 2.42–2.38 | s | – | 4.33 (3H + impurity?) |

7.267 ppm (s, with ¹³C satellites) is residual CHCl₃ and is excluded from the compound list.

Notes, separating measurement from inference:

- Verified from the data: the 7.63/7.01 pair is mutually coupled with a matched J of 2.3 Hz — a meta-type / long-range four-bond relationship, not an ortho coupling (which would be 7–8.5 Hz). Two three-proton singlets at 4.19 and 4.05 sit in the OCH₃/NCH₃ window.
- Inferred and flagged: the 2.40 singlet integrates about 20–30 % high relative to the other two methyls. Either it overlaps a second methyl singlet or there is a small impurity underneath (toluene CH₃ at 2.36 is a common one, though I see no matching 7.1–7.3 multiplet above the solvent line). Worth expanding that region before quoting it as a clean 3H.
- The 6.15 singlet is sharp enough to be a ring CH rather than an exchangeable NH/OH, but I cannot rule out a small unresolved coupling inside the 20 Hz integration window.
- If you tell me the compound, I will rescale the integrals to the exact H count and re-check the multiplicities against the expected spin system.

```json
{"peaks": [{"shift": 7.63, "range": [7.60, 7.65], "mult": "d", "J": [2.3], "integral": 1.0}, {"shift": 7.01, "range": [6.99, 7.04], "mult": "d", "J": [2.3], "integral": 1.07}, {"shift": 6.15, "range": [6.13, 6.17], "mult": "s", "J": [], "integral": 0.92}, {"shift": 4.19, "range": [4.16, 4.20], "mult": "s", "J": [], "integral": 3.36}, {"shift": 4.05, "range": [4.03, 4.07], "mult": "s", "J": [], "integral": 3.61}, {"shift": 2.40, "range": [2.38, 2.42], "mult": "s", "J": [], "integral": 4.33}]}
```