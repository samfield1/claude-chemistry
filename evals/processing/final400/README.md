# Held-out raw-1H processing set ("final400")

Raw 1D 1H FIDs of general organic compounds, each with a reference to score a processed peak
table against. It is built to be disjoint from the 40 dev/test spectra in `../split.json`, by
id and by compound (InChIKey-14).

**Result: 384 spectra (target 400): 318 BMRB + 66 nmrXiv.** The limit is reference data, not
raw data. nmrXiv holds about 1,400 public 1H FIDs with structures, but only a small minority come
with anything to score against. On 2026-12-12 Samuel lifted the original 25 % cap on BMRB so the
set could grow with BMRB drugs, natural products and other general organics. The non-metabolite
filter (select.py docstring) still applies, and now covers nmrXiv as well. The 40 dev/test ids,
and their compounds, stay excluded.

## Layout

```
select.py      candidates -> download -> qc -> pick   (rules in its docstring)
harvest.py     nmrXiv list/project metadata -> cache/
truth.py       the reference parsers and the common truth format
common.py      HTTP (incl. HTTP-Range zip reader), solvent names, RDKit complexity metrics
spotcheck.py   FT + autophase a random sample, truth shifts overlaid -> spotcheck/*.png
stats.py       the tables below
manifest.json  one row per spectrum
data/<id>/1H/{fid,acqus,acqu,pulseprogram}   raw Bruker experiment (same layout as ../data)
data/<id>/pdata-1/procs     operator's processing parameters, when deposited (keep hidden)
data/<id>/structure.{smi,mol}, truth.json, source.json (nmrXiv: archive + member path)
data/<id>/<bmse>.str/.sdf   BMRB entries: the NMR-STAR file as well
cache/                      harvested metadata, SI texts, QC results, rejects (not needed to score)
```


## Where reference data exist (the critical question)

| source | raw 1H FIDs with a structure | usable reference | kind |
|---|---|---|---|
| nmrXiv (2,289 public samples, 1,456 with 1D 1H, 1,380 with a SMILES) | ~1,380 | 155 candidates after the non-metabolite filter | see below |
| BMRB metabolomics bmse000xxx-001xxx (non-fragment, >= 300 MHz, one solvent) | 419 after the non-metabolite filter | all | per-atom assigned shifts (NMR-STAR) |
| nmrshiftdb2 (58k records; 102 with a raw 1H file and an assigned 1H spectrum) | 102 | all | per-atom assigned shifts |

What nmrXiv itself offers, checked rather than assumed:

* **Peak lists / assignments in the metadata: essentially none.** The API exposes per-sample NMRium
  state (`/api/v1/samples/{id}/nmriumInfo`). In a sample of 70 1H samples, 1 had ranges at all,
  and those were auto-picked (TMS singlets), with no atom assignments. The assignment-validation
  endpoint returns "No Quickcheck has been run" for the samples tried. Harvesting all 1,380 was
  stopped at 70 because the endpoint takes 5-10 s per call and the yield was nil.
* **NMReDATA files: rare.** One project (P62) names NMReDATA in a sample title; not pursued.
* **Paper SI lines: the main route, and thinner than hoped.** Only ~25 of 187 projects cite a
  paper. ACS, Wiley and ChemRxiv SI downloads are behind Cloudflare (HTTP 403 / challenge), so
  only open-access papers whose SI Europe PMC serves were usable: P164 (jerangolid total synthesis,
  Chem. Eur. J. 2026, 36 samples), P127 (cytochalasan C21 derivatives, ChemBioChem 2025), P60, P113.
  P105 (138 sulfonamides, MDPI) looked like the biggest win, but its SI has no 1H data lines at all,
  only HRMS. P60's SI lines omit nH for several signals and its sample names do not map to
  compound numbers; P113 reports peptide-style tables. Both were left out.
* **Paper tables:** P171 ("NMR Chemical Shifts of Common Flavonoids", Planta Med, open access)
  tabulates 1H shifts per position per solvent in Table 1 of the JATS XML. Aglycones are complete;
  glycosides list only the anomeric sugar proton, so they fail the coverage rule and are dropped.
* **Same compound elsewhere:** nmrXiv molecules matched by InChIKey-14 to an experimental assigned
  1H spectrum of the same compound in the same solvent in nmrshiftdb2 or BMRB (201 candidates
  before the solvent check). This is the largest nmrXiv truth pool, and the weakest: the reference
  is a different measurement (see caveats).
* **nmrshiftdb2 raw data could not be fetched.** The 102 records with raw 1H data link to
  `www.nmrshiftdb.org/download/NmrshiftdbServlet/...`; that servlet, and every variant tried on
  nmrshiftdb.nmr.uni-koeln.de, returns 404 today. nmrXiv mirrors a few nmrshiftdb2 deposits
  (projects P10, P126, P129, P133, P135-P142); for those the reference is `assigned_atoms`, since it
  is the same deposit.

### Truth types in truth.json

All references are written in one format (`truth.py` docstring): a list of signals
`{shift | range, mult, J, nH, atoms}` plus `type`, `ref`, `solvent`, `complete`, `n_H_truth`,
`n_H_structure`.

* `assigned_atoms` - per-atom shifts measured on this sample (BMRB entry; nmrshiftdb2 mirror).
  nH per row follows score.truth(): an H atom with k candidate rows gets 1/k on each.
* `assigned_same_cmpd` - per-atom shifts of the same compound, same solvent, another measurement.
* `si_line` - parsed from the SI with `truth.parse_si_line`; mult and J kept, ranges kept as
  ranges. The compound is the last "label (12.3 mg" yield statement before the line; a line is
  used only if its solvent matches the acquisition solvent, its nH total is 85-125 % of the
  structure's non-exchangeable H, and it is the only such line for that label (E/Z or epimer
  pairs with one label are dropped).
* `table` - P171 Table 1 rows; OH rows kept (nH 1); OMe in the last column counted as 3 H.

### Scorer adapter (describe only; score.py is untouched)

score.py's `truth(cid)` reads `data/<cid>/<cid>.str` and returns `[(shift, weight)]`. For this
set, a drop-in replacement reads `final400/data/<cid>/truth.json`:

```python
def truth(cid):
    t = json.loads((FINAL / "data" / cid / "truth.json").read_text())
    out = []
    for s in t["signals"]:
        if s["shift"] is not None:
            out.append((s["shift"], s["nH"]))
        else:  # SI range "3.50-3.41 (m, 2H)": spread nH over the range so a region that covers
            lo, hi = s["range"]  # any part of it gets the overlapping share
            k = max(2, int(round((hi - lo) / 0.01)) + 1)
            out += [(lo + i * (hi - lo) / (k - 1), s["nH"] / k) for i in range(k)]
    return out
```

and `main()` takes the solvent from manifest.json instead of split.json. Two further changes are
worth making when scoring non-`assigned_atoms` types: (1) `found` should count exchangeable H
only if the truth lists them (it already does, since truth only lists what was reported);
(2) for `assigned_same_cmpd` widen SLACK from 0.02 to ~0.05 ppm, or report those spectra
separately, because the reference is a different sample and the "ref" metric then mixes
referencing error with sample drift. The manifest carries `truth_type` so every metric can be
split by it.


## Counts

Generated by `stats.py`. "Pool" is every candidate with a structure and a possible reference;
"rejected" reasons are the first rule each one failed. Eligible spectra that were not picked lost
out to the diversity caps.

picked 384

**Source**

| | n | % |
|---|---|---|
| BMRB | 318 | 83 |
| nmrXiv | 66 | 17 |

**Solvent**

| | n | % |
|---|---|---|
| CDCl3 | 186 | 48 |
| DMSO-d6 | 95 | 25 |
| D2O | 65 | 17 |
| CD3OD | 38 | 10 |

**Truth type**

| | n | % |
|---|---|---|
| assigned_atoms | 324 | 84 |
| assigned_same_cmpd | 33 | 9 |
| si_line | 15 | 4 |
| table | 12 | 3 |

**Complexity bin**

| | n | % |
|---|---|---|
| easy | 214 | 56 |
| medium | 105 | 27 |
| hard | 65 | 17 |

**Project / origin**

| | n | % |
|---|---|---|
| BMRB | 318 | 83 |
| P42 | 14 | 4 |
| P164 | 12 | 3 |
| P171 | 12 | 3 |
| P168 | 4 | 1 |
| P127 | 3 | 1 |
| P129 | 3 | 1 |
| P78 | 3 | 1 |
| P28 | 1 | 0 |
| P39 | 1 | 0 |
| P36 | 1 | 0 |
| P54 | 1 | 0 |
| P49 | 1 | 0 |
| P126 | 1 | 0 |
| P26 | 1 | 0 |
| P46 | 1 | 0 |
| P138 | 1 | 0 |
| P140 | 1 | 0 |
| P62 | 1 | 0 |
| P9 | 1 | 0 |
| P72 | 1 | 0 |
| P74 | 1 | 0 |
| P80 | 1 | 0 |

**Truth complete (>= 90 % of non-exchangeable H)**

| | n | % |
|---|---|---|
| True | 377 | 98 |
| False | 7 | 2 |

**Solvent x truth type**

| solvent | assigned_atoms | assigned_same_cmpd | si_line | table |
|---|---|---|---|---|
| CD3OD | 27 | 0 | 5 | 6 |
| CDCl3 | 148 | 28 | 10 | 0 |
| D2O | 64 | 1 | 0 | 0 |
| DMSO-d6 | 85 | 4 | 0 | 6 |

heavy atoms: min 10 median 17 max 65; stereocentres: median 1, >=1 in 196; field MHz: {400: 50, 500: 293, 600: 27, 700: 7, 300: 4, 800: 3}
clusters 207, generic scaffolds 96

eligible 495; eligible but not picked (caps/diversity): {'BMRB': 69, 'P171': 37, 'other nmrXiv': 5}

pool: 574 ({'BMRB': 419, 'nmrXiv': 155})

**Rejected from the pool (reason)**

| | n | % |
|---|---|---|
| no truth in the acquisition solvent | 45 | 8 |
| not downloaded (no plain 1D 1H fid / not in BMRB over-sample) | 21 | 4 |
| weak: 20th-tallest peak S/N < 20 | 6 | 1 |
| truth covers < 70 % of non-exchangeable H | 4 | 1 |
| nmrglue could not read | 2 | 0 |
| sweep width does not cover every reference shift | 1 | 0 |

**Download outcomes**

| | n | % |
|---|---|---|
| ok | 616 | 96 |
| no plain 1D 1H fid in archive | 15 | 2 |
| no plain 1D 1H fid | 9 | 1 |
| cached | 2 | 0 |


Flags in manifest.json: `presat` 287 (all BMRB); `narrow_sweep` 16; `acqus_solvent_mismatch` 60
(all BMRB, see caveat 3); `truth_complete: false` 7.

## Spot-check

`select.py qc` reads every downloaded FID with nmrglue (remove digital filter, 0.3 Hz EM, zero
fill to 64k, FT, magnitude) and records S/N of the tallest and 20th-tallest peak. `spotcheck.py`
phases (ACME) a random dozen and overlays the reference shifts (`spotcheck/*.png`). I looked at
three random dozens over the build (seeds 7, 11 and 23; the PNGs on disk are seed 23). All were
clean, plausibly phased spectra. Their multiplets sit at the reference shifts up to the constant
offset of an uncalibrated axis (0.05-0.15 ppm).

One problem turned up and was fixed: nmrXiv sugars and glycosides were getting through, so the
non-metabolite filter now applies to nmrXiv too. The spot-check also exposed caveat 3.

## Caveats and things that need a decision

1. **384, not 400.** Another 111 eligible spectra exist, and every one was held back on purpose:
   * 69 BMRB, stopped by the per-cluster cap (at most 4 per Butina cluster per solvent, i.e.
     near-duplicates of what is already in);
   * 37 P171 flavonoids, over the 12-per-project cap (one scaffold, often the same compound in
     three solvents);
   * 5 other nmrXiv.

   34 more are eligible in solvents outside the brief (acetone-d6 15, EtOD 19). Any of these
   would close the 16-spectrum gap: a cluster cap of 5, about 16 more flavonoids, or allowing
   acetone-d6. No candidates are left to download: the remaining 21 BMRB have no plain 1D 1H fid.
2. **Solvent mix**: CDCl3 48 / DMSO-d6 25 / D2O 17 / CD3OD 10 %. CDCl3 runs over 40 % because it
   absorbed the shortfall elsewhere; D2O is held at a 25 % ceiling but only 65 qualified after the
   metabolite filter. There is no CD3CN with a reference in any source.
3. **acqus SOLVENT is wrong in 60 BMRB spectra.** Older BMRB entries leave SOLVENT at the D2O
   default, and so do 10 of the 40 dev/test spectra. I checked by eye: the spectra show CHCl3 at
   7.26 or DMSO at 2.50/3.33, matching BMRB's deposited sample solvent, which is what the manifest
   uses. **The agent's task prompt must state the solvent from manifest.json.** Otherwise an agent
   that trusts acqus will reference 60 spectra against the wrong residual peak. `acqus_solvent` and
   `acqus_solvent_mismatch` are in the manifest.
4. **Complexity skews easy**: easy 56 / medium 27 / hard 17 % (target 20/45/35). BMRB's general
   organics are mostly small aromatics, and the eligible pool has only ~65 hard spectra
   (bin rules in select.py). Score by bin rather than pooled.
5. **Presaturation** (zgpr/zgcppr) in 287 BMRB spectra, flagged as approved. Excitation sculpting,
   NOESY-presat, CPMG and WET are rejected.
6. **Narrowed sweeps** (< 9 ppm) in 16, flagged. Each covers every reference shift with 0.1 ppm to
   spare, but solvent signals outside the window can fold in.
7. **`assigned_same_cmpd` (33) is a different measurement**: same compound and solvent, separate
   sample. Score it as its own group (approved), or with a wider slack.
8. **`si_line` (15) and `table` (12)** are author-reported, not per-atom. SI ranges stay ranges,
   the J values are as printed, and pypdf text extraction can garble a line. Lines were kept only
   when their nH total matched the structure (85-125 %).
9. **Borderline "metabolite" cases remain.** The filter works by structural class, so some
   biogenic amines and vitamins pass: 3-methoxytyramine, pyridoxamine, hydroxycinnamyl alcohols.
   Prune by name if they matter.
10. **Headers**: Latin-1 acqus files were transcoded to UTF-8 so nmrglue can read them (marker
    file `1H/TRANSCODED_HEADER_LATIN1_TO_UTF8`). FIDs are untouched. `pdata-1/procs` stays hidden
    from the agent.
11. **Running scripts here**: this folder's `select.py` shadows the stdlib `select` module, so
    select.py and spotcheck.py drop their own directory from sys.path first. Any new script in
    this folder must do the same.
12. Unpicked downloads were moved to `cache/unpicked_data/`, not deleted. Move them back into
    `data/` before re-running `pick`.

## Reproduce

```
uv run python evals/processing/final400/harvest.py samples && ... harvest.py projects
# BMRB tag dumps, nmrshiftdb2withsignals.sd and SI/paper files: see select.py docstring
uv run python evals/processing/final400/select.py candidates
uv run python evals/processing/final400/select.py download   # 4 threads, resumable
uv run python evals/processing/final400/select.py qc
uv run python evals/processing/final400/select.py pick       # writes manifest.json, truth.json
uv run python evals/processing/final400/stats.py
```
