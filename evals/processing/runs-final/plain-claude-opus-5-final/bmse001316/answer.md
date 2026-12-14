## Processing

| step | what I did |
|---|---|
| read | Bruker `fid` + `acqus`: TD 32768, SW 8012.82 Hz (16.03 ppm), SFO1 499.8423 MHz, DMSO‑*d*₆, 298 K, NS 32, `zgcppr` |
| group delay | `remove_digital_filter(..., truncate=False)` (GRPDLY 67.98, non‑truncated → no leftover linear phase) |
| window / zero‑fill / FT | 0.3 Hz exponential, ZF to 64 k, complex FT |
| phase | p0 = −202.3°, p1 = +137.2°. Not guessed: I fitted complex Lorentzians (absorption + i·dispersion + complex baseline) to 9 isolated multiplets and regressed the fitted phase vs. index (residuals ≤ 8°). Check: residual negative lobes beside the strongest lines are < 0.7 % of peak height |
| baseline | signal mask (10σ envelope, 75 % of points are baseline) → windowed‑median nodes → smoothed interpolation; post‑correction baseline rms = 0.14 × noise, offset ≈ 0 |
| reference | residual DMSO‑*d*₅ quintet set to 2.500 ppm (no `procs`/SR available) |
| quality | digital resolution 0.12 Hz/pt, line width 1.1–1.7 Hz, S/N ≈ 1.9 × 10⁴ |

**Spectrum:** `spectrum.png` — full spectrum with red integral curves + 7 expansions (file written in the work directory).

## Peak table

Integrals normalised to the OCH₃ singlet = 3.00 H. J values from multi‑Lorentzian deconvolution of each multiplet.

| δ (ppm) | range (ppm) | mult. | J (Hz) | integral (H) | assignment |
|---|---|---|---|---|---|
| 10.692 | 10.590–10.790 | br s | – | 0.68 | Ar‑O**H** (exchange‑broadened, fwhm 12.7 Hz) |
| 7.826 | 7.775–7.880 | d | 15.7 | 0.92 | CH=CH (*trans*) |
| 7.720 | 7.686–7.762 | m (app. d of fine m, ~7.5 / ~1.9) | – | 1.94 | Ph H‑2,6 |
| 7.656 | 7.605–7.686 | d | 15.7 | 0.97 | CH=CH (*trans*) |
| 7.450 | 7.395–7.505 | m (2nd‑order) | – | 2.89 | Ph H‑3,4,5 |
| 6.023 | 5.985–6.062 | d | 2.2 | 1.01 | Ar‑H (meta‑coupled) |
| 5.928 | 5.890–5.965 | d | 2.2 | 0.97 | Ar‑H (meta‑coupled) |
| 3.878 | 3.835–3.925 | s | – | 3.00 | OCH₃ |
| 3.357 | 3.150–3.560 | br s | – | 9.03 | HOD (solvent) |
| 2.500 | 2.478–2.528 | quint | 1.8 | 1.07 | DMSO‑*d*₅ (solvent) |

Notes
- The two 15.7 Hz doublets are one AB pair (Δν 85 Hz, inner/outer intensity ratio 1.44 obs. vs 1.45 calc.); true shifts after AB correction are 7.825 / 7.658 ppm.
- 7.72 (2H) + 7.45 (3H) = monosubstituted phenyl; 6.02/5.93 (J = 2.2 Hz) = meta‑coupled pair on a di‑oxygenated ring. With OCH₃ and one ArOH this is **cardamonin** (2′,4′‑dihydroxy‑6′‑methoxychalcone, C₁₆H₁₄O₄ — consistent with the CID 641785 in the acquisition path). The chelated 2′‑OH (δ ≈ 13.9) falls **outside** the acquired window (axis spans −3.3 → 12.7 ppm), which is why only 12.4 of 14 H are seen; the 4′‑OH reads 0.68 H from exchange broadening.
- Minor impurities (not tabulated): ~0.18 H at 3.73–3.82, weak lines at 7.25–7.40 and 2.3–2.45 (< 0.05 H each), TMS trace at 0.00.

```json
{"peaks": [{"shift": 10.692, "range": [10.590, 10.790], "mult": "br s", "J": [], "integral": 0.68}, {"shift": 7.826, "range": [7.775, 7.880], "mult": "d", "J": [15.7], "integral": 0.92}, {"shift": 7.720, "range": [7.686, 7.762], "mult": "m", "J": [], "integral": 1.94}, {"shift": 7.656, "range": [7.605, 7.686], "mult": "d", "J": [15.7], "integral": 0.97}, {"shift": 7.450, "range": [7.395, 7.505], "mult": "m", "J": [], "integral": 2.89}, {"shift": 6.023, "range": [5.985, 6.062], "mult": "d", "J": [2.2], "integral": 1.01}, {"shift": 5.928, "range": [5.890, 5.965], "mult": "d", "J": [2.2], "integral": 0.97}, {"shift": 3.878, "range": [3.835, 3.925], "mult": "s", "J": [], "integral": 3.00}, {"shift": 3.357, "range": [3.150, 3.560], "mult": "br s", "J": [], "integral": 9.03}, {"shift": 2.500, "range": [2.478, 2.528], "mult": "quint", "J": [1.8], "integral": 1.07}]}
```