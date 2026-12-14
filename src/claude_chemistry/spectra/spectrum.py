"""1D spectrum container and loaders (TopSpin-processed, own FT of Bruker FIDs, JEOL .jdf, MNova JSON NMR).

All loaders return ``Spectrum`` with a *descending* ppm axis and real intensities. They fail loudly
(``SpectrumLoadError``) instead of guessing.
"""

from __future__ import annotations

import json
import math
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import nmrglue as ng
import numpy as np
import numpy.typing as npt

from .solvents import UnknownSolventError, normalize_solvent

__all__ = [
    "Spectrum",
    "SpectrumLoadError",
    "UnknownSolventError",
    "jeol_group_delay",
    "load_bruker_fid",
    "load_bruker_processed",
    "load_jeol",
    "load_mnova_json",
    "normalize_solvent",
]

FloatArray = npt.NDArray[np.float64]

_NUCLEUS = {
    "1H": "1H",
    "13C": "13C",
    "19F": "19F",
    "31P": "31P",
    "11B": "11B",
    "15N": "15N",
    "2H": "2H",
    "29Si": "29Si",
}
_JEOL_DOMAIN = {
    "proton": "1H",
    "carbon13": "13C",
    "fluorine19": "19F",
    "phosphorus31": "31P",
    "boron11": "11B",
    "nitrogen15": "15N",
    "deuterium": "2H",
    "silicon29": "29Si",
}


class SpectrumLoadError(RuntimeError):
    """A spectrum could not be loaded (missing file, unsupported dimensionality, inconsistent metadata)."""


@dataclass(frozen=True, eq=False)
class Spectrum:
    """A processed 1D spectrum.

    ``integrals``: MNova integral ranges ``(ppm_from, ppm_to, value)`` with ``value`` in the user's
    normalization (≈ number of H), if known. ``multiplets``: MNova multiplets as dicts with keys
    ``from``, ``to`` (ppm), ``nH`` (float) and ``label`` (str), if known. ``mnova_peaks``: MNova peak list
    entries (``shift``, ``intensity``, ``type`` = "Compound"/"Impurity"/"Solvent"/…), if exported.
    """

    ppm: FloatArray
    y: FloatArray
    nucleus: str
    solvent: str
    freq_mhz: float
    source: str
    integrals: list[tuple[float, float, float]] | None = None
    multiplets: list[dict[str, Any]] | None = None
    mnova_peaks: list[dict[str, Any]] | None = None
    meta: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.ppm.ndim != 1 or self.y.ndim != 1 or self.ppm.size != self.y.size:
            raise SpectrumLoadError(f"ppm/y shape mismatch: {self.ppm.shape} vs {self.y.shape}")
        if self.ppm.size < 128:
            raise SpectrumLoadError(f"spectrum has only {self.ppm.size} points")
        if not self.ppm[0] > self.ppm[-1]:
            raise SpectrumLoadError("ppm axis must be descending")
        if not np.all(np.isfinite(self.y)):
            raise SpectrumLoadError("spectrum contains non-finite intensities")
        if self.nucleus not in _NUCLEUS.values():
            raise SpectrumLoadError(f"unsupported nucleus {self.nucleus!r}")

    @property
    def dppm(self) -> float:
        """Point spacing in ppm (positive)."""
        return float(abs(self.ppm[0] - self.ppm[-1]) / (self.ppm.size - 1))


def _nucleus(raw: str) -> str:
    raw = raw.strip()
    if raw in _NUCLEUS:
        return _NUCLEUS[raw]
    key = raw.lower().replace(" ", "")
    if key in _JEOL_DOMAIN:
        return _JEOL_DOMAIN[key]
    raise SpectrumLoadError(f"unknown nucleus {raw!r}")


def _read_acqus(expdir: Path) -> dict[str, Any]:
    if not (expdir / "acqus").is_file():
        raise SpectrumLoadError(f"{expdir}: no acqus (not a Bruker experiment directory)")
    dic: dict[str, Any] = ng.bruker.read_acqus_file(str(expdir), acqus_files=["acqus"])["acqus"]
    return dic


def load_bruker_processed(expdir: Path | str, procno: int = 1) -> Spectrum:
    """TopSpin/IconNMR-processed 1D spectrum from ``<expdir>/pdata/<procno>/1r`` (+ ``procs``).

    Axis: ``ppm[i] = OFFSET - i * SW_p / SF / (SI - 1)`` (matches TopSpin's peaklist.xml to < 0.001 ppm).
    """
    expdir = Path(expdir)
    acqus = _read_acqus(expdir)
    pdir = expdir / "pdata" / str(procno)
    if (pdir / "2rr").exists():
        raise SpectrumLoadError(f"{pdir}: 2D processed data; the grader handles 1D only")
    if not (pdir / "1r").is_file():
        raise SpectrumLoadError(f"{pdir}: no processed spectrum (1r missing); process in TopSpin/MNova first")
    if not (pdir / "procs").is_file():
        raise SpectrumLoadError(f"{pdir}: procs missing")
    dic, data = ng.bruker.read_pdata(str(pdir), scale_data=True, all_components=False)
    procs = dic["procs"]
    si = int(procs["SI"])
    y = np.asarray(data, dtype=np.float64)
    if y.ndim != 1 or y.size != si:
        raise SpectrumLoadError(f"{pdir}: 1r has shape {y.shape}, expected ({si},)")
    sf, offset, sw_p = float(procs["SF"]), float(procs["OFFSET"]), float(procs["SW_p"])
    ppm = offset - np.arange(si, dtype=np.float64) * sw_p / sf / (si - 1)
    return Spectrum(
        ppm=ppm,
        y=y,
        nucleus=_nucleus(str(acqus["NUC1"])),
        solvent=normalize_solvent(str(acqus["SOLVENT"])),
        freq_mhz=float(acqus["SFO1"]),
        source="topspin-1r",
        meta={
            "pulprog": acqus.get("PULPROG"),
            "ns": acqus.get("NS"),
            "temp_k": acqus.get("TE"),
            "path": str(expdir),
            "procno": procno,
        },
    )


def _baseline_poly(ppm: FloatArray, y: FloatArray, order: int = 5, iters: int = 6) -> FloatArray:
    """Iteratively reweighted polynomial baseline: fit, drop points above the fit + 3σ, refit."""
    x = (ppm - ppm.mean()) / (np.ptp(ppm) / 2)
    mask = np.ones_like(y, dtype=bool)
    base: FloatArray = np.zeros_like(y)
    for _ in range(iters):
        coef = np.polynomial.polynomial.polyfit(x[mask], y[mask], order)
        base = np.asarray(np.polynomial.polynomial.polyval(x, coef), dtype=np.float64)
        resid = y - base
        sigma = 1.4826 * float(np.median(np.abs(resid[mask] - np.median(resid[mask]))))
        new = resid < 3 * max(sigma, 1e-12)
        if new.sum() < 0.1 * y.size or np.array_equal(new, mask):
            break
        mask = new
    out: FloatArray = np.asarray(base, dtype=np.float64)
    return out


def _phase_and_orient(spec: npt.NDArray[np.complex128]) -> FloatArray:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ph = ng.proc_autophase.autops(spec, "acme", disp=False)
    y = np.asarray(ph.real, dtype=np.float64)
    if y[np.argmax(np.abs(y))] < 0:
        y = -y
    return y


def load_bruker_fid(expdir: Path | str) -> Spectrum:
    """Own processing of a Bruker 1D FID (independent cross-check of TopSpin/MNova; §6(b)).

    Digital-filter removal (GRPDLY), exponential LB (0.3 Hz 1H, 1.0 Hz 13C, 0.5 Hz otherwise), zero fill to
    ≥ 2× TD, FFT, reversal (Bruker sign convention), ACME autophase, polynomial baseline. Not referenced:
    the ppm axis comes from the acquisition offsets (O1/SFO1/BF1).
    """
    expdir = Path(expdir)
    acqus = _read_acqus(expdir)
    if int(acqus.get("TD", 0)) == 0:
        raise SpectrumLoadError(f"{expdir}: TD = 0 (aborted acquisition)")
    if not (expdir / "fid").is_file():
        if (expdir / "ser").is_file():
            raise SpectrumLoadError(f"{expdir}: ser file (2D); the grader handles 1D only")
        raise SpectrumLoadError(f"{expdir}: no fid")
    dic, fid = ng.bruker.read(str(expdir), read_pulseprogram=False)
    if fid.ndim != 1:
        raise SpectrumLoadError(f"{expdir}: FID has shape {fid.shape}; 1D expected")
    fid = ng.bruker.remove_digital_filter(dic, fid)
    nuc = _nucleus(str(acqus["NUC1"]))
    sw_hz = float(acqus["SW_h"])
    lb = {"1H": 0.3, "13C": 1.0}.get(nuc, 0.5)
    d = ng.proc_base.em(fid, lb=lb / sw_hz)
    size = 1 << int(math.ceil(math.log2(max(2 * fid.size, 1024))))
    d = ng.proc_base.zf_size(d, size)
    s = ng.proc_base.fft(d)[::-1]
    y = _phase_and_orient(np.asarray(s, dtype=np.complex128))
    # axis: centre at SFO1; 0 ppm at procs SF if TopSpin/IconNMR processed it (includes SR, the lock-based
    # referencing), else at BF1.
    sfo1, ref = float(acqus["SFO1"]), float(acqus["BF1"])
    procs_file = expdir / "pdata" / "1" / "procs"
    ref_src = "BF1"
    if procs_file.is_file():
        procs = ng.bruker.read_procs_file(str(expdir / "pdata" / "1"), procs_files=["procs"])["procs"]
        if procs.get("SF"):
            ref, ref_src = float(procs["SF"]), "procs SF"
    centre_ppm = (sfo1 - ref) / ref * 1e6
    sw_ppm = sw_hz / sfo1
    ppm = centre_ppm + sw_ppm / 2 - np.arange(size, dtype=np.float64) * sw_ppm / size
    y = y - _baseline_poly(ppm, y)
    return Spectrum(
        ppm=ppm,
        y=y,
        nucleus=nuc,
        solvent=normalize_solvent(str(acqus["SOLVENT"])),
        freq_mhz=sfo1,
        source="nmrglue-ft",
        meta={
            "pulprog": acqus.get("PULPROG"),
            "ns": acqus.get("NS"),
            "lb_hz": lb,
            "path": str(expdir),
            "zero_ppm_ref": ref_src,
        },
    )


def jeol_group_delay(params: dict[str, Any]) -> float:
    """JEOL digital-filter group delay in points, from ``orders``/``factors``.

    Port of ``getDigitalFilter`` from cheminfo jeolconverter 1.0.4 (MIT): with ``orders = n d1 d2 …`` (first digit =
    number of stages n, then n equal-width integers) and ``factors`` (n digits),
    ``gd = ½ Σ_l (order_l − 1) / Π_{k≥l} factor_k``, rescaled by ``(x_points − 1) / (x_sweep · x_acq_time)``.
    """
    try:
        orders = str(params["orders"]).strip()
        factors = str(params["factors"]).strip()
        sweep, acq, npts = float(params["x_sweep"]), float(params["x_acq_time"]), int(params["x_points"])
    except KeyError as e:
        raise SpectrumLoadError(f"JEOL parameters lack {e} needed for the digital-filter group delay") from e
    n = int(orders[0])
    rest = orders[1:]
    if n < 1 or len(rest) % n or len(factors) < n:
        raise SpectrumLoadError(f"cannot parse JEOL orders={orders!r} factors={factors!r}")
    width = len(rest) // n
    fac = [int(factors[i]) for i in range(n)]
    total = 0.0
    for i in range(n):
        prod = 1
        for f in fac[i:]:
            prod *= f
        total += (int(rest[i * width : (i + 1) * width]) - 1) / prod
    return total / 2 / sweep / acq * (npts - 1)


def load_jeol(jdf: Path | str) -> Spectrum:
    """JEOL Delta ``.jdf`` 1D FID → spectrum (own processing; JEOL files carry no processed spectrum).

    Group-delay correction (``jeol_group_delay``) as integer circular shift + linear phase, LB as for Bruker,
    zero fill, FFT, reversal, ACME autophase, baseline. Nucleus from ``x_domain``; solvent from ``solvent``.
    """
    jdf = Path(jdf)
    if not jdf.is_file():
        raise SpectrumLoadError(f"{jdf}: not found")
    dic, fid = ng.jeol.read(str(jdf))
    hdr, par = dic["header"], dic["parameters"]
    if int(hdr.get("data_dimension_number", 1)) != 1:
        raise SpectrumLoadError(f"{jdf}: {hdr.get('data_dimension_number')}D data; 1D expected")
    fid = np.asarray(fid, dtype=np.complex128)
    nuc = _nucleus(str(par.get("x_domain", "")))
    sweep = float(par["x_sweep"])
    gd = jeol_group_delay(par) if str(par.get("digital_filter", "FALSE")).upper() == "TRUE" else 0.0
    gd_int = int(gd)
    d = np.roll(fid, -gd_int)
    lb = {"1H": 0.3, "13C": 1.0}.get(nuc, 0.5)
    d = ng.proc_base.em(d, lb=lb / sweep)
    size = 1 << int(math.ceil(math.log2(max(2 * fid.size, 1024))))
    d = ng.proc_base.zf_size(d, size)
    s = np.asarray(ng.proc_base.fft(d), dtype=np.complex128)
    k = np.arange(size) - size / 2
    s = s * np.exp(2j * np.pi * (gd - gd_int) * k / size)
    s = s[::-1]
    y = _phase_and_orient(s)
    freq = float(par["x_freq"]) / 1e6
    centre_ppm = float(par["x_offset"])
    sw_ppm = sweep / freq
    ppm = centre_ppm + sw_ppm / 2 - np.arange(size, dtype=np.float64) * sw_ppm / size
    y = y - _baseline_poly(ppm, y)
    return Spectrum(
        ppm=ppm,
        y=y,
        nucleus=nuc,
        solvent=normalize_solvent(str(par["solvent"])),
        freq_mhz=freq,
        source="nmrglue-ft",
        meta={
            "title": hdr.get("title"),
            "experiment": par.get("experiment"),
            "scans": par.get("scans"),
            "group_delay_pts": gd,
            "lb_hz": lb,
            "path": str(jdf),
            "site": hdr.get("site"),
        },
    )


def _mnova_params(spec: dict[str, Any]) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in spec.get("parameters", []):
        vals = p.get("value") or [{}]
        v = vals[0].get("value") if isinstance(vals[0], dict) else vals[0]
        out[str(p.get("name"))] = "" if v is None else str(v)
    return out


def load_mnova_json(src: Path | str | dict[str, Any], index: int = 0) -> Spectrum:
    """MNova "JSON NMR" export (schema ``mnova/2023-07/01/nmr/dataset``) → processed spectrum as MNova shows it.

    Axis: ``ppm[i] = (lowest_frequency + spectral_width − i·spectral_width/points) / spectrometer_frequency``
    (verified: residual CHCl3 of a referenced export lands at 7.2600). Peaks (with MNova's
    Compound/Impurity/Solvent classification) are kept in ``mnova_peaks``.
    """
    if isinstance(src, dict):
        doc: dict[str, Any] = src
    else:
        p = Path(src)
        if not p.is_file():
            raise SpectrumLoadError(f"{p}: not found")
        doc = json.loads(p.read_text("utf-8"))
    schema = str(doc.get("$mnova_schema", ""))
    if "mnova" not in schema or "nmr" not in schema:
        raise SpectrumLoadError(f"not an MNova JSON NMR document (schema {schema!r})")
    spectra = doc.get("spectra") or []
    if index >= len(spectra):
        raise SpectrumLoadError(f"MNova JSON has {len(spectra)} spectra; index {index} requested")
    sp = spectra[index]
    data = sp.get("data") or {}
    dims = data.get("dimensional_parameters") or []
    if len(dims) != 1:
        raise SpectrumLoadError(f"MNova spectrum has {len(dims)} dimensions; 1D expected")
    dp = dims[0]
    arrays = data.get("data") or {}
    if "1r" not in arrays:
        raise SpectrumLoadError(f"MNova spectrum lacks the real part '1r' (has {sorted(arrays)})")
    y = np.asarray(arrays["1r"]["array"], dtype=np.float64)
    n = int(dp["points"])
    if y.size != n:
        raise SpectrumLoadError(f"MNova '1r' has {y.size} points, header says {n}")
    sw, lf, sf = float(dp["spectral_width"]), float(dp["lowest_frequency"]), float(dp["spectrometer_frequency"])
    ppm = (lf + sw - np.arange(n, dtype=np.float64) * sw / n) / sf
    params = _mnova_params(sp)
    peaks = None
    if sp.get("peaks"):
        peaks = [
            {
                "shift": float(pk["f1_shift"]),
                "intensity": float(pk.get("intensity", 0.0)),
                "width": float(pk.get("f1_width", 0.0)),
                "type": str(pk.get("type", "")),
                "flags": list(pk.get("flags", [])),
            }
            for pk in sp["peaks"]
        ]
    solvent_raw = params.get("Solvent", "")
    if not solvent_raw:
        raise SpectrumLoadError("MNova spectrum has no Solvent parameter")
    return Spectrum(
        ppm=ppm,
        y=y,
        nucleus=_nucleus(str(dp.get("nucleus") or params.get("Nucleus", ""))),
        solvent=normalize_solvent(solvent_raw),
        freq_mhz=sf,
        source="mnova-json",
        mnova_peaks=peaks,
        meta={
            "title": params.get("Title"),
            "data_file": params.get("Data File Name"),
            "pulprog": params.get("Pulse Sequence"),
            "ns": params.get("Number of Scans"),
            "instrument": params.get("Instrument"),
            "processing": sp.get("processing"),
        },
    )


def mnova_json_multiplets(src: Path | str | dict[str, Any], index: int = 0) -> list[dict[str, float]]:
    """The multiplets of an MNova "JSON NMR" export with their exact H count: ``[{delta, from, to, nH}]``
    (``from`` ≥ ``to``, ppm).

    The export job's scripting API (``Multiplet.nH``) rounds the count to an integer (0.5 → 1, 2.5 → 3; verified on
    SAM-S-109-p2, MNova 16); the JSON export keeps the value the user typed (``nuclides``), e.g. 0.5 for one rotamer
    of a proton. Multiplets without ``nuclides`` are left out.
    """
    if isinstance(src, dict):
        doc: dict[str, Any] = src
    else:
        p = Path(src)
        if not p.is_file():
            raise SpectrumLoadError(f"{p}: not found")
        doc = json.loads(p.read_text("utf-8"))
    spectra = doc.get("spectra") or []
    if index >= len(spectra):
        raise SpectrumLoadError(f"MNova JSON has {len(spectra)} spectra; index {index} requested")
    out: list[dict[str, float]] = []
    for m in (spectra[index].get("multiplets") or {}).get("list") or []:
        if m.get("nuclides") is None:
            continue
        r = ((m.get("range") or {}).get("f1")) or {}
        if r.get("from") is None or r.get("to") is None or m.get("f1_shift") is None:
            raise SpectrumLoadError(f"MNova JSON multiplet {m.get('name')!r} lacks f1_shift or its f1 range")
        a, b = float(r["from"]), float(r["to"])
        out.append({"delta": float(m["f1_shift"]), "from": max(a, b), "to": min(a, b), "nH": float(m["nuclides"])})
    return out
