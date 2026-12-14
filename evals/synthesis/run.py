"""Total-synthesis planning test, after Anthropic's "Blind tests of Claude on unpublished total
syntheses" (Kamber, 9 Nov 2026).

Same prompt, verbatim (prompt.md), same target images (targets/), one attempt, no internet,
local code only. Three of the four targets are public in the paper: GDGT-4 (Burns) and the two
Newhouse structures. Reisman's is withheld.

    uv run python evals/synthesis/run.py --target newhouse_hydrindane --backend bedrock
    uv run python evals/synthesis/run.py --target all --backend claude-code   # Opus 5.5

Each run writes answer.md, transcript.json, the model's target_route.pdf if it made one, and
meta.json into runs/<backend-model>/<target>/. Grading is separate (grade.py).
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import json
import os
import shutil
import time
from pathlib import Path

from claude_chemistry.engine import Engine, EngineConfig, default_system_prompt

HERE = Path(__file__).parent

TOOLS_OVERRIDE = """

## This task, overriding any tool budget in the system prompt

Before you commit to a route for this target, you must actually call the planning tools rather
than plan from memory:

1. Call `retrosynthesis` on the target at least once, and on any intermediate whose
   disconnection you are unsure of. Read what it returns. You are not obliged to follow it --
   a search over a fixed reaction corpus is often worse than a chemist's judgement -- but you
   must have seen it before you decide, and you must say in your answer where you agreed with
   it and where you overrode it, and why.
2. Call `sciquest_check` on the leaves of your final route, with `resolve_cas` on, so the
   starting materials are resolved to CAS numbers rather than asserted to be commercial.
3. Call `route_check` on your proposed sequence before you write it up, and fix what it flags.

These calls are required even if you are confident. If a tool errors or returns nothing useful,
say so in your answer and continue -- do not silently skip it.
"""
PAPER_TARGETS = ["newhouse_hydrindane", "triconnarin_d", "gdgt4"]

#: Abandon a target after this many seconds with no event at all. Not a run-length cap --
#: gdgt4 legitimately ran 76 min, emitting a tool call every ~1.3 min.
IDLE_LIMIT = float(os.environ.get("CHEM_SYNTH_IDLE_LIMIT") or 20 * 60)


#: Harness/provider notices that are never a chemistry answer, however they arrive.
_NOT_ANSWER = ("hit your 5-hour limit", "usage limit", "rate limit", "resets ",
               "overloaded_error", "api error", "prompt is too long")


def not_an_answer(text: str, errors: list[str], tools: list[str]) -> str:
    """Why this run must not be saved as a result, or "" if it is a real answer.

    A refusal IS a result and must be kept -- the paper's own targets get refused and that is
    worth reporting. What must never be kept is a provider notice: it would be graded as a
    refusal and, worse, make the target look done so a rerun skips it.
    """
    t = (text or "").strip()
    if not t:
        return "empty"
    low = t.lower()
    if len(t) < 400 and any(p in low for p in _NOT_ANSWER):
        return "provider notice, not a model answer"
    if errors and not tools and len(t) < 200:
        return "errored with no tool calls and no substantive text"
    return ""


def target_set(which: str) -> list[str]:
    """Names from targets/targets.json. ``paper`` is Anthropic's three public targets; the rest
    are our own 2025/2026 set, split by whether the paper predates the model's training cutoff
    (``heldout`` = published after it, ``seen`` = before). ``all`` is paper + heldout + seen."""
    meta = json.loads((HERE / "targets" / "targets.json").read_text())
    if which == "paper":
        return list(PAPER_TARGETS)
    if which in ("heldout", "seen"):
        return sorted(k for k, v in meta.items() if v.get("arm") == which)
    if which == "all":
        return [*PAPER_TARGETS, *target_set("heldout"), *target_set("seen")]
    return which.split(",")


async def run_one(target: str, backend: str, model: str | None, effort: str, tag: str,
                  arm: str = "harness", sem: asyncio.Semaphore | None = None) -> None:
    async with sem or asyncio.Semaphore(1):
        await _run_one(target, backend, model, effort, tag, arm)


async def _run_one(target: str, backend: str, model: str | None, effort: str, tag: str,
                   arm: str = "harness") -> None:
    cfg = EngineConfig(backend=backend, model=model, effort=effort, max_iterations=120, max_tokens=64000,
                       persist=False, integrations=False)
    if arm == "plain":  # the paper's setting: the model plus local code, nothing of ours
        cfg.system_prompt = ""
        cfg.tool_filter = ["python"]
        tag = "plain" + (f"-{tag}" if tag else "")
    elif arm == "harness-tools":
        # Same as `harness`, plus an override that requires the planning tools to be called.
        # The unmandated arm called `retrosynthesis` 0 times and `sciquest_check` 0 times
        # across four completed routes, exactly as `nmr_predict_ml` went unused on the NMR
        # benchmark until mandated. This arm measures the tools, not the model's willingness
        # to reach for them. The product prompt is left alone so the control stays valid.
        cfg.system_prompt = default_system_prompt() + TOOLS_OVERRIDE
    eng = Engine(cfg)
    name = f"{backend}-{cfg.resolved_model().split('.')[-1]}" + (f"-{tag}" if tag else "")
    out = HERE / "runs" / name / target
    if (out / "answer.md").exists():
        print(f"{target}: already done in {out}")
        return
    out.mkdir(parents=True, exist_ok=True)
    img = base64.b64encode((HERE / "targets" / f"{target}.png").read_bytes()).decode()
    s = eng.new_session()
    t0 = time.time()
    tools: list[str] = []
    errors: list[str] = []
    # Watchdog. On 2026-12-12 two `claude -p` targets sat for 50 min at 12 s of CPU each,
    # blocked on a stream that had silently stopped, holding both concurrency slots. A plain
    # overall timeout would cut off legitimately long runs instead (gdgt4 took 76 honest
    # minutes), so the limit is on *silence*: abandon a target only when no event of any kind
    # has arrived for IDLE_LIMIT. Abandoned targets write failed.json, so the queue retries
    # them on the next pass rather than recording a result that never happened.
    stream = s.send((HERE / "prompt.md").read_text(),
                    [{"kind": "image", "media_type": "image/png", "data": img}]).__aiter__()
    while True:
        try:
            ev = await asyncio.wait_for(stream.__anext__(), IDLE_LIMIT)
        except StopAsyncIteration:
            break
        except TimeoutError:
            msg = (f"no event for {IDLE_LIMIT / 60:.0f} min after "
                   f"{(time.time() - t0) / 60:.0f} min and {len(tools)} tool calls; abandoned")
            errors.append(msg)
            print(f"  [{target}] STALLED {msg}", flush=True)
            break
        if ev["type"] == "tool_use":
            tools.append(ev["name"])
            print(f"  [{target}] {time.time() - t0:6.0f}s tool {ev['name']}", flush=True)
        elif ev["type"] == "error":
            errors.append(ev["message"])
            print(f"  [{target}] ERROR {ev['message'][:200]}", flush=True)
    if (why := not_an_answer(s.final_text(), errors, tools)):
        # An API failure, not a result. Leave the target re-runnable: an answer.md here would
        # be skipped as "already done" forever. On 2026-12-13 the `claude -p` 5-hour limit was
        # hit mid-queue and the old guard (errors AND empty text) let it through, because the
        # limit notice *is* the text -- 66 bytes of "You've hit your 5-hour limit". Eleven
        # targets were recorded as finished without ever starting, and two more (acaulone_b at
        # 35 tool calls, palhinine_b at 20) lost real work behind a saved error message.
        (out / "failed.json").write_text(json.dumps(
            {"errors": errors, "why": why, "text": s.final_text()[:2000],
             "tool_calls": len(tools), "minutes": round((time.time() - t0) / 60, 1)}, indent=1))
        print(f"{target}: FAILED ({why}), not saved: {(errors or ['-'])[0][:120]}")
        return
    (out / "answer.md").write_text(s.final_text())
    (out / "transcript.json").write_text(json.dumps(s.history, indent=1))
    pdf = s.workdir / "target_route.pdf"
    if pdf.exists():
        shutil.copy(pdf, out / "target_route.pdf")
    for png in s.workdir.glob("*.png"):
        shutil.copy(png, out / png.name)
    meta = {"target": target, "backend": backend, "model": cfg.resolved_model(),
            "effort": effort, "minutes": round((time.time() - t0) / 60, 1),
            "tool_calls": len(tools), "tools": tools, "errors": errors, "usage": s.usage,
            "pdf": pdf.exists(), "workdir": str(s.workdir)}
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    print(f"{target}: {meta['minutes']} min, {len(tools)} tool calls, pdf={meta['pdf']}")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="all")
    ap.add_argument("--backend", default="bedrock")
    ap.add_argument("--model", default=None)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--tag", default="")
    ap.add_argument("--arm", default="harness",
                    choices=["harness", "plain", "harness-tools"])
    ap.add_argument("--concurrency", type=int, default=2,
                    help="claude -p tolerates 2; Bedrock is capped by the daily token budget")
    a = ap.parse_args()
    targets = target_set(a.target)
    print(f"{len(targets)} target(s), concurrency {a.concurrency}: {', '.join(targets)}",
          flush=True)
    sem = asyncio.Semaphore(a.concurrency)
    await asyncio.gather(*(run_one(t, a.backend, a.model, a.effort, a.tag, a.arm, sem)
                           for t in targets))


if __name__ == "__main__":
    asyncio.run(main())
