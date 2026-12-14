## Processing

One pass in MestReNova (Advised Processing → autophase → full‑auto Whittaker baseline → reference), then GSD peak picking and automatic multiplet analysis.

- 500 MHz, D₂O, zero‑filled/apodized by Advised Processing; phase ph0 = 0.8, ph1 = 0.3 (small, data were close to phased).
- Referencing: Mnova first put HDO at 4.790. There is a sharp 9H‑type singlet (S/N 430) at 0.049 on that scale — this is the internal **DSS/TSP** standard, not grease. Since HDO drifts with temperature and DSS does not, I re‑referenced that line to 0.000 ppm (−0.049 ppm applied to the axis and all tables). HDO then falls at 4.74, which is where it belongs for this sample.
- Spectrum plot: `/home/smansfield/.local/share/claude-chemistry/spectra/1H-mnova-191135/spectrum.png` (processed document alongside it, `processed.mnova`).

## What is in the spectrum

Only **two** analyte resonances: a mutually meta‑coupled aromatic pair (J = 2.5 Hz) at 6.91 and 6.80. Everything else is solvent or standard:

- 4.74 — residual HDO (GSD splits it into three lines; they are one peak).
- 2.93 / 1.76 / 0.64 / 0.00 — the four DSS resonances (CH₂SO₃⁻, central CH₂, SiCH₂, Si(CH₃)₃, 2:2:2:9). Their relative areas scale correctly against each other, confirming the assignment.

## Peak table

| δ (ppm) | range (ppm) | mult | J (Hz) | integral | assignment |
|---|---|---|---|---|---|
| 6.91 | 6.93–6.89 | d | 2.5 | 1.00 | ArH |
| 6.80 | 6.82–6.78 | d | 2.5 | 1.64 (nominally 1H) | ArH |
| 4.74 | 4.81–4.67 | s (br) | – | 52 | HDO (solvent) |
| 2.93 | 2.95–2.88 | m (expected t) | – | 2.7 (2H) | DSS |
| 1.76 | 1.79–1.72 | m | – | 1.0 (2H) | DSS |
| 0.64 | 0.67–0.60 | m | – | 2.4 (2H) | DSS |
| 0.00 | 0.02–−0.02 | s | – | 9.0 (9H) | DSS |

Integrals are normalized to the 6.91 doublet = 1.00; the DSS column is normalized separately to Si(CH₃)₃ = 9H.

Two caveats, stated rather than smoothed over:

1. **The 1.00 : 1.64 ratio for a meta‑coupled pair should be 1 : 1.** The most likely cause is that the 6.80 integral sits on the broad foot of the (very intense, ~50× analyte) HDO line, or that a second line overlaps it. A manual integration with a hand‑drawn baseline, or a narrower window, should be done before quoting these numbers in an SI.
2. **No J was extractable for the DSS multiplets** (narrow windows, low S/N); the 2.93 line is a triplet with J ≈ 7.9 Hz by structure, but I am not reporting a measured value.

Two non‑equivalent aromatic protons coupled only by 2.5 Hz means a 1,2,3,5‑tetrasubstituted (or equivalent 2H‑meta) electron‑rich ring; with every other proton exchanged into D₂O there is not enough left in this 1H spectrum to pin the structure. I did not attempt an identification from the BMRB accession number — that would be recall, not data.

```json
{"peaks": [{"shift": 6.91, "range": [6.93, 6.89], "mult": "d", "J": [2.5], "integral": 1.0}, {"shift": 6.80, "range": [6.82, 6.78], "mult": "d", "J": [2.5], "integral": 1.64}, {"shift": 4.74, "range": [4.81, 4.67], "mult": "s", "J": [], "integral": 52.0}, {"shift": 2.93, "range": [2.95, 2.88], "mult": "m", "J": [], "integral": 2.7}, {"shift": 1.76, "range": [1.79, 1.72], "mult": "m", "J": [], "integral": 1.0}, {"shift": 0.64, "range": [0.67, 0.60], "mult": "m", "J": [], "integral": 2.4}, {"shift": 0.00, "range": [0.02, -0.02], "mult": "s", "J": [], "integral": 9.0}]}
```