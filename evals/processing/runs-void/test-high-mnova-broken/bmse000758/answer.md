## Processing

Done in MestReNova (Advised Processing → autophase ph0 −1.3, ph1 0.9 → full-auto Whittaker baseline → solvent reference).

- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-180715/spectrum.png` (Mnova doc `processed.mnova` in the same folder).
- 500 MHz (SFO1 499.8423), `zg`, 16 scans, SW 12.99 ppm.
- Solvent **CDCl3 confirmed from its 13C satellites** (±104.5 Hz) at 7.260 ppm, so the solvent reference is right. The strong sharp line at −0.011 ppm is TMS/grease; I did **not** re-reference to it, because the satellite-confirmed CDCl3 line says the axis is already correct (a TMS-based shift would move everything by +0.011 ppm, i.e. nothing).
- Mnova's automatic multiplet analysis bailed out on every signal (its auto-ranges were only 0.01–0.03 ppm wide), so I took the line positions and areas from the same processed spectrum and fitted the multiplets by hand. Light exponential apodization (0.8 Hz) was needed to remove sinc wiggles around the very sharp 4.26 and TMS lines before integrating.

## What the spectrum is

Five 1H signals plus one 3H singlet at 4.26 ppm whose 13C satellites give ¹J(CH) = 145.4 Hz (an O–CH₃). The pattern — d/d pair with J = 9.8 Hz at 8.14/6.26 (coumarin H4/H3), a furan d(2.4)/dd(2.4, 0.9) pair, one lone aryl singlet, and OCH₃ at 4.26 — matches **bergapten (5-methoxypsoralen), C12H8O4, InChIKey BGEBZHIAGXMEMV-UHFFFAOYSA-N**, not its isomer xanthotoxin (8-MOP, OCH₃ 4.28 but H4 7.76, H3′ 6.81). I used that only to scale the integrals to 8 H; the table stands on its own.

## Peak table

1H NMR (500 MHz, CDCl3): integrals normalized over the six compound signals to 8 H.

| δ (ppm) | range (ppm) | mult | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 8.14 | 8.19–8.09 | d | 9.8 | 1.00 | H-4 |
| 7.58 | 7.63–7.54 | d | 2.4 | 1.00 | H-2′ (furan α) |
| 7.11 | 7.16–7.06 | s (br, FWHM 2.7 Hz) | — | 1.00 | H-8 |
| 7.01 | 7.06–6.96 | dd | 2.4, 0.9 | 1.00 | H-3′ |
| 6.26 | 6.31–6.20 | d | 9.8 | 1.00 | H-3 |
| 4.26 | 4.33–4.20 | s | — | 3.00 | OCH₃ (¹J_CH 145.4) |

Not the compound: 7.26 (CDCl3), −0.01 (TMS, huge), 1.24 (≈0.1 H, hydrocarbon/grease).

Caveat on the raw areas: before rounding, the measured ratios were 8.14 : 7.58 : 7.11 : 7.01 : 6.26 : 4.26 = 1.00 : 0.86 : 0.78 : 1.00 : 0.96 : 3.63 (stable to ±0.01 over integration windows of ±0.03 to ±0.08 ppm). This is a `zg` experiment with no relaxation delay, so the slow-relaxing isolated protons (notably H-8 at 7.11) read low and the fast-relaxing OCH₃ reads high. The integrals are therefore not quantitative; the 1:1:1:1:1:3 assignment is from the multiplet structure, not from the areas.

```json
{"peaks": [{"shift": 8.14, "range": [8.09, 8.19], "mult": "d", "J": [9.8], "integral": 1.0}, {"shift": 7.58, "range": [7.54, 7.63], "mult": "d", "J": [2.4], "integral": 1.0}, {"shift": 7.11, "range": [7.06, 7.16], "mult": "s", "J": [], "integral": 1.0}, {"shift": 7.01, "range": [6.96, 7.06], "mult": "dd", "J": [2.4, 0.9], "integral": 1.0}, {"shift": 6.26, "range": [6.20, 6.31], "mult": "d", "J": [9.8], "integral": 1.0}, {"shift": 4.26, "range": [4.20, 4.33], "mult": "s", "J": [], "integral": 3.0}]}
```