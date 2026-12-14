## Processed spectrum

`nmr_process` (MestReNova: Advised Processing → autophase ph0 −4.0/ph1 1.9 → full-auto Whittaker baseline → reference) on `./bmse000202/1H`:

- 1H, 499.84 MHz (BF1), D2O, 16 scans, `ZGCPPR` (water presaturation at the HDO line), acquired 2011‑01‑26, 9856 complex points.
- Referencing: there is a sharp singlet (S/N 99 000) at 0 ppm — DSS/TSP. Since HDO drifts with temperature, the axis is referenced to that line at 0.000 ppm. I reprocessed independently (digital-filter removal, 0.3 Hz EM, 128k zero-fill, FT, ACME autophase, polynomial baseline on signal-free regions) and got the same shifts to ±0.004 ppm, so the referencing and phase are not in question.

Plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190444/spectrum.png`
Mnova document: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-190444/processed.mnova`

**All compound intensity lies between 2.70 and 3.95 ppm.** Nothing above 3.95 (other than HDO, presaturated, so anything hiding at 4.6–4.9 ppm is lost) and nothing between 0.1 and 2.6 ppm: no CH3, no aromatic/olefinic H.

## What the region contains

Two components overlap, and this matters for the integrals:

- **Four sharp multiplets** (fitted linewidth 2.3 Hz FWHM) at 3.852, 3.151, 3.056, 2.935, with areas 1.00 : 1.10 : 0.90 : 0.99 — equal within the fit error.
- **Two broad humps** underneath, at 3.119 (w½ ≈ 52 Hz) and 2.848 (w½ ≈ 35 Hz). Mnova's automatic analysis also picks the 2.848 hump up (it labels it "s"), and its tails are what make the 3.09–3.19 window integrate high. Broad signals of this width in D2O mean a site in intermediate chemical exchange (protonation/conformational) or a second, aggregated species — not a normal small-molecule CH2.

Because of that overlap I report the table from a simultaneous Lorentzian fit of all lines plus the two broad components (rms residual 1.6% of peak height) rather than from raw window sums; raw window sums double-count the broad tails.

Spin-system evidence (verified, not assumed):
- 3.852 and 3.056: clean 1:2:1 triplets, J = 5.5 Hz both — a first-order A2X2 –CH2CH2– (Δν = 398 Hz).
- 3.151 / 2.935: five lines each, exact mirror images about their own centres, Δν = 107.7 Hz. A 4-spin simulation fits them as an AA′BB′ –CH2CH2– with Jvic = 11.0 and 5.0 Hz (apparent spacing 8.0 Hz), Jgem ≈ −11 Hz; line positions reproduced to ~1 Hz. Written as "m", not "t".

## Peak table

Integrals normalised to the 3.852 triplet = 2.00 H (i.e. assuming it is a CH2; no structure was supplied, so these are relative areas).

| δ (ppm) | range (ppm) | mult | J (Hz) | integral |
|---|---|---|---|---|
| 3.852 | 3.90–3.80 | t | 5.5 | 2.00 |
| 3.151 | 3.19–3.11 | m (AA′BB′ half) | 8.0 app. (11.0, 5.0; Jgem −11) | 2.21 |
| 3.119 | 3.30–2.95 | br s (w½ 52 Hz) | – | 3.3 |
| 3.056 | 3.09–3.00 | t | 5.5 | 1.79 |
| 2.935 | 2.98–2.90 | m (AA′BB′ half) | 8.0 app. (11.0, 5.0; Jgem −11) | 1.97 |
| 2.848 | 2.98–2.72 | br s (w½ 35 Hz) | – | 2.9 |

Not compound peaks, excluded above and from the JSON: DSS/TSP singlet at 0.000 (≈1.4 H on this scale, i.e. ~0.15 eq of the 9H trimethylsilyl), HDO at ~4.79 (presaturated). Residual weak sharp lines at 3.945, 3.204, 3.100 and 2.69–2.71 are each ≤0.05 H — impurities at the <1% level.

Caveats worth stating: the two broad integrals carry roughly ±25% uncertainty (Lorentzian wings versus the baseline, and they are the part of the spectrum most sensitive to the baseline algorithm — Mnova's Whittaker baseline absorbs some of them, which is why Mnova's relative numbers for 2.78–2.90 and 3.09–3.26 differ from mine). The four sharp integrals are good to ±5%. If the broad pair matters for your assignment, a variable-temperature or pH-adjusted re-run will tell you whether it sharpens (exchange) or not (aggregation/second species).

```json
{"peaks": [{"shift": 3.852, "range": [3.80, 3.90], "mult": "t", "J": [5.5], "integral": 2.0}, {"shift": 3.151, "range": [3.11, 3.19], "mult": "m", "J": [11.0, 5.0], "integral": 2.21}, {"shift": 3.119, "range": [2.95, 3.30], "mult": "br s", "J": [], "integral": 3.3}, {"shift": 3.056, "range": [3.00, 3.09], "mult": "t", "J": [5.5], "integral": 1.79}, {"shift": 2.935, "range": [2.90, 2.98], "mult": "m", "J": [11.0, 5.0], "integral": 1.97}, {"shift": 2.848, "range": [2.72, 2.98], "mult": "br s", "J": [], "integral": 2.9}]}
```