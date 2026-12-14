# Processing

Done in MestReNova (one pass, one rescale call): Advised Processing (window + FT), automatic phase (ph0 1.3, ph1 1.8), full-auto Whittaker baseline, referenced on the residual CDCl₃ singlet (7.285 → 7.260 ppm), then GSD peak picking and automatic multiplet analysis.

Spectrum (500 MHz, CDCl₃):
`/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185515/spectrum.png`
Processed document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-185515/processed.mnova`

Referencing note: CDCl₃ is confirmed by its ¹³C satellites (±104.5 Hz, ¹J = 209 Hz) and sits exactly at 7.260 after referencing. There is also an intense sharp singlet at −0.018 ppm (TMS, or grease). The two readings disagree by 0.018 ppm (9 Hz); I kept the satellite-confirmed solvent reference, since it is the stronger evidence. If you prefer TMS = 0.000, add 0.018 ppm to every shift below.

# Peak table

Integrals scaled to 15 H. Verified sum: 14.99.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | note |
|---|---|---|---|---|---|
| 4.01 | 4.06–3.98 | t (app) | 5.8 | 1 H | really the collapsed X part of a tt; CH–OH |
| 3.07 | 3.13–3.02 | m (br) | — | 2 H | Mnova called this "dq, 3.0/5.4"; it is an unresolved broad envelope, not a dq |
| 2.29 | 2.30–2.29 | — | — | 0.1 H | 0.1 H shoulder on the high-frequency side of the singlet; impurity/satellite, not compound H |
| 2.25 | 2.27–2.23 | s | — | 3 H | N–CH₃ |
| 2.00 | 2.14–1.91 | m | — | 6 H | ring CH₂ envelope |
| 1.65 | 1.72–1.60 | m | — | 3 H | ring CH₂ + OH (OH not resolved separately) |

Excluded as non-compound: 7.26 (CHCl₃) and −0.02 (TMS/grease).

What I verified vs. inferred: the shifts, ranges, J and integral ratios come from the processed data. The structure assignment (tropine) is my inference from the pattern — 1 : 2 : 3 : 6 : 3 with a 3 H singlet at 2.25 (NCH₃), a 1 H triplet at 4.01 (H3, CHOH), 2 H at 3.07 (H1/H5 bridgeheads), no aromatic or olefinic signals, and 15 H total. It is consistent but not proven by ¹H alone; a ¹³C or HSQC would settle it. The 1.65 integral of 3 H implies the OH falls in that envelope rather than appearing as its own line, which is normal for a non-dried CDCl₃ sample.

```json
{"peaks": [{"shift": 4.01, "range": [3.98, 4.06], "mult": "t", "J": [5.8], "integral": 1.0}, {"shift": 3.07, "range": [3.02, 3.13], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.25, "range": [2.23, 2.27], "mult": "s", "J": [], "integral": 3.0}, {"shift": 2.00, "range": [1.91, 2.14], "mult": "m", "J": [], "integral": 6.0}, {"shift": 1.65, "range": [1.60, 1.72], "mult": "m", "J": [], "integral": 3.0}]}
```