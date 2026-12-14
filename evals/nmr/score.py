"""Score forward NMR predictions the way Anthropic's June 2026 white paper describes.

Protocol ("Making Claude a chemist", Kamber, 5 Jun 2026, Evaluation section):
- Expand every signal into atoms (a 2H doublet is two 1H atoms; a "(2C)" line two 13C atoms).
- Match predicted atoms to experimental atoms one-to-one by minimum |delta| (Hungarian).
- 1H multiplets reported as ranges wider than 0.3 ppm are dropped from the shift error (MAE,
  RMSE, median) but kept for multiplicity.
- Headline: fraction of experimental atoms within +/-0.20 ppm (1H) or +/-1.0 ppm (13C), over a
  fixed denominator of all experimental atoms, so a missing prediction counts as a miss.
- Multiplicity: exact / lenient (experiment "m", prediction concrete) / wrong / missing.
- J: experimental J values paired to the matched signal's predicted J values.

Our choices where the paper is silent (stated so the numbers can be audited):
- A narrow range (<= 0.3 ppm) is matched at its midpoint.
- For a wide range, the tolerance test uses distance to the interval (0 if inside).
- J values are paired within a signal by sorted order after greedy nearest matching.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.optimize import linear_sum_assignment

TOL = {"h1": 0.20, "c13": 1.0}
WIDE = 0.3


@dataclass
class Atom:
    center: float
    lo: float
    hi: float
    sig: int  # signal index
    mult: str = ""
    J: tuple[float, ...] = ()

    @property
    def wide(self) -> bool:
        return self.hi - self.lo > WIDE

    def dist(self, x: float) -> float:
        if self.lo <= x <= self.hi:
            return 0.0
        return min(abs(x - self.lo), abs(x - self.hi))


def _num(x: Any) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def expand(signals: list[dict[str, Any]], nucleus: str) -> list[Atom]:
    atoms: list[Atom] = []
    for i, s in enumerate(signals or []):
        rng = s.get("range")
        shift = _num(s.get("shift"))
        if rng and len(rng) == 2 and None not in (_num(rng[0]), _num(rng[1])):
            lo, hi = sorted((float(rng[0]), float(rng[1])))
        elif shift is not None:
            lo = hi = shift
        else:
            continue
        n = s.get("nH") if nucleus == "h1" else s.get("nC", 1)
        try:
            n = max(1, int(round(float(n or 1))))
        except (TypeError, ValueError):
            n = 1
        J = tuple(float(j) for j in (s.get("J") or []) if _num(j) is not None)
        for _ in range(n):
            atoms.append(Atom((lo + hi) / 2, lo, hi, i, norm_mult(s.get("mult", "")), J))
    return atoms


def norm_mult(m: Any) -> str:
    m = str(m or "").lower().strip()
    m = re.sub(r"\b(br|broad|app|apparent)\b\.?", "", m).strip()
    m = m.replace("multiplet", "m").replace("singlet", "s").replace("doublet", "d")
    m = m.replace("triplet", "t").replace("quartet", "q")
    m = re.sub(r"[^a-z]", "", m)
    return m or "?"


def match(exp: list[Atom], pred: list[Atom]) -> list[tuple[int, int]]:
    if not exp or not pred:
        return []
    cost = np.array([[abs(e.center - p.center) for p in pred] for e in exp])
    r, c = linear_sum_assignment(cost)
    return list(zip(r.tolist(), c.tolist(), strict=True))


def score_nucleus(exp_sig: list[dict], pred_sig: list[dict], nucleus: str) -> dict[str, Any]:
    exp, pred = expand(exp_sig, nucleus), expand(pred_sig, nucleus)
    pairs = match(exp, pred)
    tol = TOL[nucleus]
    errs, signed, within = [], [], 0
    matched = {}
    for ei, pi in pairs:
        e, p = exp[ei], pred[pi]
        matched[ei] = pi
        if e.dist(p.center) <= tol:
            within += 1
        if not e.wide:
            errs.append(abs(e.center - p.center))
            signed.append(p.center - e.center)
    out: dict[str, Any] = {
        "n_exp": len(exp), "n_pred": len(pred), "n_matched": len(pairs),
        "within": within, "abs_err": errs, "signed": signed,
    }
    if nucleus == "h1":
        cats = {"exact": 0, "lenient": 0, "wrong": 0, "missing": 0}
        for ei, e in enumerate(exp):
            if ei not in matched:
                cats["missing"] += 1
                continue
            pm = pred[matched[ei]].mult
            if pm == e.mult:
                cats["exact"] += 1
            elif e.mult == "m" and pm != "m":
                cats["lenient"] += 1
            else:
                cats["wrong"] += 1
        out["mult"] = cats
        # J: once per experimental signal, using the predicted signal most of its atoms matched
        dj = []
        seen = set()
        for ei, e in enumerate(exp):
            if e.sig in seen or not e.J or ei not in matched:
                continue
            seen.add(e.sig)
            pj = list(pred[matched[ei]].J)
            for j in sorted(e.J):
                if not pj:
                    break
                k = min(range(len(pj)), key=lambda i: abs(pj[i] - j))
                dj.append(abs(pj.pop(k) - j))
        out["dJ"] = dj
        out["n_J_exp"] = sum(len(s.get("J") or []) for s in exp_sig)
    return out


def extract_json(text: str) -> dict[str, Any] | None:
    """Last ```json block (or last {...} with h1/c13 keys) in a model answer."""
    blocks = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    for b in reversed(blocks):
        try:
            d = json.loads(b)
            if "h1" in d or "c13" in d:
                return d
        except json.JSONDecodeError:
            continue
    i = text.rfind('{"h1"')
    if i >= 0:
        try:
            return json.JSONDecoder().raw_decode(text[i:])[0]
        except json.JSONDecodeError:
            return None
    return None


def aggregate(per: list[dict[str, Any]]) -> dict[str, Any]:
    """Pool per-compound results (one replicate) into headline metrics."""
    res: dict[str, Any] = {}
    for nuc in ("h1", "c13"):
        rows = [p[nuc] for p in per]
        errs = np.array([e for r in rows for e in r["abs_err"]] or [np.nan])
        n_exp = sum(r["n_exp"] for r in rows)
        res[nuc] = {
            "MAE": float(np.nanmean(errs)), "RMSE": float(np.sqrt(np.nanmean(errs**2))),
            "median": float(np.nanmedian(errs)),
            "within_pct": 100 * sum(r["within"] for r in rows) / max(1, n_exp),
            "n_exp": n_exp, "n_matched": sum(r["n_matched"] for r in rows),
            "bias": float(np.nanmean([s for r in rows for s in r["signed"]] or [np.nan])),
        }
    m = {k: sum(p["h1"]["mult"][k] for p in per) for k in ("exact", "lenient", "wrong", "missing")}
    tot = sum(m.values())
    res["mult"] = {k: 100 * v / max(1, tot) for k, v in m.items()}
    dj = np.array([d for p in per for d in p["h1"]["dJ"]] or [np.nan])
    res["J"] = {"mean_abs": float(np.nanmean(dj)), "within_0.5Hz_pct": float(100 * np.nanmean(dj <= 0.5)),
                "n_pairs": int(np.sum(~np.isnan(dj)))}
    return res


def score_record(rec: dict[str, Any], pred: dict[str, Any] | None) -> dict[str, Any]:
    pred = pred or {}
    return {"id": rec["id"], "class": rec.get("class"),
            "h1": score_nucleus(rec["h1"], pred.get("h1") or [], "h1"),
            "c13": score_nucleus(rec["c13"], pred.get("c13") or [], "c13"),
            "parsed": bool(pred)}
