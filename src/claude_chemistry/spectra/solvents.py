"""Deuterated-solvent residual peaks and the Fulmer 2010 trace-impurity table.

Residual (deuterated-solvent) reference values are the standard IUPAC/Fulmer referencing values and are
typed here deliberately (they are the definition we reference against). The trace-impurity shifts come from
``data/solvent_impurities.json``; see its ``provenance`` block and ``grading/README.md``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import cache
from importlib import resources
from typing import Any

# Canonical solvent keys used everywhere in SIdekick.
CANONICAL_SOLVENTS = (
    "CDCl3",
    "DMSO-d6",
    "CD3OD",
    "CD3CN",
    "C6D6",
    "D2O",
    "acetone-d6",
    "CD2Cl2",
    "THF-d8",
    "toluene-d8",
    "C6D5Cl",
    "TFE-d3",
    "DMF-d7",
)

_ALIASES: dict[str, str] = {
    "cdcl3": "CDCl3",
    "chloroformd": "CDCl3",
    "chloroformd1": "CDCl3",
    "chcl3d": "CDCl3",
    "deuterochloroform": "CDCl3",
    "dmso": "DMSO-d6",
    "dmsod6": "DMSO-d6",
    "cd32so": "DMSO-d6",
    "dimethylsulfoxided6": "DMSO-d6",
    "dimethylsulphoxided6": "DMSO-d6",
    "dmsod": "DMSO-d6",
    "meod": "CD3OD",
    "cd3od": "CD3OD",
    "methanold4": "CD3OD",
    "methanold": "CD3OD",
    "meodd4": "CD3OD",
    "cd3cn": "CD3CN",
    "acetonitriled3": "CD3CN",
    "acetonitriled": "CD3CN",
    "mecnd3": "CD3CN",
    "c6d6": "C6D6",
    "benzened6": "C6D6",
    "benzened": "C6D6",
    "d2o": "D2O",
    "water": "D2O",
    "deuteriumoxide": "D2O",
    "h2od2o": "D2O",
    "acetoned6": "acetone-d6",
    "acetone": "acetone-d6",
    "cd32co": "acetone-d6",
    "acetoned": "acetone-d6",
    "cd2cl2": "CD2Cl2",
    "dichloromethaned2": "CD2Cl2",
    "methylenechlorided2": "CD2Cl2",
    "thfd8": "THF-d8",
    "thf": "THF-d8",
    "tetrahydrofurand8": "THF-d8",
    "toluened8": "toluene-d8",
    "toluene": "toluene-d8",
    "tol": "toluene-d8",
    "c6d5cl": "C6D5Cl",
    "chlorobenzened5": "C6D5Cl",
    "tfed3": "TFE-d3",
    "trifluoroethanold3": "TFE-d3",
    "dmf": "DMF-d7",
    "dmfd7": "DMF-d7",
    "dimethylformamided7": "DMF-d7",
}


class UnknownSolventError(ValueError):
    """Raised when an instrument solvent string cannot be mapped to a canonical solvent."""


def normalize_solvent(s: str) -> str:
    """Map an instrument/MNova solvent string (``CHLOROFORM-D``, ``DMSO``, ``MeOD``, …) to a canonical key.

    Raises ``UnknownSolventError`` for anything not in the alias table: never guesses.
    """
    if s in CANONICAL_SOLVENTS:
        return s
    key = re.sub(r"[^a-z0-9]", "", s.strip().lower())
    # "d6" may be written with subscripts; already stripped. Common trailing junk: "(dmso-d6)".
    if key in _ALIASES:
        return _ALIASES[key]
    raise UnknownSolventError(f"unknown NMR solvent {s!r}; add it to sidekick.grading.solvents._ALIASES")


@dataclass(frozen=True)
class ResidualPeak:
    shift: float
    mult: str  # multiplicity of the residual signal (from 2H coupling)
    j_cd_hz: float  # 2H coupling constant producing the multiplet (0 for singlets)
    satellite_j_hz: float | None = None  # one-bond 13C–1H coupling, for 13C-satellite assignment in 1H


@dataclass(frozen=True)
class SolventInfo:
    residual_1h: tuple[ResidualPeak, ...]
    residual_13c: tuple[ResidualPeak, ...]
    self_impurity: str | None  # name of the protio solvent in the impurity table (excluded from matching)


# Residual peaks (Fulmer 2010 Table 1 / IUPAC referencing). The first 1H/13C entry is the referencing peak.
SOLVENTS: dict[str, SolventInfo] = {
    "CDCl3": SolventInfo((ResidualPeak(7.26, "s", 0.0, 209.0),), (ResidualPeak(77.16, "t", 32.0),), "chloroform"),
    "DMSO-d6": SolventInfo(
        (ResidualPeak(2.50, "quint", 1.9, 138.0),), (ResidualPeak(39.52, "sept", 21.0),), "dimethyl sulfoxide"
    ),
    "CD3OD": SolventInfo((ResidualPeak(3.31, "quint", 1.7, 140.0),), (ResidualPeak(49.00, "sept", 21.4),), "methanol"),
    "CD3CN": SolventInfo(
        (ResidualPeak(1.94, "quint", 2.5, 136.0),),
        (ResidualPeak(1.32, "sept", 21.0), ResidualPeak(118.26, "s", 0.0)),
        "acetonitrile",
    ),
    "C6D6": SolventInfo((ResidualPeak(7.16, "s", 0.0, 159.0),), (ResidualPeak(128.06, "t", 24.0),), "benzene"),
    "D2O": SolventInfo((ResidualPeak(4.79, "s", 0.0),), (), None),
    "acetone-d6": SolventInfo(
        (ResidualPeak(2.05, "quint", 2.2, 126.0),),
        (ResidualPeak(29.84, "sept", 19.4), ResidualPeak(206.26, "s", 0.9)),
        "acetone",
    ),
    "CD2Cl2": SolventInfo(
        (ResidualPeak(5.32, "t", 1.1, 178.0),), (ResidualPeak(53.84, "quint", 27.0),), "dichloromethane"
    ),
    "THF-d8": SolventInfo(
        (ResidualPeak(3.58, "s", 0.0, 145.0), ResidualPeak(1.72, "s", 0.0, 132.0)),
        (ResidualPeak(67.21, "quint", 22.0), ResidualPeak(25.31, "quint", 20.0)),
        "tetrahydrofuran",
    ),
    "toluene-d8": SolventInfo(
        (
            ResidualPeak(2.08, "quint", 2.3, 126.0),
            ResidualPeak(7.09, "s", 0.0),
            ResidualPeak(7.01, "s", 0.0),
            ResidualPeak(6.97, "s", 0.0),
        ),
        (
            ResidualPeak(20.43, "sept", 19.0),
            ResidualPeak(137.48, "s", 0.0),
            ResidualPeak(128.87, "t", 24.0),
            ResidualPeak(127.96, "t", 24.0),
            ResidualPeak(125.13, "t", 24.0),
        ),
        "toluene",
    ),
    # DMF-d7: not in Fulmer 2010 (no trace-impurity table → residual solvents not claimed); residual values from the
    # Cambridge Isotope Laboratories NMR solvent data chart.
    "DMF-d7": SolventInfo(
        (ResidualPeak(8.03, "s", 0.0), ResidualPeak(2.92, "quint", 2.0), ResidualPeak(2.75, "quint", 2.0)),
        (ResidualPeak(163.15, "t", 30.0), ResidualPeak(34.89, "sept", 21.0), ResidualPeak(29.76, "sept", 21.0)),
        None,
    ),
}

# Impurity-table entries that are handled by dedicated metrics rather than as residual solvents.
WATER = "water"
GREASE = ("H grease", "hexane", "pentane")  # indistinguishable at 0.86/1.26; reported together as grease
SILICONE = "silicone grease"
# Residual organic solvents claimed by default (synthesis/workup/chromatography solvents). Other table entries
# (diglyme, HMPA, crown ethers, heterocycles, …) are available but must be opted into via Thresholds.solvent_names.
ROUTINE_SOLVENTS = (
    "ethyl acetate",
    "dichloromethane",
    "diethyl ether",
    "acetone",
    "methanol",
    "ethanol",
    "2-propanol",
    "tetrahydrofuran",
    "toluene",
    "benzene",
    "dimethylformamide",
    "dimethyl sulfoxide",
    "acetonitrile",
    "chloroform",
    "triethylamine",
    "acetic acid",
    "1,4-dioxane",
    "tert-butyl alcohol",
    "pyridine",
    "cyclohexane",
    "1,2-dichloroethane",
)
# Gases and exotic entries we never claim from a routine spectrum.
_NEVER_CLAIM = {
    "hydrogen",
    "methane",
    "ethane",
    "ethylene",
    "propane",
    "propylene",
    "carbon dioxide",
    "carbon disulfide",
    "carbon tetrachloride",
    "hexamethylbenzene",
}


@dataclass(frozen=True)
class ImpurityPeak:
    shift: float
    n_h: float | None
    mult: str | None
    lo: float | None = None  # explicit range (H grease 0.84–0.87)
    hi: float | None = None


@cache
def _table() -> dict[str, Any]:
    text = resources.files("claude_chemistry.spectra").joinpath("data/solvent_impurities.json").read_text("utf-8")
    data: dict[str, Any] = json.loads(text)
    return data


def provenance() -> dict[str, str]:
    """Source citation of the solvent/impurity table (Fulmer et al. 2010)."""
    p: dict[str, str] = _table()["provenance"]
    return p


def impurities(solvent: str, nucleus: str) -> dict[str, tuple[ImpurityPeak, ...]]:
    """All trace-impurity entries for a canonical solvent and nucleus ("1H" or "13C")."""
    if solvent not in _table()["solvents"]:
        raise UnknownSolventError(f"no impurity table for solvent {solvent!r}")
    if nucleus not in ("1H", "13C"):
        raise ValueError(f"impurity table only covers 1H/13C, not {nucleus!r}")
    raw: dict[str, list[dict[str, Any]]] = _table()["solvents"][solvent][nucleus]
    out: dict[str, tuple[ImpurityPeak, ...]] = {}
    for name, peaks in raw.items():
        out[name] = tuple(
            ImpurityPeak(
                float(p["shift"]),
                (float(p["nH"]) if p.get("nH") is not None else None),
                p.get("mult"),
                p.get("from"),
                p.get("to"),
            )
            for p in peaks
        )
    return out


def claimable_solvents(solvent: str, nucleus: str) -> dict[str, tuple[ImpurityPeak, ...]]:
    """Impurity entries that may be claimed as residual organic solvents (excludes water, grease, the protio
    solvent itself and gases)."""
    info = SOLVENTS.get(solvent)
    excl = {WATER, SILICONE, *GREASE, *_NEVER_CLAIM}
    if info is not None and info.self_impurity:
        excl.add(info.self_impurity)
    return {k: v for k, v in impurities(solvent, nucleus).items() if k not in excl}


def water_shift(solvent: str) -> float | None:
    """1H shift of water (HOD/H2O) in the solvent, from the table."""
    w = impurities(solvent, "1H").get(WATER)
    return w[0].shift if w else None
