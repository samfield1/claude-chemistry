---
name: garibaldi
description: Run jobs on Samuel's Scripps Slurm cluster (garibaldi.scripps.edu) over plain ssh — submit, park, collect. Covers partitions, accounts, the node-local-scratch trap, module activation, staging inputs and pulling results back. Load once you've decided a task should run on the cluster rather than locally. Also load before answering "can garibaldi do X" or installing a tool there.
---

Garibaldi is a Slurm cluster reached as `ssh garibaldi` (keys are already set up;
no password, no VPN step). This skill is the orchestration layer — partitions,
activation, staging, recovery — not the science. What to run and why comes from
the task and its own skill.

Durable facts about the host live in `HOST.md` next to this file. **Read it
first** — it is the only state that survives across sessions, and it is where you
write down anything new you learn about the cluster. Every line there is tagged
`verified <date>` (you ran it and saw exit 0), `per user <date>`, or `untested`.

## The shape of a run

Local prep → stage → `sbatch` → park in the background → collect → record.

```bash
# 1. one job dir per job, under HOME (see the scratch trap below)
JOB=~/claude-jobs/boltz-$(date +%Y%m%d-%H%M%S)
ssh garibaldi "mkdir -p $JOB"

# 2. stage inputs
rsync -az ./in.fasta garibaldi:$JOB/

# 3. submit, capture the id
JID=$(ssh garibaldi "cd $JOB && sbatch --parsable run.sh")
```

Write `run.sh` locally and rsync it over rather than heredoc-ing through ssh —
quoting through two shells is where these go wrong.

### Parking while it runs

Don't poll in the foreground and don't `sleep`. Submit, then start **one
background Bash command** that blocks until the job leaves the queue; the harness
re-invokes you when it exits:

```bash
# run_in_background: true
until ! ssh garibaldi "squeue -h -j $JID" | grep -q .; do sleep 60; done
ssh garibaldi "sacct -nXj $JID -o State,ExitCode,Elapsed"
```

That is the local analogue of a completion notification. For a long queue, one
background waiter is correct — not a wakeup loop.

### Collecting

```bash
ssh garibaldi "sacct -nXj $JID -o State,ExitCode,Elapsed,MaxRSS"
rsync -az garibaldi:$JOB/{slurm-*.out,results/} ./data/<job>/
```

Pull back **what you need**, not the whole workdir — the link is the slow step
and gpfs holds terabytes happily. Anything you leave is still at `$JOB` on the
cluster and can be the next job's input directly; nothing needs to round-trip
through this machine. Deliverables land in `data/` (per CLAUDE.md), named so the
analysis they belong to is obvious.

Remove the job dir yourself once the chain is done — only you know when it has
stopped being useful.

## Job scripts

Write directives as if handing the file to `sbatch` yourself. `--account=grads`
is required.

```bash
#!/bin/bash
#SBATCH --account=grads
#SBATCH --partition=shared
#SBATCH --job-name=<short>
#SBATCH --time=02:00:00
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --output=slurm-%j.out
set -eo pipefail

module load <tool>/<ver>
<tool> ./in.fasta --out ./results
ls -lh ./results || true          # || true matters under -e
```

- **Always set `--time` and `--mem`.** The default is 1 day, and `shared`/`highmem`
  have *no maximum* — a job that asks for a week on `shared` gets it.
- GPU: add `--gres=gpu:1` (or `--gres=gpu:rtxa6000:1` to pin a model) and pick a
  GPU partition (below).
- No `--array` — submit one job per task; it keeps failure attribution simple.
- Background subprocesses: capture each pid and `wait $pid`. A bare `wait`
  returns 0 regardless of what failed.
- `module load` inside the script, always. Don't rely on login-shell PATH.

## Choosing a partition

| Partition | Nodes | GPUs | Walltime | Use for |
|---|---|---|---|---|
| `shared` (default) | 49 | — | unlimited | CPU work. The default answer. 16 cpu / 126–252 G per node. |
| `highmem` | 34 | — | unlimited | large-memory CPU; 20 cpu / 252 G, a couple at 504 G |
| `alphafold` | 29 | **98** (82× a5000, 16× a6000) | 4 d | **the GPU workhorse** — most GPUs by far |
| `gpu` | 17 | 40 (16× rtxpro6000, rest gtx1080/ti) | 7 d | longest walltime; the 2 rtxpro6000 nodes are the best hardware here |
| `rtxa6000` | 8 | 16× a6000 | 4 d | **the same 8 nodes as `alphafold`'s A6000s** — a queue choice, not a hardware one |
| `a100` | 3 | 3× a100 | 4 d | 1 GPU per node on fat 112-cpu/1 TB hosts. Scarcest — justify it. |

Rules of thumb: **`alphafold` first** for GPU work (it has ~70% of the cluster's
GPUs, and the name doesn't restrict it to AlphaFold). Go to `gpu` for
`rtxpro6000` or for runs over 4 days. `a100` is three GPUs total — an idle A6000
usually beats queueing for it.

~26% of nodes were down at last survey, concentrated in `alphafold` and `gpu`,
so check live state before committing: `ssh garibaldi 'sinfo -p alphafold -o "%P %t %D %G"'`.
Full inventory: `uv run python ~/claude-lab/scripts/garibaldi_inventory.py nodes.txt`.

## The scratch trap

**`/scratch` is a symlink to `/tmp` — it is node-local, not shared.** Files a job
writes to `/scratch` are invisible to the login node and gone when the job ends.
This is the single most expensive mistake available on this cluster.

Job dirs go under `~/claude-jobs/` on gpfs. `/scratch` is legitimate only for
genuinely temporary per-node intermediates that the job itself consumes and that
you copy out before it exits.

gpfs was 86% full at last check. For anything multi-hundred-GB, check headroom
first and clean up after.

## Software

The module tree is deep — much of what you'd otherwise install is already there
(`boltz`, `chai`, `alphafold`, `esmfold`, `openfold`, `proteinmpnn`, `ligandmpnn`,
`rfdiffusion`, `colabfold`, `rosetta`, `schrodinger`, `gromacs`, `pymol`, `amber`,
`autodock-vina`, `mmseqs2`, …; `cuda/10.0`–`13.1`, `python/3.8.3`–`3.11.4`).

**Probe before you conclude something is missing**, and before you install
anything:

```bash
ssh garibaldi 'module avail 2>&1 | tr -s " " "\n" | grep -i <tool>'
ssh garibaldi 'module spider <tool> 2>&1 | head -30'
```

Run the entrypoint once via a plain `ssh` command and see it work *before*
building a real job on it. If the tool genuinely isn't there, that's
environment-provisioning work with its own validation loop — see the
`compute-env-setup` skill, and don't fold an install into a job submission. A
half-built env is harder to debug than starting clean.

When a probe finds something under a name `HOST.md` didn't capture, append it
there so the next session skips the search.

## When a job fails

Read `sacct` state + exit code, then the `slurm-<jid>.out` log. Distinguish:

- **Infrastructure** (wrong partition, module not loaded, OOM, walltime) — yours
  to fix. Adjust, record the fix in `HOST.md`, resubmit.
- **Tool error** (it ran, then errored on inputs) — usually a bad flag or bad
  input; the log says which.

`State=OUT_OF_MEMORY` or exit 125/137 means raise `--mem`. `TIMEOUT` means raise
`--time`. Retries are cheap on a short smoke test and expensive on a long
allocation — **after two failed submits on the same job, ask before a third.**

Prefer a 5-minute smoke test on `shared` over debugging a 4-hour GPU job.

## What to record in HOST.md

A fact is worth keeping if it is true of *the cluster* — an activation that
worked, a partition's real behaviour, a module version, a gotcha. A method
choice or a result is true of *the project* and belongs in that project's notes;
it would otherwise sit in front of every future session on every unrelated
project. Something you learn about Samuel belongs in memory, where it's scoped
and correctable.

If a session ends and nothing new about the cluster came up, write nothing.

## Etiquette

The login node is shared and thin. Run compiles, big rsyncs and anything
sustained as a job, not on `login00`. Quick probes (`module avail`, `squeue`,
`ls`) are fine inline.

Garibaldi is a shared Scripps resource under Samuel's `grads` allocation. Scale
is a real cost to other users — size the request to the work, and when a job
would occupy a scarce partition (`a100`) for hours, say so before submitting.
