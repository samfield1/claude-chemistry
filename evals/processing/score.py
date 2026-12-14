"""Score raw-FID peak tables against BMRB's assigned 1H shifts.

Like the paper's comparison with the operator's integral regions: each reported peak claims a
region; the truth H inside it (BMRB assigned shifts, one entry per proton) set its true count.
Integrals are compared after one least-squares scale factor (the "common scale"), because a
raw spectrum has no absolute H count.

Metrics per spectrum:
  found    fraction of assigned protons that fall in some reported region (±0.02 ppm slack)
  int_err  mean |scaled integral - true H| over reported peaks that contain assigned protons
  ≤0.1 H   share of those peaks within 0.1 H (the paper reported agreement within 0.08 H)
  ref      median signed shift offset, reported centre minus nearest assigned shift (ppm)
  extra    reported peaks with no assigned proton (solvent, water, OH, impurities, artefacts)

    uv run python evals/processing/score.py
"""

from __future__ import annotations

import json
import re
import statistics
from pathlib import Path

HERE = Path(__file__).parent
SLACK = 0.02


FINAL = HERE / "final400"


def truth(cid: str) -> list[tuple[float, float]]:
    if (FINAL / "data" / cid / "truth.json").exists():
        return truth_final(cid)
    return truth_bmrb(cid)


def truth_final(cid: str) -> list[tuple[float, float]]:
    """final400 references (BMRB/nmrshiftdb2 atoms, SI lines, shift tables): (shift, nH); an SI
    range "3.50-3.41 (m, 2H)" spreads its nH across its width, so a region covering part of it
    gets that share."""
    t = json.loads((FINAL / "data" / cid / "truth.json").read_text())
    out: list[tuple[float, float]] = []
    for sig in t["signals"]:
        nh = float(sig.get("nH") or 0)
        if sig.get("shift") is not None:
            out.append((float(sig["shift"]), nh))
        elif sig.get("range"):
            lo, hi = sorted(map(float, sig["range"]))
            k = max(2, round((hi - lo) / 0.01) + 1)
            out += [(lo + i * (hi - lo) / (k - 1), nh / k) for i in range(k)]
    return out


def truth_bmrb(cid: str) -> list[tuple[float, float]]:
    """(shift, weight) per assigned H. BMRB gives an atom in an overlapped envelope one row per
    candidate shift (ambiguity code 4), so each atom's weight of 1 is split over its rows."""
    s = (HERE / "data" / cid / f"{cid}.str").read_text()
    i = s.find("_Atom_chem_shift.")
    blk = s[i:s.find("stop_", i)]
    cols = [x.strip() for x in blk.splitlines() if x.strip().startswith("_Atom_chem_shift.")]
    it, iv = cols.index("_Atom_chem_shift.Atom_type"), cols.index("_Atom_chem_shift.Val")
    ia = cols.index("_Atom_chem_shift.Atom_ID")
    rows = [x.split() for x in blk.splitlines()
            if x.strip() and not x.strip().startswith(("_", "loop_"))]
    by_atom: dict[str, list[float]] = {}
    for r in rows:
        if len(r) > iv and r[it] == "H":
            by_atom.setdefault(r[ia], []).append(float(r[iv]))
    return [(v, 1 / len(vs)) for vs in by_atom.values() for v in vs]


def peaks(text: str) -> list[dict] | None:
    for m in reversed(list(re.finditer(r'\{\s*"peaks"', text))):
        depth = 0
        for j in range(m.start(), len(text)):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            if depth == 0:
                try:
                    return json.loads(text[m.start():j + 1])["peaks"]
                except (json.JSONDecodeError, KeyError):
                    break
    return None


def region(p: dict) -> tuple[float, float]:
    r = p.get("range")
    if isinstance(r, list) and len(r) == 2 and all(isinstance(x, int | float) for x in r):
        lo, hi = sorted(r)
    else:
        lo = hi = float(p["shift"])
    return lo - SLACK, hi + SLACK


def score(cid: str, pred: list[dict]) -> dict:
    tr = truth(cid)
    n_h = sum(w for _, w in tr)
    regs = [region(p) for p in pred]
    counts = [0.0] * len(pred)
    found = 0.0
    for t, w in tr:
        hits = [i for i, (lo, hi) in enumerate(regs) if lo <= t <= hi]
        if hits:  # the region whose centre is closest
            counts[min(hits, key=lambda i: abs((regs[i][0] + regs[i][1]) / 2 - t))] += w
            found += w
    pairs = [(float(p.get("integral") or 0), c) for p, c in zip(pred, counts, strict=True)
             if c > 0]
    num = sum(a * c for a, c in pairs)
    den = sum(a * a for a, _ in pairs)
    k = num / den if den else 0.0
    errs = [abs(k * a - c) for a, c in pairs]
    offs = [float(p["shift"]) - min((t for t, _ in tr), key=lambda t: abs(t - float(p["shift"])))
            for p, c in zip(pred, counts, strict=True) if c > 0]
    return {"id": cid, "n_true_H": n_h, "found": found / n_h,
            "n_peaks": len(pred), "matched_peaks": len(pairs),
            "int_err": statistics.mean(errs) if errs else None,
            "within_0.1": sum(e <= 0.1 for e in errs) / len(errs) if errs else None,
            "ref": statistics.median(offs) if offs else None,
            "extra": sum(1 for c in counts if c == 0)}


#: Bedrock on-demand $/Mtok (input, output, cache read, cache write); same as first-party list.
PRICE = {"opus-5-5": (4, 20, 0.4, 5), "opus-5": (5, 25, 0.5, 6.25),
         "opus-4": (5, 25, 0.5, 6.25), "sonnet": (2, 10, 0.2, 2.5)}


def cost(run: str, u: dict) -> float:
    key = next((k for k in PRICE if k in run), "opus-5")
    pi, po, pr, pw = PRICE[key]
    return (u.get("input_tokens", 0) * pi + u.get("output_tokens", 0) * po
            + u.get("cache_read_input_tokens", 0) * pr
            + u.get("cache_creation_input_tokens", 0) * pw) / 1e6


def sample_ids(n: int) -> set[str]:
    """The same seed-0 subset `run.py --sample n` selects, so arms that ran different numbers
    of spectra are still scored on identical ids. Without this the harness arm's 225 finished
    ids would be averaged against the plain arm's 120 and called a comparison."""
    import random
    data = FINAL / "data"
    ids = sorted(x["id"] for x in json.loads((FINAL / "manifest.json").read_text())
                 if (data / x["id"] / "1H").exists())
    return set(random.Random(0).sample(ids, min(n, len(ids))))


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=0,
                    help="restrict every run to the seed-0 subset of this size (final set)")
    ap.add_argument("--ids", default="", help="comma-separated ids, overrides --sample")
    a = ap.parse_args()
    keep: set[str] | None = None
    if a.ids:
        keep = set(a.ids.split(","))
    elif a.sample:
        keep = sample_ids(a.sample)
    if keep:
        print(f"scoring the matched subset: {len(keep)} ids\n")
    split = json.loads((HERE / "split.json").read_text())
    if (FINAL / "manifest.json").exists():
        for x in json.loads((FINAL / "manifest.json").read_text()):
            split[x["id"]] = {"solvent": x["solvent"], "split": "final",
                              "truth": x.get("truth_type", "?")}
    head = ("| run | split | group | spectra | H found | integral err (H) | ≤0.1 H | |ref| (ppm) "
            "| extra peaks | tool calls | min | $/spectrum |")
    lines = [head, "|---" * 12 + "|"]
    runs = [r for top in ("runs", "runs-final") if (HERE / top).exists()
            for r in sorted((HERE / top).iterdir())]
    for run in runs:
        groups: dict[tuple[str, str], list[dict]] = {}
        for d in sorted(run.iterdir()):
            if not (d / "meta.json").exists():
                continue
            if keep is not None and d.name not in keep:
                continue
            meta = json.loads((d / "meta.json").read_text())
            info = split.get(d.name, {"solvent": "?", "split": "?"})
            pred = peaks((d / "answer.md").read_text())
            r = score(d.name, pred) if pred else {"id": d.name, "missing": True}
            r.update(calls=meta["tool_calls"], minutes=meta["minutes"],
                     cost=cost(run.name, meta.get("usage", {})))
            if pred:
                print(f"{run.name:40} {d.name} {info['solvent']:8} found {r['found']:.0%}  "
                      f"int_err {r['int_err'] or 0:.2f}  ref {r['ref'] or 0:+.3f}  "
                      f"extra {r['extra']}  ${r['cost']:.2f}")
            keys = [(info["split"], info["solvent"]), (info["split"], "all")]
            if "truth" in info:
                keys.append((info["split"], f"truth:{info['truth']}"))
            for key in keys:
                groups.setdefault(key, []).append(r)
        for (sp, solv), rows in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1] != "all",
                                                                       kv[0][1])):
            ok = [r for r in rows if not r.get("missing")]

            def avg(key: str, ok: list[dict] = ok, f=lambda v: v) -> float:
                vals = [f(r[key]) for r in ok if r.get(key) is not None]
                return statistics.mean(vals) if vals else float("nan")
            n = len(rows)
            lines.append(
                f"| {run.name} | {sp} | {solv} | {len(ok)}/{n} | {avg('found'):.0%} "
                f"| {avg('int_err'):.2f} | {avg('within_0.1'):.0%} | {avg('ref', f=abs):.3f} "
                f"| {avg('extra'):.1f} | {sum(r['calls'] for r in rows) / n:.0f} "
                f"| {sum(r['minutes'] for r in rows) / n:.1f} "
                f"| {sum(r['cost'] for r in rows) / n:.2f} |")
    note = (f"\nMatched subset: the seed-0 sample of {len(keep)} ids that both arms ran.\n"
            if keep else "\n")
    (HERE / "RESULTS.md").write_text("# Raw-FID processing benchmark\n" + note + "\n"
                                     + "\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
