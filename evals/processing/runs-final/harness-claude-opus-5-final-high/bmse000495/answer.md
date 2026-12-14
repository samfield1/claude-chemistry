## Processing

One dataset, Bruker `zgpr`, 500.13→SFO1 499.8423 MHz, 32768 complex points, SW 7002.8 Hz, NS 4, 300 K. Mnova did Advised Processing (exponential apodization → FT), automatic phase (ph0 0.9, ph1 0.0), full-auto Whittaker baseline, then GSD peak picking and multiplet analysis.

**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-192910/spectrum.png` (document: `.../processed.mnova`). That is the correctly referenced run — my first corrective call double-applied the reference (CDCl₃ landed at 7.221) and was discarded.

**Solvent/reference (the one judgement call).** The acqus header says D₂O and the pulse program presaturates at 4.701 ppm, but there is no HDO line and no saturation hole at 4.70 (max 1–2σ over 4.55–4.85), while the 7.26 singlet carries ¹³C satellites at ±104.5 Hz (¹J = 209 Hz, chloroform). The sample is in CDCl₃ with TMS; the header is a leftover parameter set. CHCl₃ = 7.26 and TMS = 0.00 agree to 0.005 ppm, so the shifts below are solid either way.

**Integral scale.** No structure was given, so I normalised on the three sharp singlets. They are CH₃: Lorentzian fits give equal areas (1.32, 1.44, 1.45 × 10⁵, ±5%) and ¹³C satellites symmetric about 1.089 at 1.212/0.966 ppm give ¹J(CH) = 123 Hz. Setting them to 3H each, the rest follows. Windowed integration of the singlets alone reads 2.5/2.9/2.6 H because of truncated Lorentzian tails and the multiplet underneath them — the fitted areas are the better number.

## Peak table (CDCl₃, 500 MHz, TMS = 0.00)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.26 | 7.23–7.29 | s | – | 0.08 (residual CHCl₃, solvent) |
| 3.26 | 3.22–3.31 | br s, w½ = 4.2 Hz | – | 0.7 |
| 1.63 | 1.52–1.74 | m | – | 2.6 |
| 1.41 | 1.25–1.52 | m | – | 2.4 |
| 1.09 | 1.078–1.100 | s | ¹J(CH) 123 | 3.0 |
| ~1.06 | 0.95–1.16 (under the 1.09 s) | m | app. spacings 10.2, 11.0 | 1.7 |
| 0.99 | 0.980–1.002 | s | – | 3.0 |
| 0.86 | 0.852–0.874 | s | – | 3.0 |
| 0.00 | −0.03–0.03 | s | – | 0.11 (TMS) |

Changes I made to Mnova's automatic table: it reported five "m" multiplets with no J and lumped 0.91–1.15 into one 2.87-unit lump. The three dominant lines there are narrow singlets (w½ 1.5–1.8 Hz) sitting on a broader multiplet, so I separated them; the weak lines at 1.212, 0.966, 0.740 ppm are ¹³C satellites of those methyls and are not compound peaks (they carry ~0.1 H of the total). The small 3.02 ppm line (23σ) is a trace impurity, left out.

Inferred, not verified: 9H as three quaternary-attached CH₃ singlets + ~7H of CH/CH₂ confined to 0.7–1.75 + one 1H-ish line at 3.26, total ≈ 17H with nothing olefinic or aromatic, fits a saturated bicyclic C₁₀H₁₈O (bornane/fenchane type) or its alcohol. The 3.26 line has no resolved coupling, so it is either an exchangeable OH (integral 0.7 H is consistent with partial exchange) or a CH with only small couplings. I did not identify the compound and would need a ¹³C or COSY/HSQC to.

```json
{"peaks": [{"shift": 7.26, "range": [7.23, 7.29], "mult": "s", "J": [], "integral": 0.08}, {"shift": 3.26, "range": [3.22, 3.31], "mult": "br s", "J": [], "integral": 0.7}, {"shift": 1.63, "range": [1.52, 1.74], "mult": "m", "J": [], "integral": 2.6}, {"shift": 1.41, "range": [1.25, 1.52], "mult": "m", "J": [], "integral": 2.4}, {"shift": 1.09, "range": [1.078, 1.100], "mult": "s", "J": [], "integral": 3.0}, {"shift": 1.06, "range": [0.95, 1.16], "mult": "m", "J": [], "integral": 1.7}, {"shift": 0.99, "range": [0.980, 1.002], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.86, "range": [0.852, 0.874], "mult": "s", "J": [], "integral": 3.0}, {"shift": 0.00, "range": [-0.03, 0.03], "mult": "s", "J": [], "integral": 0.11}]}
```