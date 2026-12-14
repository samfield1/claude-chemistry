"""From a processed 1D spectrum to what a chemist writes: referenced peaks, integrated regions,
first-order multiplets with J, and solvent / impurity flags.

noise_sigma, _smooth, _maxima, _prominent and the region detector are adapted from
~/sidekick/src/sidekick/grading/nmr.py (tested there on real Bruker and JEOL data). The
multiplet classifier is new and first-order only: it names what the line pattern supports and
calls everything else "m", which is what a careful chemist does too.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import solvents as sv
from .spectrum import Spectrum, load_bruker_fid, load_bruker_processed, load_jeol, load_mnova_json

FloatArray = np.ndarray


# ---------------------------------------------------------------------------------------------
# Loading: whatever the chemist points at


def load_any(path: str | Path, prefer_processed: bool = True) -> Spectrum:
    p = Path(path)
    if p.is_file():
        if p.suffix.lower() == ".jdf":
            return load_jeol(p)
        if p.suffix.lower() == ".json":
            return load_mnova_json(p)
        if p.name in ("fid", "acqus"):
            p = p.parent
        else:
            raise ValueError(f"unsupported file {p.name}; give a Bruker experiment folder, "
                             "a JEOL .jdf, or an Mnova JSON export")
    if (p / "acqus").is_file():
        if prefer_processed and (p / "pdata" / "1" / "1r").is_file():
            return load_bruker_processed(p)
        return load_bruker_fid(p)
    if (p / "1r").is_file() and (p.parent.parent / "acqus").is_file():
        return load_bruker_processed(p.parent.parent, int(p.name))
    raise ValueError(f"{p}: not a Bruker experiment folder (no acqus)")


# ---------------------------------------------------------------------------------------------
# sidekick helpers


def noise_sigma(y: FloatArray, n_windows: int = 256) -> float:
    w = max(16, y.size // n_windows)
    x = np.arange(w, dtype=np.float64)
    xc = x - x.mean()
    denom = float((xc**2).sum())
    stds = []
    for k in range(0, y.size - w + 1, w):
        seg = y[k: k + w]
        slope = float((xc * (seg - seg.mean())).sum()) / denom
        stds.append(float(np.std(seg - seg.mean() - slope * xc)))
    s = float(np.percentile(stds, 25))
    if s <= 0:
        raise ValueError("zero noise: spectrum is synthetic or truncated")
    return s


def _smooth(y: FloatArray, n: int) -> FloatArray:
    return y if n <= 1 else np.convolve(y, np.ones(n) / n, mode="same")


def _maxima(ppm: FloatArray, y: FloatArray, thresh: float) -> list[tuple[float, float, int]]:
    idx = np.where((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]) & (y[1:-1] > thresh))[0] + 1
    out = []
    for i in idx:
        a, b, c = y[i - 1], y[i], y[i + 1]
        den = a - 2 * b + c
        d = 0.5 * (a - c) / den if den != 0 else 0.0
        out.append((float(ppm[i] + d * (ppm[i + 1] - ppm[i])), float(b), int(i)))
    return out


def _prominent(spec: Spectrum, maxima: Sequence[tuple[float, float, int]], sigma: float,
               win_hz: float = 3.0, min_frac: float = 0.1) -> list[tuple[float, float, int]]:
    y = spec.y
    w = max(2, int(round(win_hz / (spec.dppm * spec.freq_mhz))))
    out = []
    for m in maxima:
        i = m[2]
        lo, hi = max(0, i - w), min(y.size - 1, i + w)
        left = float(y[lo:i].min()) if i > lo else float(y[i])
        right = float(y[i + 1: hi + 1].min()) if hi > i else float(y[i])
        if float(y[i]) - max(left, right) >= max(3 * sigma, min_frac * float(y[i])):
            out.append(m)
    return out


@dataclass
class Region:
    i0: int
    i1: int
    hi: float
    lo: float
    integral: float
    peaks: list[tuple[float, float]] = field(default_factory=list)  # (ppm, height)
    nH: float = 0.0
    mult: str = "m"
    J: list[float] = field(default_factory=list)
    center: float = 0.0
    note: str = ""


def regions(spec: Spectrum, sigma: float, k_detect: float = 8.0) -> list[Region]:
    """Contiguous signal regions: detect at k·σ on lightly smoothed data, extend to 1.5σ,
    merge gaps < 2 Hz, integrate against a straight local baseline."""
    pts_per_hz = 1.0 / (spec.dppm * spec.freq_mhz)
    ys = _smooth(spec.y, max(1, min(9, int(round(0.5 * pts_per_hz))) | 1))
    sig_s = noise_sigma(ys)
    above, ext = ys > k_detect * sig_s, ys > 1.5 * sig_s
    spans: list[tuple[int, int]] = []
    i, n = 0, ys.size
    while i < n:
        if above[i]:
            a = i
            while a > 0 and ext[a - 1]:
                a -= 1
            b = i
            while b < n - 1 and (ext[b + 1] or above[b + 1]):
                b += 1
            spans.append((a, b))
            i = b + 1
        else:
            i += 1
    gap = max(1, int(round(2.0 * pts_per_hz)))
    merged: list[tuple[int, int]] = []
    for a, b in spans:
        if merged and a - merged[-1][1] <= gap:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    out = []
    edge = max(3, gap)
    for a, b in merged:
        la, rb = spec.y[max(0, a - edge): a], spec.y[b + 1: b + 1 + edge]
        base = np.linspace(float(np.median(la)) if la.size else 0.0,
                           float(np.median(rb)) if rb.size else 0.0, b - a + 1)
        out.append(Region(a, b, float(spec.ppm[a]), float(spec.ppm[b]),
                          float((spec.y[a: b + 1] - base).sum() * spec.dppm)))
    return out


# ---------------------------------------------------------------------------------------------
# Referencing


def reference(spec: Spectrum, sigma: float) -> tuple[Spectrum, str]:
    """Shift the axis so the residual solvent peak (or TMS) sits at its literature value."""
    info = sv.SOLVENTS.get(spec.solvent)
    targets: list[tuple[str, float, float]] = []
    if spec.nucleus == "1H":
        if info and info.residual_1h:
            targets.append((f"residual {spec.solvent}", info.residual_1h[0].shift, 0.25))
        targets.append(("TMS", 0.0, 0.15))
    elif spec.nucleus == "13C" and info and info.residual_13c:
        targets.append((f"{spec.solvent}", info.residual_13c[0].shift, 2.0))
    peaks = _maxima(spec.ppm, spec.y, 10 * sigma)
    for name, want, win in targets:
        near = [p for p in peaks if abs(p[0] - want) <= win]
        if near:
            if spec.nucleus == "13C" and len(near) > 1:  # solvent multiplet: take its centre
                got = float(np.average([p[0] for p in near], weights=[p[1] for p in near]))
            else:
                got = max(near, key=lambda p: p[1])[0]
            d = want - got
            new = Spectrum(spec.ppm + d, spec.y, spec.nucleus, spec.solvent, spec.freq_mhz,
                           spec.source, spec.integrals, spec.multiplets, spec.mnova_peaks,
                           spec.meta)
            return new, f"{name} set to {want:.2f} ppm (moved {d:+.3f})"
    return spec, "not referenced (no solvent or TMS peak found); shifts as acquired"


# ---------------------------------------------------------------------------------------------
# Multiplets


def _close(a: float, b: float, tol: float) -> bool:
    return abs(a - b) <= tol


def classify(lines_hz: list[float], heights: list[float], tol_hz: float = 0.6
             ) -> tuple[str, list[float]]:
    """First-order name and J (Hz) from line positions (descending Hz) and heights."""
    n = len(lines_hz)
    if n == 1:
        return "s", []
    sp = [lines_hz[i] - lines_hz[i + 1] for i in range(n - 1)]
    if max(sp) < 1.0:  # unresolved: broadening, not coupling
        return ("s", []) if n <= 3 else ("m", [])
    h = np.asarray(heights) / max(heights)
    if n == 2:
        return ("d", [round(sp[0], 1)]) if sp[0] < 20 else ("m", [])
    if all(_close(s, sp[0], tol_hz) for s in sp):
        j = round(float(np.mean(sp)), 1)
        binom = {3: [1, 2, 1], 4: [1, 3, 3, 1], 5: [1, 4, 6, 4, 1], 6: [1, 5, 10, 10, 5, 1],
                 7: [1, 6, 15, 20, 15, 6, 1]}
        names = {3: "t", 4: "q", 5: "quint", 6: "sext", 7: "sept"}
        if n in binom:
            b = np.asarray(binom[n], float)
            b /= b.max()
            if np.all(np.abs(h - b) < 0.2):
                return names[n], [j]
        if n == 4 and np.all(h > 0.6):  # 1:1:1:1 with equal spacing: dd with J1 = 2 J2
            return "dd", [round(2 * j, 1), j]
    if n == 4 and _close(sp[0], sp[2], tol_hz) and np.all(h > 0.5):
        j_small, j_big = sorted([sp[0], sp[0] + sp[1]])
        return "dd", [round(j_big, 1), round(j_small, 1)]
    if n == 3 and np.all(h > 0.5):  # dd with coincident middle lines looks like a broad t
        return "dd", [round(sp[0], 1), round(sp[1], 1)]
    if n == 6 and _close(sp[0], sp[1], tol_hz) and _close(sp[3], sp[4], tol_hz) \
            and _close(sp[0], sp[3], tol_hz):  # two triplets: dt
        return "dt", [round(lines_hz[0] - lines_hz[3], 1), round(float(np.mean(sp[:2])), 1)]
    if n == 8 and all(_close(sp[i], sp[i + 4], tol_hz) for i in range(3)):
        j3 = sorted({round(sp[0], 1), round(sp[0] + sp[1], 1), round(lines_hz[0] - lines_hz[4], 1)},
                    reverse=True)
        return "ddd", j3[:3]
    return "m", []


def _group_1h(spec: Spectrum, sigma: float, max_j: float = 16.0, wing_hz: float = 8.0
              ) -> list[Region]:
    """Group lines into multiplets the way a chemist reads them: lines closer than a J apart
    belong together; integrate each group over its lines plus a few Hz of wing, never past the
    midpoint to the next group. Thresholds scale with the tallest peak, so 13C satellites and
    spinning sidebands (< 0.6 % of their parent) stay out of the list."""
    top = float(spec.y.max())
    pk = _prominent(spec, _maxima(spec.ppm, spec.y, max(10 * sigma, 0.004 * top)), sigma)
    pk.sort(key=lambda p: -p[0])
    mhz = spec.freq_mhz
    groups: list[list[tuple[float, float, int]]] = []
    for p in pk:
        if groups:
            last = groups[-1]
            gap = (last[-1][0] - p[0]) * mhz
            two_unequal = len(last) == 1 and max(p[1], last[0][1]) > 2.5 * min(p[1], last[0][1])
            if gap < max_j and not two_unequal:
                last.append(p)
                continue
        groups.append([p])
    wing = wing_hz / mhz
    out = []
    for k, g in enumerate(groups):
        hi, lo = g[0][0] + wing, g[-1][0] - wing
        if k > 0:
            hi = min(hi, (groups[k - 1][-1][0] + g[0][0]) / 2)
        if k < len(groups) - 1:
            lo = max(lo, (g[-1][0] + groups[k + 1][0][0]) / 2)
        m = (spec.ppm <= hi) & (spec.ppm >= lo)
        idx = np.where(m)[0]
        r = Region(int(idx[0]), int(idx[-1]), hi, lo, float(spec.y[m].sum() * spec.dppm),
                   [(x, h) for x, h, _ in g])
        r.center = float(np.average([x for x, _, _ in g], weights=[h for _, h, _ in g]))
        out.append(r)
    return out


def _broad(spec: Spectrum, sigma: float, groups: list[Region], unit: float) -> list[Region]:
    """Broad humps (exchangeable OH/NH, exchange-broadened signals) that the line picker misses
    because they are low: integrate detected regions holding no picked multiplet."""
    out = []
    for r in regions(spec, sigma, 6.0):
        if r.hi - r.lo < 0.05 or any(r.lo <= g.center <= r.hi for g in groups):
            continue
        if r.integral / unit >= 0.3:
            r.center = float(spec.ppm[(r.i0 + r.i1) // 2 + int(np.argmax(spec.y[r.i0:r.i1 + 1]))
                                      - (r.i1 - r.i0) // 2])
            r.mult, r.nH, r.peaks = "br s", r.integral / unit, [(r.center, 0.0)]
            if r.center < -0.5 or r.hi - r.lo > 1.5:
                r.note = "-baseline roll?"
            out.append(r)
    return out


def analyse(spec: Spectrum, n_h: float | None = None, k_detect: float = 8.0
            ) -> tuple[Spectrum, list[Region], str, float]:
    sigma = noise_sigma(spec.y)
    spec, ref_note = reference(spec, sigma)
    if spec.nucleus == "1H":
        regs = _group_1h(spec, sigma)
    else:
        regs = regions(spec, sigma, k_detect)
        peaks = _prominent(spec, _maxima(spec.ppm, spec.y, 5 * sigma), sigma)
        for r in regs:
            r.peaks = [(p, hgt) for p, hgt, i in peaks if r.i0 <= i <= r.i1] or \
                [(float(spec.ppm[(r.i0 + r.i1) // 2]), 0.0)]
            r.center = float(np.average([p for p, _ in r.peaks],
                                        weights=[max(hgt, 1e-9) for _, hgt in r.peaks]))
    _flag_solvent(spec, regs)
    if spec.nucleus == "1H":
        for r in regs:
            if len(r.peaks) <= 8:
                r.mult, r.J = classify([p * spec.freq_mhz for p, _ in r.peaks],
                                       [hgt for _, hgt in r.peaks])
        cmpd = [r for r in regs if _is_compound(r) and r.integral > 0]
        if cmpd:
            big = max(r.integral for r in cmpd)
            unit = (sum(r.integral for r in cmpd) / n_h) if n_h else \
                min(r.integral for r in cmpd if r.integral > 0.05 * big)
            for r in regs:
                r.nH = r.integral / unit
            regs = sorted(regs + _broad(spec, sigma, regs, unit), key=lambda r: -r.center)
            if not n_h:
                regs = [r for r in regs if not _is_compound(r) or r.nH >= 0.15]
    return spec, regs, ref_note, sigma


_EXCLUDE = ("water", "H grease", "grease", "silicone grease")


def _flag_solvent(spec: Spectrum, regs: list[Region]) -> None:
    """Residual solvent, water and grease are excluded from the compound (note starts with '-').
    Other trace-solvent matches (Fulmer 2010) are only annotations: a compound signal can sit at
    the same shift, so it stays in the compound list with 'cf. X'."""
    info = sv.SOLVENTS.get(spec.solvent)
    res = (info.residual_1h if spec.nucleus == "1H" else info.residual_13c) if info else ()
    try:
        imp = sv.impurities(spec.solvent, spec.nucleus) if spec.nucleus in ("1H", "13C") else {}
    except (sv.UnknownSolventError, ValueError):
        imp = {}
    tol = 0.02 if spec.nucleus == "1H" else 0.15
    for r in regs:
        if any(abs(r.center - rp.shift) <= max(tol, 0.03 if spec.nucleus == "1H" else 0.3)
               for rp in res):
            r.note = f"-residual {spec.solvent}"
            continue
        for name, pks in imp.items():
            hit = any((p.lo - tol <= r.center <= p.hi + tol) if p.lo is not None and p.hi is not None
                      else abs(r.center - p.shift) <= tol for p in pks)
            if hit:
                low = name.lower()
                r.note = f"-{name}" if any(x in low for x in _EXCLUDE) else f"cf. {name}"
                break


def _is_compound(r: Region) -> bool:
    return not r.note.startswith("-")


# ---------------------------------------------------------------------------------------------
# Report


def report(spec: Spectrum, regs: list[Region], ref_note: str, sigma: float,
           n_h: float | None = None) -> str:
    lines = [f"{spec.nucleus} NMR ({spec.freq_mhz:.0f} MHz, {spec.solvent}); source "
             f"{spec.source}; {ref_note}; S/N of tallest peak "
             f"{float(spec.y.max()) / sigma:.0f}"]
    if spec.nucleus == "1H":
        lines.append(f"{'shift':>8}  {'range':>13}  {'mult':<6} {'J (Hz)':<18} {'nH':>5}  note")
        for r in regs:
            j = ", ".join(f"{x:.1f}" for x in r.J)
            lines.append(f"{r.center:8.2f}  {r.hi:6.2f}-{r.lo:<6.2f}  {r.mult:<6} {j:<18} "
                         f"{r.nH:5.2f}  {r.note}")
        cm = [r for r in regs if _is_compound(r) and r.integral > 0]
        norm = (f"normalised to {n_h:g} H from the structure" if n_h else
                "NOT normalised to a structure: the smallest clean signal is set to 1 H, so "
                "integrals are relative; pass the SMILES for real H counts")
        lines.append(f"compound regions sum to {sum(r.nH for r in cm):.1f} H ({norm}). "
                     "A note starting with '-' is excluded from the compound; 'cf.' marks a "
                     "trace-solvent shift match only. Multiplicities "
                     "are first-order reads of the line pattern; 'm' means it is not first-order "
                     "or lines overlap. Integrals across overlapped signals are shared.")
        acs = []
        for r in sorted((r for r in cm if r.nH >= 0.5), key=lambda r: -r.center):
            sh = f"{r.center:.2f}" if r.mult != "m" else f"{r.hi:.2f}–{r.lo:.2f}"
            j = f", J = {', '.join(f'{x:.1f}' for x in r.J)} Hz" if r.J else ""
            acs.append(f"{sh} ({r.mult}{j}, {round(r.nH)}H)")
        lines.append("ACS draft: δ " + ", ".join(acs) + ".")
    else:
        pk = sorted({round(p, 1) for r in regs if _is_compound(r) for p, _ in r.peaks},
                    reverse=True)
        lines.append(f"{len(pk)} lines (solvent excluded): " + ", ".join(f"{x:.1f}" for x in pk))
        sol = [r for r in regs if r.note]
        if sol:
            lines.append("solvent/impurity: " + "; ".join(f"{r.center:.1f} {r.note}" for r in sol))
    return "\n".join(lines)


def plot(spec: Spectrum, regs: list[Region], out: Path) -> Path:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(11, 3.6), dpi=130)
    lo = max(min(r.lo for r in regs) - 0.5, float(spec.ppm[-1])) if regs else float(spec.ppm[-1])
    hi = min(max(r.hi for r in regs) + 0.5, float(spec.ppm[0])) if regs else float(spec.ppm[0])
    m = (spec.ppm <= hi) & (spec.ppm >= lo)
    ax.plot(spec.ppm[m], spec.y[m], lw=0.6, color="#222")
    top = float(spec.y[m].max())
    shown = [r for r in regs if _is_compound(r) and (spec.nucleus != "1H" or r.nH >= 0.5)]
    for k, r in enumerate(shown):
        lab = f"{r.center:.2f}" + (f"\n{r.nH:.1f}H" if spec.nucleus == "1H" else "")
        ax.annotate(lab, (r.center, top * (1.02 + 0.09 * (k % 3))), ha="center", fontsize=6,
                    color="#c2410c")
    ax.set_xlim(hi, lo)
    ax.set_ylim(-0.03 * top, top * 1.38)
    ax.set_yticks([])
    ax.set_xlabel(f"{spec.nucleus} δ (ppm)")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)
    return out
