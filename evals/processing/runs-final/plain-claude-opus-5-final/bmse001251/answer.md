## 1. Processing

Read straight from `./bmse001251/1H` (`fid` + `acqus`): 1H, 500 MHz (SFO1 = 499.842374 MHz), SW = 8012.82 Hz (16.03 ppm), TD = 32768 (16384 complex), NS = 8, CDCl₃, `zgcppr`, GRPDLY = 67.98.

| step | what I did |
|---|---|
| digital filter | removed the Bruker group delay **exactly** (frequency‑domain phase ramp = fractional circular shift by 67.984 pts) instead of chopping an integer number of points — avoids a ~360° residual PH1 |
| window | exponential, LB = 0.3 Hz (keeps 0.98 Hz lines resolved) |
| zero fill | 16384 → 65536 (0.122 Hz/pt), first point ×0.5 |
| FT | complex FT + reverse (Bruker order) |
| phase | measured the absorption‑mode phase of 6 isolated single lines spread over the whole sweep (line‑symmetry criterion), linear fit → **PH0 = +118.6°, PH1 = +180.3°** (the 180° is the leftover of the filter delay). Residual negative lobes ≤ 0.3 % of tallest peak |
| baseline | airPLS (asymmetric penalised least squares, 2nd‑derivative smoothness) on the real part → residual offset < 1e‑4 of max |
| reference | TMS singlet (FWHM 0.98 Hz) set to 0.000 ppm (it sat at +0.0228 ppm) |

Quality: noise σ = 9·10⁻⁶ of the tallest line (S/N ≈ 1·10⁵), TMS FWHM 0.98 Hz.

Plots written to **`spectrum.png`** (full + ×5.5 vertical with the integral regions shaded/labelled) and **`zooms.png`** (15 multiplet zooms). Inline preview (cube‑root intensity):

```
                                                           ^
                                                           ^|
                                                           ||        ^
                                                           ||        |
                                                           ||        |
                                                           ||        |
                                                           ||        |                           ^
                                                           ||        |    ^                      |                ^
                         ^^      ^                         ||        |    |                      |                |
             ^        ^  ||      |                         ||        |    |                      |                |
            ^|        |  ||      |        ^                ||        |    |                      |                |
            ||        |  ||      |        |                ||        |    |                      |                |
        ^   ||        |  ||      |        |                ||        |    |                      |                |
        |   ||        |  ||      |        |                ||      ^ |  ^ |                      |                |
        |   ||        |  ||      |        |             ^^^||      | | ^| |            ^^        |                |
        |   ||        |  ||     ^|        |             |||||      | | ||^|            ||        |                |
        |   ||        |  ||     ||        |             |||||^^   ^|^|^||||            ||   ^^^^^| ^            ^^| ^
      ^^||^^||^^^   ^ ||^|| ^ ^^|| ^^   ^^| ^ ^^^^      ||||||| ^ ||||||||||^         ^||^ ^||||||^|^^^^^      ^|||^|^^^
  ^^^^|||||||||||^^^|^|||||^|^||||^||^^^|||^|^||||^^^^^^|||||||^|^|||||||||||^^^^^^^^^||||^||||||||||||||^^^^^^|||||||||
   +             +             +             +             +             +             +             +            +
   8             7             6             5             4             3             2             1            0   ppm
```

## 2. Peak table

Integrals normalised to the 7.625 doublet = 2.00 H (clean AA′BB′ doublet, best anchor). Regions are the ones actually summed.

| # | δ (ppm) | range (ppm) | mult. | J (Hz) | integral |
|---|---|---|---|---|---|
| 1 | 7.6249 | 7.555–7.690 | d | 8.3 | 2.00 |
| 2 | 7.2989 | 7.287–7.335 | d | 8.4 | 1.97 |
| 3 | 7.2831 | 7.265–7.287 | s — residual **CHCl₃** | – | 0.68 |
| 4 | 6.6039 | 6.555–6.655 | br s (FWHM 3.2 Hz) | – | 2.08 |
| 5 | 6.3715 | 6.325–6.420 | br s (FWHM 2.3 Hz) | – | 1.94 |
| 6 | 5.8580 | 5.840–5.905 | d | 1.3 | 2.21 |
| 7 | 5.8218 | 5.775–5.840 | d | 1.3 | 2.06 |
| 8 | 5.1805 | 5.135–5.230 | br s (FWHM 4.2 Hz) | – | 1.96 |
| 9 | 4.1230 | 4.085–4.205 | m | ~12, 6, 2.5 | 1.95 |
| 10 | 4.0340 | 3.999–4.085 | m (≈sextet/septet) | 6.1 | 0.64 |
| 11 | 3.9844 | 3.955–3.999 | s (FWHM 1.2 Hz) | – | 5.45 |
| 12 | 3.9146 | 3.893–3.950 | s (FWHM 1.2 Hz) | – | 6.31 |
| 13 | 3.3889 | 3.328–3.452 | dd | 8.2, 5.3 | 2.15 |
| 14 | 3.2307 | 3.180–3.300 | s + m underneath | – | 8.10 |
| 15 | 3.0230 | 2.950–3.110 | m (≥8 lines) | ~10.8, 8.4, 2.6 | 2.15 |
| 16 | 2.8725 | 2.825–2.920 | br d / 2 br s | 3.4 | 6.22 |
| 17 | 1.9044 | 1.775–2.055 | br m | – | 1.87 |
| 18 | 1.2129 | 1.178–1.252 | d | 6.1 | 3.04 |
| 19 | 0.0000 | −0.035–0.035 | s — **TMS** | – | 1.27 |

Notes / caveats worth knowing:
- **#2 overlaps CHCl₃.** Three‑Lorentzian deconvolution of 7.265–7.335 gives doublet lines 7.3072 + 7.2906 (FWHM 1.7 Hz) = 2.05 H and a sharp 0.84 Hz singlet at 7.2831 = 0.61 H. With TMS = 0 the CHCl₃ line lands at 7.283, not 7.26 (concentrated sample); if you prefer CHCl₃ = 7.26 as reference, subtract 0.023 ppm from every shift.
- **#6/#7** are the two halves of one 4‑line pattern (two 1.3 Hz doublets 18 Hz apart) — looks like a =CH₂.
- **#14** is a very intense sharp singlet (≈6 H worth, area 15.4) sitting on a 4‑line multiplet (≈2 H, lines at 3.263/3.248/3.240/3.213); I could not integrate them separately, so the region is reported as one.
- The integral set is **not self‑consistent with a single pure compound**: one family of signals is cleanly 2 H‑like (#1,2,4,5,8,9,13,15,17), while the four very sharp intense singlets (3.98, 3.92, 3.23, 2.87) and the 1.21 d / 4.03 m give non‑integer ratios. The 1.2129 d (J = 6.1) + 4.034 sextet/septet (J = 6.1) + the un‑integrated broad hump at 1.3–1.6 ppm look like **isopropanol**. There are also small broad humps (4.3–5.0 and 0.8–1.1 ppm, each ≲0.25 H) that I deliberately left out of the integrals.

```json
{"peaks": [{"shift": 7.6249, "range": [7.555, 7.69], "mult": "d", "J": [8.3], "integral": 2.0}, {"shift": 7.2989, "range": [7.287, 7.335], "mult": "d", "J": [8.4], "integral": 1.97}, {"shift": 7.2831, "range": [7.265, 7.287], "mult": "s (CHCl3)", "J": [], "integral": 0.68}, {"shift": 6.6039, "range": [6.555, 6.655], "mult": "br s", "J": [], "integral": 2.08}, {"shift": 6.3715, "range": [6.325, 6.42], "mult": "br s", "J": [], "integral": 1.94}, {"shift": 5.858, "range": [5.84, 5.905], "mult": "d", "J": [1.3], "integral": 2.21}, {"shift": 5.8218, "range": [5.775, 5.84], "mult": "d", "J": [1.3], "integral": 2.06}, {"shift": 5.1805, "range": [5.135, 5.23], "mult": "br s", "J": [], "integral": 1.96}, {"shift": 4.123, "range": [4.085, 4.205], "mult": "m", "J": [], "integral": 1.95}, {"shift": 4.034, "range": [3.999, 4.085], "mult": "m", "J": [6.1], "integral": 0.64}, {"shift": 3.9844, "range": [3.955, 3.999], "mult": "s", "J": [], "integral": 5.45}, {"shift": 3.9146, "range": [3.893, 3.95], "mult": "s", "J": [], "integral": 6.31}, {"shift": 3.3889, "range": [3.328, 3.452], "mult": "dd", "J": [8.2, 5.3], "integral": 2.15}, {"shift": 3.2307, "range": [3.18, 3.3], "mult": "s + m", "J": [], "integral": 8.1}, {"shift": 3.023, "range": [2.95, 3.11], "mult": "m", "J": [], "integral": 2.15}, {"shift": 2.8725, "range": [2.825, 2.92], "mult": "br d", "J": [3.4], "integral": 6.22}, {"shift": 1.9044, "range": [1.775, 2.055], "mult": "br m", "J": [], "integral": 1.87}, {"shift": 1.2129, "range": [1.178, 1.252], "mult": "d", "J": [6.1], "integral": 3.04}, {"shift": 0.0, "range": [-0.035, 0.035], "mult": "s (TMS)", "J": [], "integral": 1.27}]}
```