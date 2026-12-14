## Processing

One pass in MestReNova on `./bmse000607/1H`: Advised Processing (exponential apodisation, zero-fill, FT), automatic phase (ph0 −1.7°, ph1 0.1°), full-auto Whittaker baseline, then GSD peak picking and automatic multiplet analysis. 500 MHz (SFO1 499.8423), 4 scans, `zgpr`.

Spectrum: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-200538/spectrum.png` (Mnova document `processed.mnova` in the same folder).

Two checks resolved:

- **"Missing D2O line."** The header says D2O and the tool flagged that the 4.79 residual is absent. The pulse programme is `zgpr` with O1 = 2349.75 Hz = 4.70 ppm, i.e. HDO was presaturated. The header is right; there is simply a suppression hole at 4.7 ppm. No re-referencing needed on that account.
- **Line at 0.00 ppm.** Sharp singlet at −0.002 ppm, S/N 52, FWHM 1.6 Hz — DSS/TSP internal standard, as expected for a D2O sample. The axis is referenced on it, and that is the reference I kept.

## Peak table

Three compound singlets. No resolved couplings anywhere, so no J values. Integrals are relative (no structure given); I normalised to the 9.21 line = 1.00.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (rel.) |
|---|---|---|---|---|
| 9.209 | 9.24–9.18 | s | – | 1.00 |
| 7.209 | 7.23–7.17 | s | – | 2.8 |
| 3.806 | 3.82–3.74 | s | – | 9.8 |

Verification and caveats:

- I re-integrated the three regions from the FID independently of Mnova's normalisation and got 1.00 : 2.72 : 9.67 against Mnova's 1.00 : 2.80 : 9.87, so the ratio is solid to about ±3%. It does not reduce to small whole numbers (≈1 : 2.8 : 9.8), which with only 4 scans and an exchangeable-looking line is worth noting rather than rounding away.
- The 9.21 line is broader than the other two (FWHM 2.7 Hz vs 1.7 Hz) and is the one that spoils the integer ratio. That is the signature of a slowly exchanging XH in D2O, partly lost to deuterium exchange; treat its integral as a lower bound.
- Symmetric satellites at 3.95/3.66 ppm (±71.5 Hz, ¹J(CH) 143 Hz) and 7.37 ppm belong to the 3.806 and 7.209 singlets — ¹³C satellites, not compound peaks, and excluded from the table.
- Minor lines not from the main component, all S/N 30–150 but ≤2% of the 3.806 height: 3.828, 3.749, 3.73, 3.355 (methanol in D2O), 2.507, 7.238. I left them out of the compound list; 3.355 I can name, the others I cannot, so treat them as unassigned impurities rather than noise.
- Excluded by physics, not by choice: anything between roughly 4.5 and 4.9 ppm is unobservable under the presaturation hole.

```json
{"peaks": [{"shift": 9.209, "range": [9.18, 9.24], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.209, "range": [7.17, 7.23], "mult": "s", "J": [], "integral": 2.8}, {"shift": 3.806, "range": [3.74, 3.82], "mult": "s", "J": [], "integral": 9.8}]}
```