**Spectrum:** `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-183646/spectrum.png`
(processed document for hand touch-up: same folder, `processed.mnova`)

Processing: Advised Processing → autophase (ph0 0.5, ph1 0.2) → full-auto Whittaker baseline → solvent reference, then re-referenced onto the TMS singlet (S/N 374) at 0.000 ppm, which shifted the axis by −0.012 ppm. 500 MHz, D2O.

**What the spectrum is.** The pattern is a trans-cinnamoyl ester of quinic acid, i.e. chlorogenic acid (consistent with BMRB bmse000387). Evidence: a 15.9 Hz AB pair at 7.53/6.26 (trans C=C), a 1,2,4-trisubstituted aromatic set (d 2.1; dd 2.1, 8.2; d 8.2) typical of a catechol ring, and the quinic-acid cyclohexane (H-3 at 5.32, H-5 at 4.26, H-4 at 3.87, two diastereotopic CH2 at 2.19/2.04). C16H18O9 has 12 non-exchangeable H; the OH/CO2H protons are exchanged in D2O. The 4.79 HDO region is where the 6 exchangeable H went.

**Peak table** (integrals scaled to 12 H; raw Mnova relative values summed to 12.2 over these 10 multiplets, so each 1H signal is 1.0 ± 0.1)

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 7.53 | 7.56–7.49 | d | 15.9 | 1 | CH=CH–C=O (β, Ar-side) |
| 7.07 | 7.09–7.05 | d | 2.1 | 1 | Ar H-2 |
| 7.01 | 7.04–6.97 | dd | 8.2, 2.1 | 1 | Ar H-6 |
| 6.88 | 6.90–6.84 | d | 8.2 | 1 | Ar H-5 |
| 6.26 | 6.30–6.21 | d | 15.9 | 1 | =CH–CO (α) |
| 5.32 | 5.36–5.27 | ddd | 11.3, 9.8, 4.7 | 1 | H-3 (CH–O-acyl) |
| 4.26 | 4.28–4.23 | m (q-like, J ≈ 3.3) | ~3.3 | 1 | H-5 (CHOH) |
| 3.87 | 3.90–3.83 | dd | 9.9, 3.3 | 1 | H-4 (CHOH) |
| 2.19 | 2.25–2.10 | m | — | 2 | H-2a/H-6a |
| 2.04 | 2.09–1.98 | m | — | 2 | H-2b/H-6b |

Touch-ups I made to the automated output: the 15.9/16.0 Hz pair is one J, reported as 15.9 both ways; the 7.097 and 7.045 "multiplets" (0.01 each) are GSD shoulders of the 7.07 d and the 7.01 dd, not separate signals, and are dropped; the 0.000 line is TMS and the 4.79 line is HDO, both removed from the compound list. The 2.19/2.04 envelopes are genuinely overlapped (four diastereotopic CH2 protons, geminal J ≈ 13), so "m" is correct there; 4.26 is a narrow m that Mnova called a quartet.

Not checked: absolute configuration of the quinic acid core — 1H alone does not establish it, and I took the standard chlorogenic (3-O-caffeoyl, 5-O- in IUPAC numbering) stereochemistry as an assumption, not a measurement.

```json
{"peaks": [{"shift": 7.53, "range": [7.49, 7.56], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 7.07, "range": [7.05, 7.09], "mult": "d", "J": [2.1], "integral": 1.0}, {"shift": 7.01, "range": [6.97, 7.04], "mult": "dd", "J": [8.2, 2.1], "integral": 1.0}, {"shift": 6.88, "range": [6.84, 6.90], "mult": "d", "J": [8.2], "integral": 1.0}, {"shift": 6.26, "range": [6.21, 6.30], "mult": "d", "J": [15.9], "integral": 1.0}, {"shift": 5.32, "range": [5.27, 5.36], "mult": "ddd", "J": [11.3, 9.8, 4.7], "integral": 1.0}, {"shift": 4.26, "range": [4.23, 4.28], "mult": "m", "J": [3.3], "integral": 1.0}, {"shift": 3.87, "range": [3.83, 3.90], "mult": "dd", "J": [9.9, 3.3], "integral": 1.0}, {"shift": 2.19, "range": [2.10, 2.25], "mult": "m", "J": [], "integral": 2.0}, {"shift": 2.04, "range": [1.98, 2.09], "mult": "m", "J": [], "integral": 2.0}]}
```