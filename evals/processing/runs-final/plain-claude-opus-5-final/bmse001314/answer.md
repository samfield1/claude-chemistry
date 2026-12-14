## Processing

```
read  : bmse001314/1H   (Bruker, TD=32768 complex, SW=8012.8 Hz, SFO1=499.8423 MHz, DMSO-d6, 32 scans)
1 digital filter : left-shift FID by GRPDLY = 68 pts
2 window         : exponential, LB = 0.3 Hz
3 zero-fill      : 32k → 64k  (0.122 Hz/pt)
4 FT
5 phase          : PH0 = +70°, PH1 = +192°
                   (determined by (a) lineshape-symmetry fits of isolated lines and
                    (b) zeroing Im of complex region-integrals; both agree)
6 baseline       : airPLS (λ=1e7) on the real part
7 reference      : internal TMS → 0.000 ppm (found at 0.0035; DMSO-d5 then 2.505, HDO 3.363)
S/N ≈ 6×10⁴ (tallest line vs rms noise 9–12 ppm); linewidth 1.2–1.5 Hz on sharp singlets
```

Figures written: **`spectrum_overview.png`** (full spectrum + 7.8–1.7 ppm expansion with the integrated regions shaded) and **`multiplets.png`** (10 multiplet expansions). The spectrum is clean: signal only at 7.5, 5.70, 4.75, 4.14, 4.00, 3.63, 3.00, 2.68, 2.39, 1.98 ppm, plus HDO (3.363) and DMSO-*d*₅ (2.505); baseline flat to ±0.0005 of the tallest peak.

Integrals are normalised to the mean of the eight equal (one-proton) multiplets → 1 H = 2.371×10¹⁰.

## Peaks

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) |
|---|---|---|---|---|
| 7.513 | 7.497–7.537 | d | 5.9 | 0.41 |
| 7.485 | 7.467–7.497 | s (sharp, 2.4 Hz) | – | 0.57 |
| 5.701 | 5.655–5.776 | br s (FWHM 6.4 Hz) | – | 0.93 |
| 4.751 | 4.700–4.818 | m (≈t, 5.5) | ~5.5 | 0.24 |
| 4.140 | 4.090–4.186 | d, broad lines (AB partner of 4.003) | 15.1 | 0.99 |
| 4.003 | 3.952–4.056 | dd (roof-effect toward 4.140) | 15.1, 2.6 | 1.15 |
| 3.633 | 3.602–3.667 | s (OCH₃; ¹J_CH = 146.6 Hz from ¹³C satellites) | – | 2.85 → 3 H |
| 3.363 | 3.338–3.400 | s — **H₂O/HDO** | – | 3.05 |
| 3.001 | 2.920–3.060 | ddd (1:3:3:1, looks like a q) | 8.9, 8.5, 7.9 | 1.05 |
| 2.681 | 2.640–2.736 | dd (4 equal lines) | 16.0, 8.5 | 0.97 |
| 2.505 | 2.486–2.534 | quint — **DMSO-d₅** | 1.75 | 0.25 |
| 2.392 | 2.332–2.440 | t (1:2:1) | 7.9 | 0.98 |
| 1.980 | 1.930–2.028 | ddd (8 lines) | 14.2, 8.8, 1.8 | 0.97 |
| 0.000 | −0.02–0.02 | s — **TMS** | – | 0.002 |

Notes worth knowing:
- **Aromatic region**: 7.485 (s) + 7.513 (d, 5.9) add up to 0.97 H, i.e. **one** proton in two forms (57:43). The doublet lines are broader (3.8–4.0 Hz) than the singlet (2.4 Hz) and the singlet is 14.2 Hz (0.028 ppm) upfield — classic for a CH next to a partly H/D-exchanged N–H (or, alternatively, two slowly-interconverting isomers).
- 7.485 and 5.701 are **carbon**-bound (symmetric ¹³C satellites at ¹J = 190 and 160 Hz, 0.5–1 % each); 3.633 is a CH₃ (¹J = 146.6 Hz, satellites at 3.777/3.488).
- 3.001 couples to 1.980 (8.8), 2.681 (8.5) and 2.392 (7.9) — hence the apparent quartet.
- Minor extra signals (~10 % of a related species/impurity): 2.03–2.22 (0.11 H), 2.54–2.64 (0.12 H), 2.74–2.92 (0.12 H), 5.633 (0.08 H), 7.407 (0.06 H), plus a very broad hump 6–7.4 ppm (0.35 H, probably exchanging NH/OH).
- Total non-solvent, non-impurity integral = 11 H (3 H + 8 × 1 H).

```json
{"peaks": [{"shift": 7.513, "range": [7.497, 7.537], "mult": "d", "J": [5.9], "integral": 0.41}, {"shift": 7.485, "range": [7.467, 7.497], "mult": "s", "J": [], "integral": 0.57}, {"shift": 5.701, "range": [5.655, 5.776], "mult": "br s", "J": [], "integral": 0.93}, {"shift": 4.751, "range": [4.700, 4.818], "mult": "m", "J": [5.5], "integral": 0.24}, {"shift": 4.140, "range": [4.090, 4.186], "mult": "d", "J": [15.1], "integral": 0.99}, {"shift": 4.003, "range": [3.952, 4.056], "mult": "dd", "J": [15.1, 2.6], "integral": 1.15}, {"shift": 3.633, "range": [3.602, 3.667], "mult": "s", "J": [], "integral": 2.85}, {"shift": 3.363, "range": [3.338, 3.400], "mult": "s", "J": [], "integral": 3.05}, {"shift": 3.001, "range": [2.920, 3.060], "mult": "ddd", "J": [8.9, 8.5, 7.9], "integral": 1.05}, {"shift": 2.681, "range": [2.640, 2.736], "mult": "dd", "J": [16.0, 8.5], "integral": 0.97}, {"shift": 2.505, "range": [2.486, 2.534], "mult": "quint", "J": [1.75], "integral": 0.25}, {"shift": 2.392, "range": [2.332, 2.440], "mult": "t", "J": [7.9], "integral": 0.98}, {"shift": 1.980, "range": [1.930, 2.028], "mult": "ddd", "J": [14.2, 8.8, 1.8], "integral": 0.97}, {"shift": 0.000, "range": [-0.02, 0.02], "mult": "s", "J": [], "integral": 0.002}]}
```