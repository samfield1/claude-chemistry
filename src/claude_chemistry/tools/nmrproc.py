"""nmr_process: raw NMR data on disk -> processed spectrum, automated analysis, and checks.

Default path is MestReNova (a core dependency), in this order: Advised Processing, automatic
phase correction, full-auto Whittaker baseline, reference by solvent; then Mnova's automatic
GSD peak picking, peak classification (compound / solvent / impurity) and multiplet analysis.
The report adds checks computed from the processed data that a chemist does at a glance: is
there a TMS singlet that disagrees with the solvent reference, and does the spectrum's
residual solvent agree with the header's solvent. The model touches up with `solvent` and
`reference_from` / `reference_to` and calls again.

If Mnova is not installed, falls back to our own nmrglue pipeline (claude_chemistry.spectra)
and says so. Local only: nothing is sent anywhere, and the model receives the table, not the
data.
"""

from __future__ import annotations

import asyncio
import os
import time
from pathlib import Path
from typing import Any

import numpy as np
from claude_agent_sdk import tool

COMMON = ("CDCl3", "DMSO-d6", "D2O", "CD3OD", "acetone-d6", "C6D6", "CD3CN", "CD2Cl2")


def _plot_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~/.local/share")
    d = Path(base) / "claude-chemistry" / "spectra"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _n_h(smiles: str | None) -> float | None:
    if not smiles:
        return None
    from rdkit import Chem

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"SMILES does not parse: {smiles!r}")
    return float(sum(a.GetTotalNumHs() for a in mol.GetAtoms()))


# ---------------------------------------------------------------------------------------------
# Checks on the processed data


def _sigma(x: np.ndarray, y: np.ndarray) -> float:
    edge = y[(x < -0.5) | (x > 11.0)]
    v = edge if edge.size > 200 else y
    return float(1.4826 * np.median(np.abs(v - np.median(v)))) or 1.0


def _top(x: np.ndarray, y: np.ndarray, lo: float, hi: float, sigma: float
         ) -> tuple[float, float, float] | None:
    """Tallest point in [lo, hi]: (ppm, S/N, FWHM in ppm), if it stands 20 sigma above noise."""
    m = (x >= lo) & (x <= hi)
    if m.sum() < 3:
        return None
    xs, ys = x[m], y[m]
    i = int(np.argmax(ys))
    if ys[i] < 20 * sigma:
        return None
    half = ys[i] / 2
    j, k = i, i
    while j > 0 and ys[j] > half:
        j -= 1
    while k < len(ys) - 1 and ys[k] > half:
        k += 1
    return float(xs[i]), float(ys[i] / sigma), float(abs(xs[j] - xs[k]))


def _maxima(x: np.ndarray, y: np.ndarray, lo: float, hi: float, floor: float
            ) -> list[tuple[float, float]]:
    m = np.where((x >= lo) & (x <= hi))[0]
    out = []
    for i in m[1:-1]:
        if y[i] >= floor and y[i] >= y[i - 1] and y[i] > y[i + 1]:
            out.append((float(x[i]), float(y[i])))
    return out


def _satellite_line(x: np.ndarray, y: np.ndarray, centre: float, j_hz: float, freq: float,
                    sigma: float) -> tuple[float, float] | None:
    """The line near `centre` that carries 13C satellites at +-J/2 Hz (0.2-2 % each): the
    residual solvent itself, whatever compound signals sit next to it."""
    half, tol = j_hz / 2 / freq, 1.0 / freq
    best = None
    for pos, h in _maxima(x, y, centre - 0.3, centre + 0.3, 50 * sigma):
        sat = []
        for side in (-1, 1):
            m = (x >= pos + side * half - tol) & (x <= pos + side * half + tol)
            sat.append(float(y[m].max()) / h if m.any() else 0.0)
        if all(0.002 <= r <= 0.02 for r in sat) and (best is None or h > best[1]):
            best = (pos, h)
    return best


def _canon(name: str) -> str:
    from claude_chemistry.spectra import solvents as sv

    try:
        return sv.normalize_solvent(name)
    except Exception:  # noqa: BLE001 - EtOD and friends: keep Mnova's name
        return name


#: CHD2 residual quintets (centre ppm, J_HD Hz): the fine structure names the solvent.
QUINTETS = {"DMSO-d6": (2.50, 1.9), "CD3OD": (3.31, 1.7), "acetone-d6": (2.05, 2.2),
            "CD3CN": (1.94, 2.5)}


def _quintet(x: np.ndarray, y: np.ndarray, centre: float, j_hz: float, freq: float,
             sigma: float, win: float = 0.08) -> tuple[float, float, float] | None:
    """A resolved 1:2:3:2:1 quintet near `centre`: (ppm, fit error, S/N), or None."""
    step = abs(float(x[0] - x[1]))

    def h(p: float) -> float:
        k = round((float(x[0]) - p) / step)
        return float(y[max(k - 2, 0):k + 3].max())
    best = None
    d = j_hz / freq
    for p, top in _maxima(x, y, centre - win, centre + win, 50 * sigma):
        r = [h(p + d) / top, h(p - d) / top, h(p + 2 * d) / top, h(p - 2 * d) / top]
        err = abs(r[0] - 2 / 3) + abs(r[1] - 2 / 3) + abs(r[2] - 1 / 3) + abs(r[3] - 1 / 3)
        if min(h(p + d / 2), h(p - d / 2)) / top < 0.6 and (best is None or err < best[1]):
            best = (p, err, top / sigma)
    return best if best and best[1] < 0.2 else None


def checks(x: np.ndarray, y: np.ndarray, header: str, used: str, freq: float
           ) -> tuple[list[str], tuple[float, float] | None]:
    """Reference and solvent checks on the processed spectrum. Returns the report lines and,
    when an internal standard settles the reference unambiguously (DSS/TSP in D2O), the
    (from, to) re-reference to apply."""
    from claude_chemistry.spectra import solvents as sv

    sigma = _sigma(x, y)
    out: list[str] = []
    reref = None
    used = _canon(used)
    info = sv.SOLVENTS.get(used)
    sil = _top(x, y, -0.45, 0.45, sigma) if used == "D2O" else _top(x, y, -0.25, 0.35, sigma)
    sharp = bool(sil and sil[2] * freq < 3.0)

    hdo = _top(x, y, 4.5, 5.05, sigma)
    foreign = any(_quintet(x, y, c, j, freq, sigma) for c, j in QUINTETS.values())
    if used == "D2O" and sharp and abs(sil[0]) <= 0.4 and hdo and hdo[1] > 200 and not foreign:
        # TMS does not dissolve in water: a sharp singlet near 0 is DSS or TSP.
        exp = sil[1] * 2 / 9 / 3  # a DSS CH2 triplet line against the 9H singlet
        ch2 = [s for s in (2.91, 0.63)
               if (t := _top(x, y, s + sil[0] - 0.03, s + sil[0] + 0.03, sigma))
               and 0.3 * exp <= t[1] <= 2.5 * exp]
        conf = (f"; its CH2 lines at {', '.join(f'{c:.2f}' for c in ch2)} confirm DSS"
                if ch2 else "")
        if abs(sil[0]) > 0.003:
            reref = (sil[0], 0.0)
        out.append(f"internal standard: sharp singlet at {sil[0]:.3f} ppm (S/N {sil[1]:.0f}) "
                   f"in D2O is DSS or TSP{conf}. HDO moves with temperature, so the "
                   + ("spectrum is re-referenced to it (0.000)." if reref else
                      "spectrum is referenced to it (0.000).")
                   + (" Multiplets within 0.02 ppm of DSS's CH2 lines (2.91, 1.75, 0.63) are "
                      "listed under impurities; every other line is the compound's." if ch2 else ""))
        if ch2:
            out.append("__dss__")  # marker for process_mnova: reclassify DSS CH2 multiplets
    else:
        sat = None
        if info and info.residual_1h and info.residual_1h[0].satellite_j_hz and used == "CDCl3":
            r = info.residual_1h[0]
            sat = _satellite_line(x, y, r.shift, r.satellite_j_hz, freq, sigma)
            if sat:
                d = sat[0] - r.shift
                out.append(f"residual {used} identified by its 13C satellites (+-"
                           f"{r.satellite_j_hz / 2:.1f} Hz) at {sat[0]:.3f} ppm: " + (
                               "the solvent reference is consistent." if abs(d) <= 0.01 else
                               f"the solvent reference is off by {d:+.3f} ppm (it was set on a "
                               f"different line). Re-reference: reference_from={sat[0]:.3f}, "
                               f"reference_to={r.shift:.2f}."))
            else:
                line = _top(x, y, r.shift - 0.01, r.shift + 0.01, sigma)
                half, tol = r.satellite_j_hz / 2 / freq, 1.0 / freq
                msg = (f"residual {used} not identified by its 13C satellites "
                       f"(+-{r.satellite_j_hz / 2:.1f} Hz); the solvent reference is unverified.")
                if line and line[1] * 0.0055 > 10:  # satellites would stand above the noise
                    obs = []
                    for side in (-1, 1):
                        m = (x >= line[0] + side * half - tol) & (x <= line[0] + side * half + tol)
                        obs.append(float(y[m].max()) / (line[1] * sigma) if m.any() else 0.0)
                    if min(obs) < 0.002:
                        msg = (f"the line the solvent reference was set on ({line[0]:.3f}, S/N "
                               f"{line[1]:.0f}) has no 13C satellites at +-"
                               f"{r.satellite_j_hz / 2:.1f} Hz, though at that S/N they would "
                               f"show (expected S/N ~{line[1] * 0.0055:.0f}): it is probably a "
                               f"compound signal, not residual {used}, and the reference is "
                               "suspect.")
                out.append(msg)
        grease = sv.impurities(used, "1H").get("silicone grease") if info else None
        g = grease[0].shift if grease else None
        if (sharp and 0.003 < abs(sil[0]) <= 0.03 and (g is None or abs(sil[0] - g) > 0.02)
                and not (sat and abs(sat[0] - info.residual_1h[0].shift) <= 0.01)):
            # within 0.03 of 0 and not at the grease shift: TMS, which defines 0; Mnova's solvent
            # reference is off by that much (a satellite-confirmed solvent line overrides)
            reref = (sil[0], 0.0)
            out.append(f"internal standard: sharp singlet at {sil[0]:.3f} ppm (S/N {sil[1]:.0f}) is "
                       f"TMS (silicone grease in {used} would be at "
                       f"{'?' if g is None else f'{g:.2f}'}); the spectrum is re-referenced to it "
                       "(0.000).")
        elif sharp and abs(sil[0]) <= 0.003 and (g is None or abs(g) > 0.02):
            out.append(f"internal standard: TMS at {sil[0]:.3f} ppm (S/N {sil[1]:.0f}); the "
                       "reference is on it.")
        elif sharp and abs(sil[0]) > 0.005:
            reading = [f"TMS (0.00): reference off by {sil[0]:+.3f}"]
            if g is not None:
                reading.append(f"silicone grease ({g:.2f} in {used}): off by {sil[0] - g:+.3f}")
            verdict = ""
            if sat and info:
                d = sat[0] - info.residual_1h[0].shift
                agree = [lab for lab, off in [("TMS", sil[0])]
                         + ([("grease", sil[0] - g)] if g is not None else [])
                         if abs(off - d) <= 0.01]
                verdict = (f" The satellite-confirmed solvent line says the reference is off by "
                           f"{d:+.3f}, " + (f"which matches the {agree[0]} reading." if agree
                                            else "matching neither."))
            out.append(f"sharp singlet at {sil[0]:.3f} ppm (S/N {sil[1]:.0f}) is TMS or silicone "
                       "grease. " + "; ".join(reading) + "." + verdict)

    # Solvent identity, from fine structure only: a quintet or satellites names a solvent; a
    # bare peak near a tabulated shift does not (compound lines sit everywhere).
    evidence = {}
    for name, (c, j) in QUINTETS.items():
        q = _quintet(x, y, c, j, freq, sigma)
        if q:
            evidence[name] = f"CHD2 quintet at {q[0]:.3f} (J {j} Hz, S/N {q[2]:.0f})"
    cs = _satellite_line(x, y, 7.26, 209.0, freq, sigma)
    if cs and abs(cs[0] - 7.26) <= 0.08:
        evidence["CDCl3"] = f"singlet at {cs[0]:.3f} with 13C satellites (J 209 Hz)"
    if hdo and hdo[1] > 2000:
        evidence.setdefault("D2O", f"strong HDO line at {hdo[0]:.2f}")
    if info and info.residual_1h:
        r0 = info.residual_1h[0].shift
        seen = (used in evidence or (used != "D2O" and _top(x, y, r0 - 0.05, r0 + 0.05, sigma))
                or (used == "D2O" and hdo))
    else:
        seen = None
    other = {k: v for k, v in evidence.items() if k != used and k != "D2O"}
    if other:
        out.append(f"solvent: header says {header}, but the spectrum shows "
                   + "; ".join(f"{k} ({v})" for k, v in other.items())
                   + ". If the header is wrong, call again with solvent='"
                   + next(iter(other)) + "'.")
    elif info and not seen:
        out.append(f"solvent: header says {header}, but its residual line ("
                   f"{info.residual_1h[0].shift:.2f}) is not in the spectrum: the header may be "
                   "wrong. No other solvent's fine structure was resolved; judge from the plot.")
    elif used in evidence:
        out.append(f"solvent: {used} confirmed ({evidence[used]}).")
    return out, reref


# ---------------------------------------------------------------------------------------------
# Mnova path


def _mult_type(m: dict, peaks: list[dict]) -> str:
    lo, hi = sorted((m["to"], m["from"]))
    tot: dict[str, float] = {}
    for p in peaks:
        if p.get("delta") is not None and lo <= p["delta"] <= hi:
            t = p.get("type") or "Compound"
            tot[t] = tot.get(t, 0.0) + abs(p.get("intensity") or 0.0)
    return max(tot, key=tot.get) if tot else "Compound"


def _plot(x: np.ndarray, y: np.ndarray, mults: list[dict], title: str, png: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot(x, y, lw=0.6, color="k")
    top = float(np.max(y)) or 1.0
    for k, m in enumerate(mults):
        ax.annotate(f"{m['delta']:.2f}", (m["delta"], top * (1.02 + 0.05 * (k % 3))),
                    ha="center", fontsize=6, color="C0" if m["kind"] == "Compound" else "C3")
    ax.set_xlim(float(np.max(x)), float(np.min(x)))
    ax.set_ylim(-0.05 * top, top * 1.2)
    ax.set_xlabel("ppm")
    ax.set_yticks([])
    ax.set_title(title, fontsize=9)
    fig.tight_layout()
    fig.savefig(png, dpi=150)
    plt.close(fig)


def reintegrate(x: np.ndarray, y: np.ndarray, mults: list[dict], freq: float) -> None:
    """Widen each multiplet's range to its full footprint and integrate it there, in place.

    Mnova's automatic ranges stop near the visible lines, which cuts off Lorentzian tails and
    the leaning shoulder of a badly shimmed line: those integrals come out short, by different
    amounts for sharp and broad signals. Each edge walks outward until the signal is back at
    baseline (3 sigma), stops at the valley if it meets a
    neighbouring multiplet, and never goes further than 25 Hz (13C satellites sit at 55-110 Hz).
    Integrals keep Mnova's overall scale."""
    if not mults:
        return
    sigma = _sigma(x, y)
    asc = x[0] > x[-1]
    xs, ys = (x[::-1], y[::-1]) if asc else (x, y)  # ascending ppm
    step = float(xs[1] - xs[0])
    cap = max(1, int(25.0 / freq / step))
    spans = sorted(((min(m["from"], m["to"]), max(m["from"], m["to"]), m) for m in mults),
                   key=lambda t: t[0])
    idx = [(int(np.searchsorted(xs, lo)), int(np.searchsorted(xs, hi)), m) for lo, hi, m in spans]
    new: list[tuple[int, int, dict]] = []
    for k, (i0, i1, m) in enumerate(idx):
        i1 = max(i1, i0 + 1)
        floor = 3 * sigma
        left_lim = idx[k - 1][1] if k else 0
        right_lim = idx[k + 1][0] if k + 1 < len(idx) else len(xs) - 1
        a = i0
        while a > max(left_lim, i0 - cap) and ys[a - 1] > floor and ys[a - 1] <= ys[a] * 1.02:
            a -= 1
        b = i1
        while b < min(right_lim, i1 + cap) and ys[b + 1] > floor and ys[b + 1] <= ys[b] * 1.02:
            b += 1
        new.append((a, b, m))
    # neighbours that both grew into the same valley: split at the valley minimum
    for k in range(1, len(new)):
        a0, b0, m0 = new[k - 1]
        a1, b1, m1 = new[k]
        if a1 <= b0:
            v = a1 + int(np.argmin(ys[a1:b0 + 1])) if b0 >= a1 else a1
            new[k - 1], new[k] = (a0, v, m0), (v, b1, m1)
    old_tot = sum(float(m.get("integral") or 0) for *_, m in new)
    areas = [float(np.trapezoid(ys[a:b + 1], dx=step)) for a, b, _ in new]
    new_tot = sum(areas) or 1.0
    for (a, b, m), area in zip(new, areas, strict=True):
        m["from"], m["to"] = float(xs[b]), float(xs[a])
        m["integral"] = area * (old_tot / new_tot if old_tot else 1.0)


def uncovered(x: np.ndarray, y: np.ndarray, mults: list[dict], freq: float) -> list[dict]:
    """Signal regions that Mnova's automatic multiplet analysis left out (it skips weak
    multiplets in low-S/N samples). A region is a run of points above max(10 sigma, 1 % of the
    tallest compound line) outside every multiplet, joined across gaps under 10 Hz, at least
    3 Hz wide; anything within 0.25 ppm of a line 20x taller than the compound (TMS, DSS, HDO,
    solvent: their tails and satellites) is skipped. Integrated like the others."""
    comp = [m for m in mults if m.get("kind") == "Compound"]
    sigma = _sigma(x, y)
    asc = x[0] > x[-1]
    xs, ys = (x[::-1], y[::-1]) if asc else (x, y)
    step = float(xs[1] - xs[0])
    def peak(m: dict) -> float:
        lo, hi = sorted((m["from"], m["to"]))
        sel = (xs >= lo) & (xs <= hi)
        return float(ys[sel].max()) if sel.any() else 0.0
    cmax = max((peak(m) for m in comp), default=float(ys.max()))
    floor = max(10 * sigma, 0.01 * cmax)
    mask = ys > floor
    for m in mults:
        lo, hi = sorted((m["from"], m["to"]))
        mask &= ~((xs >= lo) & (xs <= hi))
    giants = xs[(ys > 20 * cmax)]
    for g in giants[:: max(1, len(giants) // 200)] if len(giants) else []:
        mask &= ~(np.abs(xs - g) < 0.25)
    mask &= (xs > -0.5) & (xs < 12.0)
    idx = np.where(mask)[0]
    if not len(idx):
        return []
    gap = max(1, int(10.0 / freq / step))
    runs, start, prev = [], idx[0], idx[0]
    for i in idx[1:]:
        if i - prev > gap:
            runs.append((start, prev))
            start = i
        prev = i
    runs.append((start, prev))
    tot_old = sum(float(m.get("integral") or 0) for m in comp)
    tot_area = sum(float(np.trapezoid(ys[(xs >= min(m["from"], m["to"])) & (xs <= max(m["from"], m["to"]))],
                                      dx=step)) for m in comp) or 1.0
    k = tot_old / tot_area if tot_old else 1.0
    out = []
    for a, b in runs:
        if (b - a) * step * freq < 3.0:
            continue
        seg = ys[a:b + 1]
        out.append({"delta": float(xs[a + int(np.argmax(seg))]), "from": float(xs[b]),
                    "to": float(xs[a]), "category": "m", "j": [], "kind": "Compound",
                    "integral": float(np.trapezoid(seg, dx=step)) * k, "uncovered": True})
    return out


def process_mnova(path: str, smiles: str | None = None, solvent: str | None = None,
                  ref_from: float | None = None, ref_to: float | None = None
                  ) -> tuple[str, Path]:
    from claude_chemistry.tools.mnova import process_fid

    stamp = time.strftime("%H%M%S")
    keep = _plot_dir() / f"{Path(path).resolve().name}-mnova-{stamp}"
    # Mnova re-runs its solvent reference on every process() call (on D2O it re-picks the broad
    # HDO maximum differently each time), so a touch-up is applied here, on the exported axis
    # and tables, in the frame the caller read it from: snap to the tallest line near ref_from.
    info, x, y = process_fid(path, solvent, None, None, keep=keep)
    nuc, freq = info.get("nucleus") or "1H", float(info.get("freq") or 400.0)
    used, header = info.get("solvent") or "?", info.get("header_solvent") or "?"
    chk: list[str] = []
    shift_note = ""
    if nuc == "1H":
        chk, reref = checks(x, y, header, used, freq)
        if ref_from is None and reref:  # internal standard in water
            ref_from, ref_to = reref
        if ref_from is not None:
            ref_to = 0.0 if ref_to is None else float(ref_to)
            line = _top(x, y, float(ref_from) - 0.03, float(ref_from) + 0.03, _sigma(x, y))
            at = line[0] if line else float(ref_from)
            delta = ref_to - at
            x = x + delta
            for key in ("multiplets", "peaks"):
                for m in info.get(key) or []:
                    for f in ("delta", "from", "to"):
                        if m.get(f) is not None:
                            m[f] = float(m[f]) + delta
            info["jacs"] = None  # Mnova's text report is in the old frame
            shift_note = (f"; re-referenced: line at {at:.3f} set to {ref_to:.3f} "
                          f"({delta:+.3f} ppm applied to the axis and the tables)")
            chk, _ = checks(x, y, header, used, freq)
    mults = info.get("multiplets") or []
    for m in mults:
        m["kind"] = _mult_type(m, info.get("peaks") or [])
    if "__dss__" in chk:
        chk = [c for c in chk if c != "__dss__"]
        for m in mults:
            if any(abs(m["delta"] - d) <= 0.02 for d in (2.91, 1.75, 0.63)):
                m["kind"] = "DSS"
    reintegrate(x, y, mults, freq)  # all multiplets, so neighbours bound each other
    extra = uncovered(x, y, mults, freq)
    mults += extra
    comp = [m for m in mults if m["kind"] == "Compound"]
    other = [m for m in mults if m["kind"] != "Compound"]
    n_h = _n_h(smiles) if nuc == "1H" else None
    total = sum(float(m.get("integral") or 0) for m in comp)
    scale = (n_h / total) if (n_h and total) else 1.0

    ref = info.get("ref_shift")
    ref_txt = (f"referenced {ref[0]:.3f} -> {ref[1]:.3f} ppm" if isinstance(ref, list)
               and len(ref) == 2 and ref[0] is not None else "reference as applied by Mnova")
    lines = [(f"{nuc} NMR ({freq:.0f} MHz, {used}) processed in MestReNova: Advised Processing; "
              f"autophase (ph0 {float(info.get('ph0') or 0):.1f}, ph1 "
              f"{float(info.get('ph1') or 0):.1f}); {info.get('bc') or 'Whittaker'} baseline "
              f"(auto); {ref_txt}{shift_note}.")]
    lines += [f"steps: {'; '.join(info.get('steps') or [])}"]
    if chk:
        lines.append("checks:")
        lines += [f"  - {c}" for c in chk]
    lines.append(f"multiplets (Mnova automatic analysis), compound: {len(comp)}; integrals "
                 + (f"scaled to {n_h:.0f} H from the SMILES" if n_h else
                    "relative (Mnova normalisation; give smiles to scale to the H count)"))
    lines.append(f"  {'shift':>7} {'range':>13}  {'mult':<5} {'J (Hz)':<22} {'int':>6}")
    for m in sorted(comp, key=lambda m: -m["delta"]):
        js = ", ".join(f"{j:.1f}" for j in (m.get("j") or []))
        lo, hi = sorted((m["to"], m["from"]))
        lines.append(f"  {m['delta']:7.3f} {hi:6.2f}-{lo:<6.2f}  {m.get('category') or '?':<5} "
                     f"{js:<22} {float(m.get('integral') or 0) * scale:6.2f}"
                     + ("  (signal Mnova's multiplet analysis skipped; check it)" if m.get("uncovered") else ""))
    if other:
        lines.append("solvent / impurity multiplets (Mnova classification): " + "; ".join(
            f"{m['delta']:.2f} {m['kind'].lower()}" for m in sorted(other, key=lambda m: -m["delta"])))
    if info.get("jacs"):
        lines.append(f"Mnova JACS report: {info['jacs'].strip()}")
    if info.get("saved"):
        lines.append(f"processed document: {info['saved']} (open it in MestReNova to inspect or touch up by hand"
                     + ("; it carries Mnova's solvent reference, not the re-reference above)"
                        if shift_note else ")"))
    png = keep / "spectrum.png"
    _plot(x, y, mults, f"{Path(path).resolve().name}: {nuc}, {used}", png)
    return "\n".join(lines), png


# ---------------------------------------------------------------------------------------------
# Fallback: our own nmrglue pipeline


def process_nmrglue(path: str, smiles: str | None = None, processed: bool = True
                    ) -> tuple[str, Path]:
    from claude_chemistry.spectra.peaks import analyse, load_any, plot, report

    n_h = _n_h(smiles)
    spec = load_any(path, prefer_processed=processed)
    spec, regs, ref, sigma = analyse(spec, n_h if spec.nucleus == "1H" else None)
    png = _plot_dir() / f"{Path(path).name}-{spec.nucleus}-{time.strftime('%H%M%S')}.png"
    plot(spec, regs, png)
    return report(spec, regs, ref, sigma, n_h if spec.nucleus == "1H" else None), png


def process(path: str, smiles: str | None = None, solvent: str | None = None,
            ref_from: float | None = None, ref_to: float | None = None) -> tuple[str, Path]:
    from claude_chemistry.tools.mnova import mnova_exe

    if mnova_exe() is not None:
        return process_mnova(path, smiles, solvent, ref_from, ref_to)
    text, png = process_nmrglue(path, smiles, processed=False)
    return ("MestReNova is not installed; processed with the nmrglue fallback (first-order "
            "multiplets, less robust phasing and baseline).\n" + text), png


@tool(
    "nmr_process",
    "Process a raw NMR dataset on this computer in MestReNova and return its automated "
    "analysis. Always use this to process NMR data; do not write your own FT/phase/baseline "
    "code. Pipeline: Advised Processing -> automatic phase -> full-auto Whittaker baseline -> "
    "reference by solvent -> GSD peak picking, peak classification, automatic multiplets. "
    "`path`: Bruker experiment folder or fid file, JEOL .jdf, Varian fid, Mnova document. "
    "The report includes checks (TMS vs solvent reference; header solvent vs the residual "
    "peaks seen). To touch up, call again with `solvent` (if the header is wrong) and/or "
    "`reference_from`/`reference_to` (ppm; move the peak at reference_from to reference_to). "
    "Give `smiles` to scale 1H integrals to the H count.",
    {"type": "object", "properties": {"path": {"type": "string"},
                                      "smiles": {"type": "string"},
                                      "solvent": {"type": "string"},
                                      "reference_from": {"type": "number"},
                                      "reference_to": {"type": "number"}},
     "required": ["path"]},
)
async def nmr_process(args: dict[str, Any]) -> dict[str, Any]:
    try:
        text, png = await asyncio.to_thread(
            process, args["path"], args.get("smiles"), args.get("solvent"),
            args.get("reference_from"), args.get("reference_to"))
        return {"content": [{"type": "text", "text": text + f"\nplot: {png}"}]}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"ERROR: {type(e).__name__}: {e}"}],
                "is_error": True}
