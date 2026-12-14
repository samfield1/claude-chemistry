#!/usr/bin/env bash
# Open a file (or nothing) in a Windows desktop app from WSL.  usage: winapp.sh <app> [file ...]
set -euo pipefail
P="/mnt/c/Program Files"; X="/mnt/c/Program Files (x86)"
declare -A APP=(
  [chemdraw]="$P/RevvitySignalsSoftware/ChemDrawApplications_x64/ChemDraw.exe"
  [mnova]="$P/Mestrelab Research S.L/MestReNova/MestReNova.exe"
  [maestro]="$P/Schrodinger2026-1/maestro.exe"
  [pymol]="/mnt/c/ProgramData/pymol/PyMOLWin.exe"
  [chimerax]="$P/ChimeraX 1.11.1/bin/ChimeraX.exe"
  [chimera]="$P/Chimera 1.19/bin/chimera.exe"
  [vmd]="$P/University of Illinois/VMD2/vmd.exe"
  [avogadro2]="$P/Avogadro2/bin/avogadro2.exe"
  [avogadro]="$X/Avogadro/bin/avogadro.exe"
  [cylview]="$X/CYLview/CYLview.exe"
  [iqmol]="$X/IQmol-3.1.5/bin/IQmol.exe"
  [powerpoint]="$P/Microsoft Office/root/Office16/POWERPNT.EXE"
  [word]="$P/Microsoft Office/root/Office16/WINWORD.EXE"
  [excel]="$P/Microsoft Office/root/Office16/EXCEL.EXE"
  [zotero]="$P/Zotero/zotero.exe"
)
[[ $# -ge 1 && -n "${APP[$1]:-}" ]] || { echo "usage: $0 {$(echo "${!APP[@]}" | tr ' ' '|')} [file ...]" >&2; exit 2; }
exe="${APP[$1]}"; shift
[[ -x "$exe" ]] || { echo "not found: $exe" >&2; exit 1; }
args=(); for f in "$@"; do args+=("$(wslpath -w "$(realpath "$f")")"); done
nohup "$exe" "${args[@]}" >/dev/null 2>&1 &
sleep 3; tasklist.exe 2>/dev/null | grep -i "$(basename "$exe")" || echo "warning: $(basename "$exe") not in tasklist yet" >&2
