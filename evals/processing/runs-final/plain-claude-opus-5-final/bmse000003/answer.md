## Processing

**Data:** Bruker `zg`, 400.13 MHz (¹H), D₂O, 306 K, **NS = 1**, TD = 32768 (16384 complex), SW = 4807.7 Hz (12.02 ppm), AQ = 3.41 s.

Pipeline (nmrglue):

1. **Digital-filter group delay removed** (DECIM 32 / DSPFVS 12).
2. **Apodisation** em, LB = 0.3 Hz → **zero-fill to 64 k** → **FT** → reverse (Bruker order). Digital resolution 0.073 Hz/pt; measured linewidths 1.4–1.9 Hz.
3. **Phasing:** `p0 = –32.0°, p1 = –20.3°` (convention exp[i(p0+p1·x)]). Obtained by minimising the *lineshape asymmetry* of the three singlets in the spectrum (H8 x = 0.236 → –36.8°, HDO x = 0.500 → –42.4°, reference peak x = 0.900 → –50.3°), which fall on a straight line. (Naïve ACME autophase locked onto the huge HDO wings and gave a nonsense p1 ≈ –190°, so it was rejected.)
4. **Baseline:** asymmetric-least-squares (λ = 1e7, p = 0.001) on the 8×-decimated real spectrum with the HDO region (4.25–5.35 ppm) masked out, then per-region **local linear baselines** from flanking windows for the integrals.
5. **Referencing:** the sharp upfield singlet (internal DSS) set to 0.000 ppm (SR = +0.1039 ppm); HDO then appears at 4.806 ppm.
6. Noise (8.5–9.5 ppm) σ = 141; S/N of the 7.97 line = 150:1 in a single scan.

**Plots written to the work dir:** `spectrum_overview.png` (FID, full-scale spectrum, and the expanded 8.6 → –0.6 ppm spectrum with assignments) and `multiplets.png` (every multiplet with the fitted first-order model, stick positions and the shaded integration window).

Peaks were picked on the baseline-corrected real spectrum (6σ height **and** 5σ prominence, 0.07 Hz parabolic refinement), and each multiplet was then fitted with a first-order Lorentzian multiplet model (centre, J's, linewidth, amplitude + linear baseline; residual rms = 1.0–1.7σ). Integrals are trapezoidal over the listed window with a local linear baseline, normalised to the 7.97 singlet = 1.00.

The J-network is fully self-consistent (J₂′,₂″ = 14.07/14.06; J₁′,₂′ = 7.37/7.39; J₁′,₂″ = 6.36/6.40; J₂′,₃′ = 6.20/6.23; J₂″,₃′ = 3.57/3.68; J₃′,₄′ = 3.27/3.24; J₄′,₅′ = 3.63/3.67; J₄′,₅″ = 4.72/4.59) — the sample is **2′-deoxyguanosine** (one aromatic singlet H8, deoxyribose H1′ pseudo-triplet, diastereotopic H2′/H2″ and H5′/H5″).

## Peak table

| δ (ppm) | integrated range (ppm) | mult. | J (Hz) | integral (rel. 1H) | assignment |
|---|---|---|---|---|---|
| 7.9711 | 7.930 – 8.010 | s | – | 1.00 | H8 |
| 6.2864 | 6.240 – 6.340 | dd (apparent t) | 7.4, 6.4 | 0.99 | H1′ |
| 4.806 | 4.68 – 5.30 | br s | – | ≈130 (solvent) | HDO |
| 4.6118 | 4.565 – 4.665 | ddd | 6.2, 3.7, 3.3 | 1.09* | H3′ |
| 4.1189 | 4.050 – 4.190 | ddd | 4.6, 3.7, 3.2 | 1.05 | H4′ |
| 3.8083 | 3.779 – 3.880 | dd | 12.5, 3.6 | 1.11 | H5′ |
| 3.7464 | 3.700 – 3.779 | dd | 12.5, 4.7 | 0.99 | H5″ |
| 2.7768 | 2.700 – 2.860 | ddd | 14.1, 7.4, 6.2 | 0.93 | H2′ |
| 2.5003 | 2.420 – 2.600 | ddd | 14.1, 6.4, 3.6 | 0.98 | H2″ |
| 0.0000 | –0.050 – 0.050 | s | – | 0.21 | DSS (9H, chem.-shift ref.) |

\* H3′ sits on the foot of the HDO line — its integral (and the weakest of its eight lines) carry the largest error. Integral precision elsewhere is ≈ ±0.05 (1 scan); H5′/H5″ show AB intensity distortion (Δδ = 24.8 Hz, J = 12.5 Hz), which is why the inner lines are ~2.5× the outer ones. Exchangeable NH/NH₂ protons are invisible in D₂O.

```json
{"peaks": [{"shift": 7.9711, "range": [7.93, 8.01], "mult": "s", "J": [], "integral": 1.0}, {"shift": 6.2864, "range": [6.24, 6.34], "mult": "dd", "J": [7.4, 6.4], "integral": 0.99}, {"shift": 4.806, "range": [4.68, 5.3], "mult": "br s", "J": [], "integral": 130.0}, {"shift": 4.6118, "range": [4.565, 4.665], "mult": "ddd", "J": [6.2, 3.7, 3.3], "integral": 1.09}, {"shift": 4.1189, "range": [4.05, 4.19], "mult": "ddd", "J": [4.6, 3.7, 3.2], "integral": 1.05}, {"shift": 3.8083, "range": [3.779, 3.88], "mult": "dd", "J": [12.5, 3.6], "integral": 1.11}, {"shift": 3.7464, "range": [3.7, 3.779], "mult": "dd", "J": [12.5, 4.7], "integral": 0.99}, {"shift": 2.7768, "range": [2.7, 2.86], "mult": "ddd", "J": [14.1, 7.4, 6.2], "integral": 0.93}, {"shift": 2.5003, "range": [2.42, 2.6], "mult": "ddd", "J": [14.1, 6.4, 3.6], "integral": 0.98}, {"shift": 0.0, "range": [-0.05, 0.05], "mult": "s", "J": [], "integral": 0.21}]}
```