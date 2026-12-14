"""Inverse NMR benchmark (spectra + HRMS -> structure), the white paper's second task.

    uv run python evals/nmr/run_inverse.py --arm harness --reps 3

Only the 8 targets whose spectra are in the four cited preprints are runnable (Q6, Q7, Q10-Q15;
see data/CURATION.md). Each answer gives up to three ranked SMILES. Stereochemistry is excluded,
as in the paper, so a candidate is correct when its InChIKey connectivity block matches.
Paper reference (Opus 4.7, Figure 9) on these 8: 21/24 attempts correct.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path

from rdkit import Chem

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from run_forward import V4_TOOLS, engine_for

# Spectra -> structure also gets the mass and consistency tools.
INVERSE_TOOLS = [*V4_TOOLS, "formula_search", "hrms_check", "ms_assign", "si_check"]

PROMPT = """Identify the compound from its characterization data.

HRMS: {hrms}
¹H NMR ({solvent}): {h1}
¹³C NMR ({solvent}): {c13}
{sm}
Propose up to three candidate structures, ranked, most likely first. Stereochemistry is not \
required. End your answer with a ```json block: {{"candidates": ["SMILES1", "SMILES2", "SMILES3"]}}"""

SM_LINE = "The compound was made from this starting material: {sms}\n"


def conn_key(smi: str) -> str | None:
    m = Chem.MolFromSmiles(smi)
    return Chem.MolToInchiKey(m)[:14] if m else None


def parse(text: str) -> list[str]:
    for b in reversed(re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)):
        try:
            c = json.loads(b).get("candidates")
            if isinstance(c, list):
                return [str(x) for x in c][:3]
        except json.JSONDecodeError:
            continue
    return []


async def one(engine, rec, rep, outdir, sem):
    path = outdir / f"{rec['id']}_r{rep}.json"
    if path.exists():
        return json.loads(path.read_text())
    sm = SM_LINE.format(sms=", ".join(rec["sm_smiles"])) if rec.get("sm_smiles") else ""
    prompt = PROMPT.format(hrms=rec["hrms"], solvent=rec["solvent"], h1=rec["raw_1h"],
                           c13=rec["raw_13c"], sm=sm)
    async with sem:
        t0 = time.time()
        s = engine.new_session()
        errors = []
        async for ev in s.send(prompt):
            if ev["type"] == "error":
                errors.append(ev["message"])
        cands = parse(s.final_text())
        target = conn_key(rec["smiles"])
        keys = [conn_key(c) for c in cands]
        out = {"id": rec["id"], "rep": rep, "seconds": round(time.time() - t0, 1),
               "candidates": cands, "top1": bool(keys) and keys[0] == target,
               "top3": target in keys, "errors": errors, "usage": s.usage,
               "text": s.final_text()}
    if errors and not cands:
        print(f"  {rec['id']} r{rep} ERROR {errors[-1][:150]}", flush=True)
        return out
    path.write_text(json.dumps(out, indent=1))
    print(f"  {rec['id']} r{rep} top1={out['top1']} top3={out['top3']} {out['seconds']}s",
          flush=True)
    return out


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="harness")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--model", default=None)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--tag", default="")
    ap.add_argument("--concurrency", type=int, default=4)
    a = ap.parse_args()
    recs = [json.loads(line) for line in open(HERE / "data" / "inverse.jsonl")]
    recs = [r for r in recs if r.get("raw_1h")]
    engine = engine_for(a.arm, a.model, a.effort, INVERSE_TOOLS)
    model = engine.cfg.resolved_model()
    run = f"inverse-{a.arm}-{model.split('.')[-1]}" + (f"-{a.tag}" if a.tag else "")
    outdir = HERE / "runs" / run
    outdir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(a.concurrency)
    res = await asyncio.gather(*(one(engine, r, k, outdir, sem)
                                 for k in range(1, a.reps + 1) for r in recs))
    ok = [r for r in res if not (r["errors"] and not r["candidates"])]
    t1 = sum(r["top1"] for r in ok)
    t3 = sum(r["top3"] for r in ok)
    line = (f"| {time.strftime('%Y-%m-%d %H:%M')} | {run} | {len(ok)}/{len(res)} | "
            f"{t1}/{len(ok)} | {t3}/{len(ok)} |\n")
    res_md = HERE / "RESULTS-inverse.md"
    if not res_md.exists():
        res_md.write_text("# Inverse NMR benchmark — run log\n\n8 targets with data (Q6, Q7, "
                          "Q10-Q15). Paper: Opus 4.7 top-1 21/24 on these.\n\n"
                          "| when | run | attempts ok | top-1 | top-3 |\n|---|---|---|---|---|\n"
                          "| paper | Opus 4.7 (reference) | 24/24 | 21/24 | |\n")
    with res_md.open("a") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    asyncio.run(main())
