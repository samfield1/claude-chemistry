"""Shared helpers: polite HTTP, solvent names, RDKit complexity metrics, remote zip reading."""

from __future__ import annotations

import io
import time
import urllib.parse
import urllib.request
from pathlib import Path

from rdkit import Chem, RDLogger
from rdkit.Chem import rdMolDescriptors

RDLogger.DisableLog("rdApp.*")
HERE = Path(__file__).parent
CACHE = HERE / "cache"
DATA = HERE / "data"
UA = {"User-Agent": "nmr-benchmark-builder/0.1 (read-only)"}


def get(url: str, tries: int = 4, timeout: int = 120, headers: dict | None = None) -> bytes:
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={**UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(2 ** (k + 1))
    raise RuntimeError(url)


class HttpFile(io.RawIOBase):
    """Seekable read-only view of a remote file via HTTP Range, so zipfile can pull single
    members (one 1H experiment) out of a multi-GB nmrXiv archive without downloading it."""

    def __init__(self, url: str):
        u = urllib.parse.urlsplit(url)
        url = urllib.parse.urlunsplit(u._replace(path=urllib.parse.quote(urllib.parse.unquote(u.path))))
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method="HEAD", headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            self.size = int(r.headers["Content-Length"])
        self.nreq = 0

    def seekable(self) -> bool:
        return True

    def readable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.pos

    def seek(self, off: int, whence: int = 0) -> int:
        self.pos = {0: off, 1: self.pos + off, 2: self.size + off}[whence]
        return self.pos

    def read(self, n: int = -1) -> bytes:
        if n is None or n < 0:
            n = self.size - self.pos
        if n == 0 or self.pos >= self.size:
            return b""
        end = min(self.size, self.pos + n) - 1
        self.nreq += 1
        b = get(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
        self.pos += len(b)
        return b

    def readinto(self, buf) -> int:  # noqa: ANN001
        b = self.read(len(buf))
        buf[: len(b)] = b
        return len(b)


SOLVENTS = {  # lower-case substring -> canonical
    "cdcl3": "CDCl3", "chloroform": "CDCl3",
    "dmso": "DMSO-d6", "c2d6so": "DMSO-d6",
    "d2o": "D2O", "deuteriumoxide": "D2O", "h2o+d2o": "D2O", "h2o/d2o": "D2O",
    "cd3od": "CD3OD", "meod": "CD3OD", "methanol": "CD3OD",
    "cd3cn": "CD3CN", "acetonitrile": "CD3CN", "acn": "CD3CN",
    "acetone": "acetone-d6", "c6d6": "C6D6", "benzene": "C6D6", "pyr": "pyridine-d5",
    "cd2cl2": "CD2Cl2", "thf": "THF-d8", "ethanol": "EtOD",
}


def norm_solvent(s: str | None) -> str | None:
    if not s:
        return None
    t = s.lower().replace(" ", "").replace("-", "")
    if t in ("h2o", "water"):
        return "H2O"
    for k, v in SOLVENTS.items():
        if k.replace("-", "") in t:
            return v
    return None


def mol_from(smiles: str | None = None, molblock: str | None = None):  # noqa: ANN201
    m = Chem.MolFromMolBlock(molblock) if molblock else Chem.MolFromSmiles(smiles or "")
    return m


def complexity(m) -> dict:  # noqa: ANN001
    """Spectral-difficulty metrics for a 1H spectrum, from the structure alone.

    heavy      heavy atoms
    stereo     stereocentres (assigned or not)
    dia_ch2    sp3 CH2 groups in a molecule that has >=1 stereocentre, plus CH2 in rings
               bearing a stereocentre; each gives two inequivalent protons (approximation:
               topological symmetry cannot see diastereotopicity, so we use chirality)
    h_env      topologically distinct H environments (expected signal count, lower bound)
    aliph_env  distinct H environments on sp3 carbons (proxy for overlapping 0.5-4.5 ppm)
    arom_h     aromatic H count
    exch       exchangeable H (O-H, N-H, S-H)
    mixed      1 if both aromatic and sp3 C-H are present
    score      0.04*heavy + 0.5*min(stereo,6) + 0.3*min(dia_ch2,8) + 0.12*min(h_env,25)
               + 0.15*min(aliph_env,15) + 0.25*min(exch,4) + 0.5*mixed
    """
    mh = Chem.AddHs(m)
    heavy = m.GetNumHeavyAtoms()
    centres = Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False)
    stereo = len(centres)
    ranks = list(Chem.CanonicalRankAtoms(mh, breakTies=False))
    h_classes, aliph, arom_h, exch = set(), set(), 0, 0
    dia = 0
    for a in mh.GetAtoms():
        if a.GetAtomicNum() != 1:
            if (a.GetAtomicNum() == 6 and a.GetHybridization() == Chem.HybridizationType.SP3
                    and a.GetTotalNumHs() == 2 and stereo):
                dia += 1
            continue
        nb = a.GetNeighbors()[0]
        h_classes.add(ranks[a.GetIdx()])
        if nb.GetAtomicNum() in (7, 8, 16):
            exch += 1
        elif nb.GetIsAromatic():
            arom_h += 1
        elif nb.GetHybridization() == Chem.HybridizationType.SP3:
            aliph.add(ranks[a.GetIdx()])
    mixed = int(arom_h > 0 and len(aliph) > 0)
    score = (0.04 * heavy + 0.5 * min(stereo, 6) + 0.3 * min(dia, 8) + 0.12 * min(len(h_classes), 25)
             + 0.15 * min(len(aliph), 15) + 0.25 * min(exch, 4) + 0.5 * mixed)
    return {"heavy": heavy, "stereo": stereo, "dia_ch2": dia, "h_env": len(h_classes),
            "aliph_env": len(aliph), "arom_h": arom_h, "exch": exch, "mixed": mixed,
            "n_H": sum(a.GetTotalNumHs() for a in m.GetAtoms()),
            "formula": rdMolDescriptors.CalcMolFormula(m), "score": round(score, 2)}


def complexity_bin(score: float) -> str:
    return "easy" if score < 4.0 else "medium" if score < 7.0 else "hard"
