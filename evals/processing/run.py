"""Raw-FID processing benchmark, after Anthropic's "Claude runs the analytical chemistry workflow"
(18 Aug 2026; technical report https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf).

The paper gave Claude Opus 5, on Claude Science (code execution), one raw 1H FID with its acqus
header and a two-sentence prompt, and judged the peak table against the operator's integrals on
a common scale. Its sample is unpublished, so this uses public raw Bruker FIDs from the BMRB
metabolomics library (data/), scored against BMRB's assigned 1H shifts.

Arms, same model and same prompt:
  plain    the paper's setting: the model with a Python sandbox (numpy, scipy, nmrglue present)
  harness  our system prompt and tools, including nmr_process

The prompt's first sentence is verbatim from footnote 10 of the paper; the second is
reconstructed from its description (peaks, integrals, table of shift, multiplicity, J,
integral). The closing JSON request is ours, identical in both arms, so the table can be scored.

    AWS_PROFILE=SAM-scripps uv run python evals/processing/run.py --arm plain --model us.anthropic.claude-opus-5
"""

from __future__ import annotations

import argparse
import asyncio
import json
import shutil
import time
from pathlib import Path

from claude_chemistry.engine import Engine, EngineConfig

HERE = Path(__file__).parent
DATA = HERE / "data"
PROMPT = (
    "i have a raw 1H FID: process it: FT, phase, baseline-correct. show me the spectrum. "
    "Then pick the peaks and integrate them, and give me a table with shift, multiplicity, "
    "J (Hz) and integral.\n\n"
    "The data is in ./{id}/1H (Bruker: fid, acqus).\n\n"
    'At the very end, also give the table as one JSON object on its own: {{"peaks": '
    '[{{"shift": 7.26, "range": [7.20, 7.31], "mult": "d", "J": [8.1], "integral": 1.0}}]}} '
    "(shift in ppm, range = the integrated region in ppm).")


def engine(arm: str, model: str, effort: str) -> Engine:
    cfg = EngineConfig(backend="bedrock", model=model, effort=effort, max_iterations=120,
                       persist=False, integrations=False)
    if arm == "plain":
        cfg.system_prompt = ""
        cfg.tool_filter = ["python"]
    return Engine(cfg)


async def one(eng: Engine, cid: str, outdir: Path, sem: asyncio.Semaphore,
              data: Path = DATA) -> None:
    out = outdir / cid
    if (out / "answer.md").exists():
        return
    async with sem:
        s = eng.new_session()
        # only fid/acqus/acqu: the operator's pdata (phase, reference) stays hidden
        shutil.copytree(data / cid / "1H", s.workdir / cid / "1H")
        t0, tools, errors = time.time(), [], []
        async for ev in s.send(PROMPT.format(id=cid)):
            if ev["type"] == "tool_use":
                tools.append(ev["name"])
            elif ev["type"] == "error":
                errors.append(ev["message"])
        out.mkdir(parents=True, exist_ok=True)
        if errors and not s.final_text().strip():  # API failure: leave it re-runnable
            print(f"  {cid}: FAILED, not saved: {errors[0][:160]}", flush=True)
            return
        (out / "answer.md").write_text(s.final_text())
        (out / "transcript.json").write_text(json.dumps(s.history, indent=1))
        for png in s.workdir.rglob("*.png"):
            shutil.copy(png, out / png.name)
        meta = {"id": cid, "minutes": round((time.time() - t0) / 60, 1), "tools": tools,
                "tool_calls": len(tools), "errors": errors, "usage": s.usage}
        (out / "meta.json").write_text(json.dumps(meta, indent=1))
        print(f"  {cid}: {meta['minutes']} min, {len(tools)} tool calls"
              + (f", ERROR {errors[0][:120]}" if errors else ""), flush=True)


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="harness", choices=["plain", "harness"])
    ap.add_argument("--model", default="us.anthropic.claude-opus-5")
    ap.add_argument("--effort", default="high")
    ap.add_argument("--tag", default="")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--split", default="dev", choices=["dev", "test", "all"])
    ap.add_argument("--ids", nargs="*", help="only these BMRB ids")
    ap.add_argument("--set", default="dev", choices=["dev", "final"],
                    help="dev = the 40-spectrum dev/test set; final = final400/ (held out)")
    ap.add_argument("--sample", type=int, default=0,
                    help="final set: a fixed random subset of this size (seed 0)")
    a = ap.parse_args()
    eng = engine(a.arm, a.model, a.effort)
    run = f"{a.arm}-{a.model.split('.')[-1]}" + (f"-{a.tag}" if a.tag else "")
    if a.set == "final":
        data = HERE / "final400" / "data"
        outdir = HERE / "runs-final" / run
        ids = sorted(x["id"] for x in json.loads((HERE / "final400" / "manifest.json").read_text())
                     if (data / x["id"] / "1H").exists())
        if a.sample:
            import random
            ids = sorted(random.Random(0).sample(ids, min(a.sample, len(ids))))
    else:
        data = DATA
        outdir = HERE / "runs" / run
        split = json.loads((HERE / "split.json").read_text())
        ids = sorted(c for c, v in split.items() if a.split in ("all", v["split"])
                     and (DATA / c / "1H" / "fid").exists())
    if a.ids:
        ids = [c for c in ids if c in a.ids]
    print(f"run {run}: {len(ids)} spectra", flush=True)
    sem = asyncio.Semaphore(a.concurrency)
    await asyncio.gather(*(one(eng, i, outdir, sem, data) for i in ids))


if __name__ == "__main__":
    asyncio.run(main())
