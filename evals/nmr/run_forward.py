"""Run the forward NMR benchmark (structure -> 1H/13C) for one arm and score it.

    uv run python evals/nmr/run_forward.py --arm baseline --reps 3
    uv run python evals/nmr/run_forward.py --arm harness --reps 3 --tag v2-hose

Arms:
    baseline  the white paper's protocol as stated: one user message, no system prompt, no
              tools, no thinking config. The control.
    harness   claude-chemistry: operating prompt + NMR skill prompt, RDKit/NMR tools, a local
              python tool, adaptive thinking.
Both arms receive the identical user message (PROMPT below).

Results: evals/nmr/runs/<run>/ (raw answers, per-compound scores, summary.json) and one row
appended to evals/nmr/RESULTS.md.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from score import aggregate, extract_json, score_record

from claude_chemistry.engine import Engine, EngineConfig, default_system_prompt

PROMPT = """Predict the ¹H and ¹³C NMR spectra of this compound in {solvent}.

SMILES: {smiles}

For ¹H give each signal's chemical shift (ppm), multiplicity, coupling constants J (Hz) where \
applicable, and integration. For ¹³C give each chemical shift (ppm). Report the spectra as they \
would appear in the experimental section of a paper.

End your answer with the prediction as a single ```json block of the form
{{"h1": [{{"shift": 7.21, "mult": "d", "J": [8.4], "nH": 2}}, {{"range": [1.20, 1.45], "mult": "m", "nH": 4}}],
 "c13": [{{"shift": 165.2, "nC": 1}}]}}
Use "range" instead of "shift" only for a multiplet reported as a range. Use "nC" > 1 only for \
symmetry-equivalent carbons that give one line."""


ML_OVERRIDE = """

## This task, overriding the forward-prediction budget in the NMR section

For every forward prediction in this session, call `nmr_predict_ml` (Simply2D) as well as
`nmr_environments`, on the whole molecule, before you answer. It is a trained model on
experimental shifts, not an increment scheme, and on this benchmark it is more accurate on 13C
than reasoned values alone. Treat its 13C numbers as the starting point and move off them only
where you can name the effect it cannot see -- it is stereo-blind, so axial/equatorial,
syn/anti and other 3D effects are still yours to add. For 1H your own reasoning stays primary.
"""

V4_TOOLS = ["identity", "stereocenters", "ring_relationship", "compare",
            "enumerate_stereoisomers", "substructure", "show_structure",
            "nmr_shift_lookup", "nmr_environments", "python"]


def engine_for(arm: str, model: str | None, effort: str,
               tools: list[str] | None = None) -> Engine:
    if arm == "baseline":
        cfg = EngineConfig(model=model, system_prompt="", tools=False, thinking=False,
                           max_tokens=16000)
    elif arm == "harness":
        cfg = EngineConfig(model=model, effort=effort,
                           system_prompt=default_system_prompt())
    elif arm == "harness-ml":
        # Same as `harness`, plus one instruction that overrides the "nmr_environments and
        # nothing else" budget in nmr.md. The first harness+Simply2D run called
        # nmr_predict_ml once in 60 attempts: with the tool merely available, the prompt's own
        # budget rule wins. This arm measures the tool, not the model's willingness to reach
        # for it. nmr.md itself is left alone so the synthesis runs keep one prompt.
        cfg = EngineConfig(model=model, effort=effort,
                           system_prompt=default_system_prompt() + ML_OVERRIDE)
    elif arm == "harness-nothink":  # our prompt and tools, thinking off as in the paper
        cfg = EngineConfig(model=model, effort=effort, thinking=False,
                           system_prompt=default_system_prompt())
    elif arm == "thinking-only":
        cfg = EngineConfig(model=model, effort=effort, system_prompt="", tools=False)
    else:
        raise SystemExit(f"unknown arm {arm}")
    cfg.persist = False
    cfg.integrations = False  # pin the tool set: the eval measures the NMR method
    if cfg.tools:  # the tool list as of harness v4, so new tools do not change the arm
        cfg.tool_filter = list(tools or V4_TOOLS)
    return Engine(cfg)


async def one(engine: Engine, rec: dict, rep: int, outdir: Path, sem: asyncio.Semaphore) -> dict:
    path = outdir / f"{rec['id']}_r{rep}.json"
    if path.exists():
        return json.loads(path.read_text())
    async with sem:
        t0 = time.time()
        s = engine.new_session()
        errors, tools_used = [], []
        async for ev in s.send(PROMPT.format(solvent=rec["solvent"], smiles=rec["smiles"])):
            if ev["type"] == "error":
                errors.append(ev["message"])
            elif ev["type"] == "tool_use":
                tools_used.append(ev["name"])
        text = s.final_text()
        pred = extract_json(text)
        out = {"id": rec["id"], "rep": rep, "seconds": round(time.time() - t0, 1),
               "usage": s.usage, "tools": tools_used, "errors": errors,
               "text": text, "pred": pred, "score": score_record(rec, pred)}
        if errors and not pred:
            print(f"  {rec['id']} r{rep} ERROR {errors[-1][:200]}", flush=True)
            return out  # not cached, so a rerun retries it
        path.write_text(json.dumps(out, indent=1))
        h, c = out["score"]["h1"], out["score"]["c13"]
        print(f"  {rec['id']} r{rep} {out['seconds']:>6}s tools={len(tools_used):>2} "
              f"1H {h['within']}/{h['n_exp']}  13C {c['within']}/{c['n_exp']}"
              f"{'' if pred else '  UNPARSED'}", flush=True)
        return out


def fmt(agg: dict) -> str:
    h, c = agg["h1"], agg["c13"]
    return (f"1H MAE {h['MAE']:.3f} | 13C MAE {c['MAE']:.2f} | 1H ±0.2 {h['within_pct']:.1f}% "
            f"| 13C ±1.0 {c['within_pct']:.1f}% | mult exact {agg['mult']['exact']:.1f}% "
            f"| |ΔJ| {agg['J']['mean_abs']:.2f} Hz, ≤0.5 Hz {agg['J']['within_0.5Hz_pct']:.0f}%")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="harness")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--model", default=None)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--tag", default="")
    ap.add_argument("--only", default="", help="comma-separated ids")
    ap.add_argument("--concurrency", type=int, default=8)
    ap.add_argument("--data", default=str(HERE / "data" / "forward.jsonl"))
    ap.add_argument("--extra-tools", default="", help="comma-separated tools added to V4_TOOLS")
    a = ap.parse_args()

    recs = [json.loads(line) for line in open(a.data) if line.strip()]
    if a.only:
        keep = set(a.only.split(","))
        recs = [r for r in recs if r["id"] in keep]
    extra = [t for t in a.extra_tools.split(",") if t]
    engine = engine_for(a.arm, a.model, a.effort, [*V4_TOOLS, *extra] if extra else None)
    model = engine.cfg.resolved_model()
    stem = Path(a.data).stem
    run = (f"{a.arm}-{model.split('.')[-1]}" + ("" if stem == "forward" else f"-{stem}")
           + (f"-{a.tag}" if a.tag else ""))
    outdir = HERE / "runs" / run
    outdir.mkdir(parents=True, exist_ok=True)
    print(f"run {run}: {len(recs)} compounds x {a.reps} reps", flush=True)

    sem = asyncio.Semaphore(a.concurrency)
    results = await asyncio.gather(*(one(engine, r, k, outdir, sem)
                                     for k in range(1, a.reps + 1) for r in recs))
    reps = {}
    failed = [r for r in results if r["errors"] and not r["pred"]]
    bad_reps = {r["rep"] for r in failed}
    if failed:
        print(f"{len(failed)} API failures in reps {sorted(bad_reps)}; rerun to fill them in")
    for r in results:
        if r["rep"] not in bad_reps:
            reps.setdefault(r["rep"], []).append(r["score"])
    per_rep = {k: aggregate(v) for k, v in sorted(reps.items()) if len(v) == len(recs)}
    if not per_rep:
        print("no complete replicate; not summarizing")
        return
    keys = [("h1", "MAE"), ("c13", "MAE"), ("h1", "within_pct"), ("c13", "within_pct")]
    mean = {f"{n}_{m}": sum(p[n][m] for p in per_rep.values()) / len(per_rep) for n, m in keys}
    mean["mult_exact"] = sum(p["mult"]["exact"] for p in per_rep.values()) / len(per_rep)
    mean["J_mean_abs"] = sum(p["J"]["mean_abs"] for p in per_rep.values()) / len(per_rep)
    mean["J_within"] = sum(p["J"]["within_0.5Hz_pct"] for p in per_rep.values()) / len(per_rep)
    cost_in = sum(r["usage"]["input_tokens"] for r in results)
    cost_out = sum(r["usage"]["output_tokens"] for r in results)
    unparsed = sum(1 for r in results if not r["pred"] and r["rep"] in per_rep)
    summary = {"run": run, "arm": a.arm, "model": model, "effort": a.effort, "n": len(recs),
               "reps": len(per_rep), "per_rep": per_rep, "mean": mean,
               "tokens_in": cost_in, "tokens_out": cost_out, "unparsed": unparsed,
               "when": time.strftime("%Y-%m-%d %H:%M")}
    (outdir / "summary.json").write_text(json.dumps(summary, indent=1))
    for k, p in per_rep.items():
        print(f"rep {k}: {fmt(p)}")
    line = (f"| {summary['when']} | {run} | {len(recs)}x{len(per_rep)} | {mean['h1_MAE']:.3f} | "
            f"{mean['c13_MAE']:.2f} | {mean['h1_within_pct']:.1f} | {mean['c13_within_pct']:.1f} | "
            f"{mean['mult_exact']:.1f} | {mean['J_mean_abs']:.2f} / {mean['J_within']:.0f}% | "
            f"{unparsed} | {cost_in // 1000}k/{cost_out // 1000}k |\n")
    res = HERE / "RESULTS.md"
    if not res.exists():
        res.write_text(RESULTS_HEADER)
    with res.open("a") as f:
        f.write(line)
    print(line)


RESULTS_HEADER = """# Forward NMR benchmark — run log

Protocol and scorer: `evals/nmr/score.py`. Dataset: `evals/nmr/data/` (see CURATION.md).
Columns are means over replicates. Reference rows are read off Figures 2 and 4 of Anthropic's
"Making Claude a chemist" (5 Jun 2026), 20 compounds x 3 replicates.

| when | run | n x reps | 1H MAE | 13C MAE | 1H ±0.2 % | 13C ±1.0 % | mult exact % | J mean / ≤0.5 Hz | unparsed | tokens in/out |
|---|---|---|---|---|---|---|---|---|---|---|
| paper | Opus 4.7 (reference) | 20x3 | 0.079 | 1.38 | 91.2 | 65.9 | | ~0.5 / 80–84% | | |
| paper | Opus 4.6 (reference) | 20x3 | 0.113 | 1.68 | 82.0 | 59.1 | | ~0.5 / 80–84% | | |
| paper | Sonnet 4.6 (reference) | 20x3 | 0.145 | 2.15 | 82.3 | 49.5 | | ~0.5 / 80–84% | | |
| paper | MestReNova 17 (reference) | 20x1 | 0.150* | 1.48 | 52.4 | 58.2 | | 1.9–2.0 / 26–35% | | |
| paper | ChemDraw 25 (reference) | 20x1 | 0.143 | 2.11 | 75.8 | 47.6 | | 1.9–2.0 / 26–35% | | |
"""


if __name__ == "__main__":
    asyncio.run(main())
