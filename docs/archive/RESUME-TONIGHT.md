# Resume — overnight run, 2026-12-12 → 13

Handoff from the session that ends at ~22:35 on Dec 12. **The plan is
`/home/smansfield/.claude/plans/virtual-dreaming-dusk.md`** — read it first, then this file for
the live state it assumes. Nothing in this repo has been committed all session; every change is
in the working tree.

Everything below was verified, not remembered. Times are PST.

---

## 1. Blocked, needs Samuel

**The EC2 GPU launch was denied by the auto-mode classifier** (`run-instances` →
"Destructive or Unwanted Actions"). It is Step 1 of the plan and Samuel approved it, but the
classifier is a separate gate and a permission rule or an explicit approval is needed.

Do **not** try to launch it another way — not with a script, not in smaller steps, not through
a subagent. Ask Samuel, or have him run it himself with `!`:

```bash
AWS_PROFILE=SAM-scripps aws ec2 run-instances --region us-west-2 \
  --image-id ami-03acd25b1570c33e6 \
  --instance-type g6e.2xlarge \
  --key-name lobile-overnight \
  --security-group-ids sg-06dd7a63b0a1ebc03 \
  --subnet-id subnet-0e1bdfbc00c6b98d6 \
  --block-device-mappings '[{"DeviceName":"/dev/sda1","Ebs":{"VolumeSize":200,"VolumeType":"gp3","DeleteOnTermination":true}}]' \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=chem-sidecars},{Key=Owner,Value=smansfield}]'
```

All of it was checked read-only and is correct: AMI `ami-03acd25b1570c33e6` is the current
Ubuntu 24.04 DLAMI with the OSS NVIDIA driver (`/aws/service/deeplearning/ami/x86_64/
base-oss-nvidia-driver-gpu-ubuntu-24.04/latest/ami-id`); the key `lobile-overnight` exists in
the account **and** its private key is already at `~/.ssh/lobile-overnight.pem`;
`sg-06dd7a63b0a1ebc03` (`lobile-overnight-sg`) already allows 22; `subnet-0e1bdfbc00c6b98d6` is
the only subnet in the default VPC with `MapPublicIpOnLaunch=True`, it is in us-west-2a, and
g6e.2xlarge is offered there. Login user on this AMI is `ubuntu`.

**If it stays blocked, the night still works.** Garibaldi is the fallback and is fully built —
see §3. Nothing in Steps 2–6 depends on EC2.

**Terminating it tomorrow needs a fresh `aws sso login --profile SAM-scripps`** (token lasts
8–12 h). ssh to the instance does not need AWS credentials. PREP.md's rule: terminate it when
the demo is done.

---

## 2. Running right now

| what | where | state at 22:35 | watch |
|---|---|---|---|
| **plain processing arm** | local driver **PID 8204**, own session (sid 8201), Python sandbox on garibaldi | 21/120 of the matched sample; ETA ~03:30 | `evals/logs/proc-final-plain.log` |
| **harness processing arm** | — | **done, 120/120 of the sample** (225 ids on disk total, from the earlier 384-id run) | — |
| DP5 test job | garibaldi **48741933** | RUNNING 2:29, 9:30 left | expected answer is candidate 2 (cis) |

**It died once already, at ~22:30, silently** — the log ended clean mid-run with no traceback,
almost certainly killed along with the tool shell that spawned it. It has been restarted under
`setsid`, so it now has its own session id and will outlive this Claude session. **Launch any
other long run the same way**, not with a bare `nohup ... &`.

The plain arm is resumable: `one()` skips any id with an `answer.md`. If it dies again,
relaunch with exactly this, from `/home/smansfield/claude-chemistry`:

```bash
setsid nohup env AWS_PROFILE=SAM-scripps \
CHEM_REMOTE_SANDBOX="host=garibaldi;jobid=48741977;python=/gpfs/home/smansfield/claude-jobs/envs/nmr-sandbox/bin/python;base=/gpfs/home/smansfield/claude-jobs/nmr-plain-final-1212-2101/sessions;ld=/opt/applications/python/3.11.4/gnu/lib" \
uv run python evals/processing/run.py --arm plain --set final --sample 120 --tag final --concurrency 6 \
  >> evals/logs/proc-final-plain.log 2>&1 < /dev/null &
```

Check it is detached: `ps -o pid,sid,args -p <pid>` — the sid must not match the shell's.

---

## 3. Garibaldi state

| job | what | time left at 22:35 |
|---|---|---|
| **48741977** | `nmrsandbox2`, 12 cpu / 48 G — **serves the plain arm's `CHEM_REMOTE_SANDBOX`. Do not touch.** | ~22 h |
| **48742556** | `chem-sidecar-holder`, 8 cpu / 32 G — submitted tonight for sidecars | ~12 h |
| 48741716 | older holder, 16 cpu / 64 G | ~6 h — **expires overnight, do not depend on it** |
| 48741933 | DP5 test | ~9.5 h |

`48741934` and `48742526` are other people's jobs. Never `scancel` a job this session did not
launch, never `rm` outside `~/claude-jobs/`, never write to shared group storage.

**Sidecar envs are built and verified on garibaldi**: syntheseus, simply2d, decimer all `OK`
(build job 48742160, COMPLETED in 26 min). The 466 MB ZINC `inventory.smi` (17,422,831
building blocks) is at `/gpfs/home/smansfield/claude-jobs/sidecars/models/syntheseus/`.
A live round trip — Simply2D predicting aspirin as an `srun --overlap` step — took **38 s**.

Use it with:

```bash
export CHEM_REMOTE_SIDECAR="host=garibaldi;jobid=48742556;base=/gpfs/home/smansfield/claude-jobs/sidecars"
```

Note the torch wheel there is **CPU-only** (`sidecar/envs/syntheseus.yml` pins
`--extra-index-url https://download.pytorch.org/whl/cpu`). That is why the plan wants a CUDA
variant on EC2 rather than editing this spec.

---

## 4. Decisions made tonight — do not relitigate

- **The matched-120 design.** Both processing arms run the same seed-0 sample of 120 ids from
  `final400/manifest.json` (58 CDCl3 / 31 DMSO-d6 / 20 D2O / 11 CD3OD). The earlier partial
  comparison was 34× D2O for plain against a mixed set for harness, which was not a comparison.
  `score.py` still has no id filter and will mix harness's 225 against plain's 120 — fixing
  that is Step 5.
- **The Windows exe is deleted and must not come back.** `packaging/` and `build/` are gone.
  Reasons are in CLAUDE.md under Known gaps. One was built and ran; it is simply not worth it.
- **F04 contamination.** `Clc1cc2c(nn1)NCCC2` appears in Simply2D's own ¹³C training corpus via
  `10.1002/chem.202301417` — found by scanning all 1,438,185 rows of
  `nmrexp_c_13c_training.csv` inside `simply2d_data.zip`. **0** DOI overlap with the four
  ChemRxiv preprints, **1 of 20** structural overlap. Excluding it moves Simply2D alone from
  0.658 / 79.1 % to **0.650 / 79.8 %** — small, but every comparison must be on the same 19.
- **`.wslconfig` is written but deliberately not applied.** `C:\Users\SMansfield\.wslconfig`
  sets `memory=22GB`, `swap=8GB`, `autoMemoryReclaim=gradual`. Applying it needs
  `wsl --shutdown`, which would kill the eval runs. **Leave it until morning.**

## 5. Two stale facts in CLAUDE.md — fix them in Step 6

1. "Bedrock gives Opus 4.6, because the hackathon account's quota for every 4.7+ and 5.x model
   is zero" is **no longer true**. `src/claude_chemistry/bedrock.py` has
   `OPUS = "us.anthropic.claude-opus-5-5"`, and the processing eval is running on Bedrock
   `us.anthropic.claude-opus-5` right now. The quota opened during Dec 12. This matters for
   Step 4: retest Bedrock for the synthesis arm before assuming `claude -p`.
2. "Mnova: prediction only… `nmr_process` (nmrglue) covers raw data meanwhile" understates it —
   the processing harness arm uses `nmr_process` exclusively. Across 225 runs: 427 `python`,
   **354 `nmr_process`**, 32 `show_structure`, 12 `nmr_environments`, 10 `identity`,
   5 `name_to_structure`, 2 `nmr_shift_lookup`, and **zero** `mnova_predict`. So Samuel's
   original "advised processing → auto phase → Whittaker baseline" Mnova spec is *not* what is
   being measured. Say so plainly in the writeup; do not change the pipeline tonight, it would
   invalidate 120 finished harness runs.

## 6. Standing operational rules

- **Never `pkill -f` or `pgrep -f`** — they match their own shell. Stop only processes this
  session started, by PID.
- `claude -p` concurrency **2 or less**.
- Heavy work goes to the cluster or EC2, never the 15 GB WSL VM. `memguard` books local memory;
  it is admission control, not enforcement.
- Nothing unpublished leaves the machine. PubChem/ChEMBL/PubMed lookups of **published**
  compounds are fine; the 20 Downloads papers are published, so their targets are too.
- Never state a structure, formula, mass or CAS from memory — use a tool. This applies hard in
  Step 4a, where every target SMILES must come from DECIMER or from a string printed in the
  paper, then be cross-checked on formula.
- Commit nothing unless Samuel asks.

## 7. Verification baseline

`uv run pytest tests/` → **45 passed**. `uv run ruff check src/claude_chemistry/` is clean on
everything touched tonight (`memguard.py`, `filelock.py`, `sciquest.py`, `sidecar/__init__.py`,
`engine.py`); pre-existing S110/SIM102/ISC warnings elsewhere were left alone.

---

# Update — 23:20 Dec 12, written by the session that started 22:40

Supersedes the live-state sections above where they conflict. The plan this session followed is
`~/.claude/plans/load-the-context-and-crispy-axolotl.md`; the parent plan is still
`virtual-dreaming-dusk.md`.

## Running right now (all detached, own session ids)

| what | pid / job | state at 23:20 | log |
|---|---|---|---|
| plain processing arm | **8204** (sid 8201) | 64 answers on disk, **31 of the matched 120** | `evals/logs/proc-final-plain.log` |
| synthesis queue | **32916** (sid 32916), restarted 23:50 | heldout set; see the stall note below | `evals/logs/synthesis-queue.log` |
| garibaldi 48741977 | nmrsandbox2, 21 h left | **serves the plain arm. Do not touch.** | |
| garibaldi 48742556 | chem-sidecar-holder, 11 h left | serves `CHEM_REMOTE_SIDECAR` | |
| garibaldi 48741933 | DP5 test, 8.7 h left | | |

`48741716` (5.4 h) expires overnight; `48741934` is someone else's. The NMR arms are **finished**.

The synthesis queue runs heldout -> seen -> paper and is resumable: `run_one` skips any target
with an `answer.md`. Relaunch with
`setsid nohup /tmp/claude-1000/s/329792006612/scratchpad/synth_queue.sh >> evals/logs/synthesis-queue.log 2>&1 < /dev/null &`
(that script is in the scratchpad, which a cleanup can wipe — the command it runs is
`uv run python evals/synthesis/run.py --target heldout|seen|paper --backend claude-code --concurrency 2`
with `CHEM_REMOTE_SIDECAR="host=garibaldi;jobid=48742556;base=/gpfs/home/smansfield/claude-jobs/sidecars"`).

## EC2: not launched, and stop trying

`run-instances` for `g6e.2xlarge` passed the permission rule but **AWS had no capacity in
us-west-2a** (`InsufficientInstanceCapacity`; it suggested 2b/2c/2d). The retry on
`g6e.4xlarge` was denied by the auto-mode classifier. The default VPC has exactly one
public-IP subnet (`subnet-0e1bdfbc00c6b98d6`, us-west-2a), so another AZ needs a new subnet or
`--associate-public-ip-address` plumbing. **Nothing tonight depended on it** and nothing does
now; garibaldi carried the whole night. There is no instance to terminate, so no
`aws sso login` is needed for cleanup.

## Decisions made this session

- **`nmr.md` was deliberately NOT edited**, even though the result below says it should be. The
  synthesis queue was running against it and changing a shared prompt mid-flight would make
  those runs incomparable. The override lives in `run_forward.py` as the `harness-ml` arm.
  **This is the one edit worth making first thing in the morning** — see EVAL-LOG for the exact
  wording. Do it when no run is in flight.
- **Bedrock is out for synthesis**: 13 attempts, 13 refusals (12 archived in
  `runs-failed/refusals-dec12*/` + tonight's gate test). NMR on Bedrock is unaffected.
- **Target images are RDKit depictions**, not crops of the papers. Reproducible, but an easier
  read than the paper's protocol. Stated in the writeups; do not quietly drop the caveat.
- The plain processing arm's concurrency was **not** raised mid-run, on purpose.

## Results that are final

- **June/NMR: done and won.** harness+Simply2D mandated = 13C MAE 0.56 / 83.0% within 1 ppm,
  1H MAE 0.055, on 19 compounds x 3 reps, F04 excluded from every arm. Beats the bare model
  (0.76/78.7) *and* Simply2D alone (0.650/79.8). Regenerate with
  `uv run python evals/nmr/rescore.py --exclude F04 --runs '*opus-5-5-bedrock*'`.
- **August/processing: harness ahead on every axis** on the 31 ids both arms have finished.
  Re-cut with `uv run python evals/processing/score.py --sample 120` when plain catches up, or
  with `--ids` for the matched subset. State n.
- **November/synthesis: in progress.** `uv run python evals/synthesis/grade.py` regenerates
  `GRADES.md` from whatever has completed.

## Still to do

1. Score processing when the plain arm stops (or at the deadline), state n.
2. `grade.py` on the finished synthesis runs; the 2025 "seen" control may be n = 0.
3. The `nmr.md` edit above.
4. `docs/RESULTS-SUMMARY.md` exists and is current except the synthesis row.


## 23:55 — the `claude -p` silent stall, and the watchdog

The first synthesis queue (pid 15732) **hung**. `acaulone_b` and `laetevirenol_a` each sat ~50
minutes having accumulated **12 seconds of CPU**, state `Sl`, with no event since t=180 s. A
fresh `claude -p "Reply with the single word: ok"` answered immediately, so this was not a plan
limit and not a global outage -- those two streams had silently stopped, and because they held
both concurrency slots the whole queue was dead in the water.

**That diagnosis was wrong -- do not reuse it.** I claimed "elapsed time tells you nothing,
CPU time tells you everything", on 12 s of CPU over 50 min. A *healthy* `claude -p` run was
then measured at **10 s of CPU over 36 min** while making tool calls normally: the client
spends nearly all its time blocked on the server, so low CPU is the normal state and says
nothing. **The real signal is the run's own log going silent** -- no tool call, no event -- and
that is exactly what the watchdog keys on. The underlying cause of both stalls was almost
certainly the approach to the 5-hour limit below, not a dropped stream.

`run.py` now has an **inactivity** watchdog, not a run-length cap -- gdgt4 legitimately ran 76
honest minutes, so a flat timeout would cut off good runs. `IDLE_LIMIT` (default 20 min,
`CHEM_SYNTH_IDLE_LIMIT` to override) abandons a target only when **no event of any kind** has
arrived for that long, writes `failed.json`, and leaves the target re-runnable.

Verified properly, after a first test that proved nothing: driving the real engine with
`CHEM_SYNTH_IDLE_LIMIT=8` did *not* trip, because the stream emits `thinking_delta` events
continuously while the model generates -- there was no silence to detect. The watchdog pattern
was then checked directly against a silent async generator and a chatty one: `STALLED after 0
events` and `completed after 3 events` respectively. The throwaway test run directory was
deleted.

The two stalled targets were killed by pid and are being retried by the restarted queue.
`arnicenone` was correctly skipped (it has an `answer.md` -- a refusal).


## 03:10 -- the `claude -p` 5-hour limit, and the damage it did

At 00:30 the queue hit `You've hit your 5-hour limit, resets 3:10am`. The limit does not fail a
run cleanly: it **becomes the answer**. 66 bytes of notice text came back as `final_text()`, and
the old guard (`if errors and not s.final_text().strip()`) let it straight through to
`answer.md`. The queue then raced every remaining target in seconds and declared itself done at
00:37.

Damage: **11 targets recorded as finished having never started**, and two that had done real
work -- `acaulone_b` (37.6 min, 35 tool calls) and `palhinine_b` (45.3 min, 20 tool calls) --
had that work overwritten by the notice. Because `run_one` skips any target with an
`answer.md`, every one of them would have been skipped forever on a rerun. This would have been
invisible in `GRADES.md` except as a suspicious row of zeros.

Archived to `runs-failed/limit-dec13/` (13 directories, including `laetevirenol_a`, whose
refusal is genuine but cites "my earlier response was stopped partway" -- an artefact of my own
kill of the first queue, so not a clean trial). **Kept as genuine**: `gdgt4` (76 min, 59 tool
calls, a real route), `arnicenone` and `newhouse_hydrindane` (clean refusals, which are results
and must not be thrown away).

`run.py` now has `not_an_answer(text, errors, tools)`, which refuses to save a provider notice
while deliberately keeping refusals. Checked against the real artefacts: all four limit notices
rejected, all four genuine outputs kept.

**Watch for this again.** A new 5-hour window started 03:10. If the queue dies the same way,
the fix is to wait for the reset, not to retry -- and check `runs-failed/` before trusting any
row of zeros in `GRADES.md`.
