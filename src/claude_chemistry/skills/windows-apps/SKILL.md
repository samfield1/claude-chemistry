---
name: windows-apps
description: Locations of Samuel's Windows desktop science apps (ChemDraw, MestReNova/Mnova, Maestro, PyMOL, ChimeraX, VMD, Avogadro, CYLview, IQmol, Office, Zotero) and how to open files in them from WSL. Load when asked to "open in ChemDraw/Mnova/PyMOL/…", when handing off a .cdxml/.cdx/.mnova/.mae/.pdb/.pptx file for the user to view or edit, or when deciding which file format to generate for a desktop app.
---

# Windows desktop apps (from WSL)

This box is Debian WSL2; the GUI apps live on the Windows side (`/mnt/c`). They are launched
from bash directly (WSL interop) with a **Windows path** argument (`wslpath -w`). Windows user: `SMansfield`.

## Launch
```bash
.claude/skills/windows-apps/winapp.sh chemdraw data/foo.cdxml   # any key from the table below
```
The helper converts paths, detaches the process, and checks `tasklist.exe`. It only confirms the
process is running; Claude cannot see the screen. Ask the user to report load errors or rendering issues.
Raw equivalent: `"/mnt/c/.../ChemDraw.exe" "$(wslpath -w file)" &`.

## Inventory (verified 2026-10-29)
| key | app | path (under `/mnt/c/`) | notes |
|---|---|---|---|
| chemdraw | ChemDraw 25.5 (Revvity Signals) | `Program Files/RevvitySignalsSoftware/ChemDrawApplications_x64/ChemDraw.exe` | opens .cdxml/.cdx/.mol/.sdf. No Chem3D installed. `cscalc.exe` in the same dir. ChemDraw Collections is at `Users/SMansfield/AppData/Local/Programs/chemdrawcollections/` |
| mnova | MestReNova (Mestrelab) | `Program Files/Mestrelab Research S.L/MestReNova/MestReNova.exe` | NMR/LCMS; opens Bruker/Varian FID dirs, .mnova. Ships NMRPredict tools |
| maestro | Schrödinger 2026-1 Maestro | `Program Files/Schrodinger2026-1/maestro.exe` | Suite CLI (glide, fep_plus, confgenx, …) in same dir; garibaldi also has a schrodinger module |
| pymol | PyMOL | `ProgramData/pymol/PyMOLWin.exe` | |
| chimerax | UCSF ChimeraX 1.11.1 | `Program Files/ChimeraX 1.11.1/bin/ChimeraX.exe` | `ChimeraX-console.exe` for scripted/nogui |
| chimera | UCSF Chimera 1.19 | `Program Files/Chimera 1.19/bin/chimera.exe` | |
| vmd | VMD 2 | `Program Files/University of Illinois/VMD2/vmd.exe` | |
| avogadro2 | Avogadro 2 | `Program Files/Avogadro2/bin/avogadro2.exe` | Windows `obabel.exe` bundled alongside |
| avogadro | Avogadro 1 | `Program Files (x86)/Avogadro/bin/avogadro.exe` | |
| cylview | CYLview | `Program Files (x86)/CYLview/CYLview.exe` | publication 3D renders of xyz |
| iqmol | IQmol 3.1.5 | `Program Files (x86)/IQmol-3.1.5/bin/IQmol.exe` | |
| powerpoint / word / excel | Microsoft Office 16 | `Program Files/Microsoft Office/root/Office16/{POWERPNT,WINWORD,EXCEL}.EXE` | |
| zotero | Zotero | `Program Files/Zotero/zotero.exe` | |

Not found on Windows: TopSpin, Gaussian/GaussView, Origin, Chem3D.

## Generating files for ChemDraw
- **House style (per user, 2026-10-31): always use the lab style sheets.** Use `Seiple Lab.cds` for general work
  and `Seiple Lab Bold.cds` for slides and presentations. Both also hold the lab's preferred colors. They live in
  `ProgramData/RevvitySignalsSoftware/ChemDrawApplications/ChemDraw/ChemDraw Items/` and are binary CDX.
  Take bond length, fonts, line widths and the color table from these files, not from ACS 1996. For generated
  CDXML, also tell the user to apply the style in ChemDraw (File > Apply Document Settings from).
- Decoded values (verified 2026-10-31). `Seiple Lab`: BondLength 14.4, LineWidth 0.6, BoldWidth 2,
  HashSpacing 2.5, MarginWidth 1.6, BondSpacing 18, labels Arial 10 face 96, captions Arial 10 plain.
  `Seiple Lab Bold` is the same except LineWidth 1.152, bold labels (face 97) and bold captions (face 1).
  Color table, indexed from 2 in CDXML: white, black, ff0000, ffff00, 00ff00, 00ffff, 0000ff, ff00ff,
  999999, 3366cc, ff6600, cc9900, cc0000, 990099, 009999, 009900.
  `scripts/abz_macrocyclization_cdxml.py` implements the general style and is the better template.
- **Methyls (per user, 2026-10-31): always label a methyl "Me".** Never draw a methyl as a bare line end. This
  covers OMe, NMe, CO2Me, SMe and C-methyls (e.g. Ala side chains). In CDXML the Me is the carbon node with a
  "Me" text label, not a bare `<n/>`. This is not yet in the template, so check the output in ChemDraw.
  `Chem.MolsFromCDXMLFile` may not read "Me" labels, so do the round-trip check before relabelling.
- Write **CDXML** (XML). ChemDraw saves .cdx/.pptx-pasteable from there. Template: `scripts/trienomycin_cdxml.py`
  uses ACS Document 1996 style (BondLength 14.4, Arial 10 bold labels, LineWidth 0.6, BoldWidth 2), wedges
  `Display="WedgeBegin"`/`"WedgedHashBegin"`, and round-trips through `Chem.MolsFromCDXMLFile` to check stereo.
- Heteroatom label text offsets are approximate. Ctrl+Shift+K (Clean Up Structure) in ChemDraw fixes them.

## Maintenance
If an app moves or upgrades (Schrödinger and ChimeraX paths carry version numbers), update both the table
and `winapp.sh`. Re-scan with: `find "/mnt/c/Program Files" "/mnt/c/Program Files (x86)" -maxdepth 4 -iname '<name>*.exe'`.

## Rendering CDXML headlessly through ChemDraw (verified 2026-11-05)
- `scripts/cdxml_render.sh file.cdxml [out.png]` opens the file in ChemDraw via COM (`ChemDraw_x64.Application`,
  `Documents.Open` + `SaveAs .png`) and writes a white-background PNG, so Claude can SEE what ChemDraw draws.
  ChemDraw cannot open `\\wsl.localhost\...` paths (Open returns null), so the script stages files in
  `%TEMP%\claude_cd`. It is flock-serialised, so parallel agents queue safely.
- CDXML facts learned the hard way:
  - Colour indices: 0 = black (foreground), 1 = white, and colortable entries start at index 2. `color="1"` is invisible.
  - Z order decides stacking. Give boxes and shapes low Z and text high Z, or filled boxes hide the text.
  - Arc arrows (`<arrow ... AngularSize Center3D MajorAxisEnd3D MinorAxisEnd3D>`) are anchored at Head3D. The sweep
    runs back from the head by AngularSize; positive values decrease the screen angle (y down). Tail3D is ignored.
  - `<curve CurvePoints="h P0 c1 c2 P1 c1 c2 P2 ... h">`: a leading/trailing handle plus cubic segments.
    `Closed="yes" FillType="Solid"` gives a filled shape.
  - N with H underneath: `<n Element="7" NumHydrogens="1" LabelAlignment="Below">` with text "NH". (LabelDisplay does not work.)
  - Raster images: `<embeddedobject BoundingBox="x0 y0 x1 y1" PNG="<hex of PNG bytes>"/>`. Hex works; base64 does not.
  - Abbreviations (AcO, OTBS, SnBu3): `<n NodeType="Fragment">` containing an inner `<fragment>` with an
    `ExternalConnectionPoint` node, plus the label `<t>`. This keeps the chemistry real.
- PDF figure → CDXML: `scripts/pdf2cdxml.py` converts vector ChemDraw figures in PDFs with exact geometry. For ACS
  main-text figures where fonts are outlined, it uses `scripts/pdfglyphs.py` glyph clusters, which are labelled once
  by eye. Raster schemes are built with `scripts/scheme_kit.py` plus a structure library from `scripts/cdxml_library.py`.
  Worked example: `data/ja6c11562/` (Iwabuchi JACS 2026 + SI).
