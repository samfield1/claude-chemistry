# garibaldi.scripps.edu — host facts

Durable facts about the cluster. Each line is tagged `verified <date>` (ran it,
saw it work), `per user <date>`, or `untested`. Append what you learn; delete
what turns out to be wrong. Project methods and results do **not** belong here —
see the "What to record" section of `SKILL.md`.

## Access

- `ssh garibaldi` — keys configured, no password, no VPN step. *per user 2026-10-26*
- Login node `login00-adm.cluster.net`. Rocky Linux 9.6. *verified 2026-10-26*
- User `smansfield` (uid 181793), primary group `sg-seiple`. *verified 2026-10-26*

## Scheduler

- Slurm 23.11.1. `sbatch` at `/usr/bin/sbatch`; a `qsub` shim also exists —
  use `sbatch`. *verified 2026-10-26*
- **Account `grads` is required on every job** (`#SBATCH --account=grads`).
  QOS available: `normal`, `standby`. *verified 2026-10-26*

### Partitions

Full inventory: `~/claude-lab/scripts/garibaldi_inventory.py` (re-run it against a
fresh `scontrol show node -o` when the cluster changes). All *verified 2026-10-26*.

| Partition | Nodes (up) | Cores | RAM | GPUs | MaxTime | DefaultTime |
|---|---|---|---|---|---|---|
| `shared` (default) | 49 (49) | 784 | 8.0 TB | — | unlimited | 1 day |
| `highmem` | 34 (34) | 676 | 8.8 TB | 1× gtx1080ti | unlimited | 1 day |
| `alphafold` | 29 (22) | 928 | 7.1 TB | **98** (82× a5000, 16× a6000) | 4 d | 1 day |
| `gpu` | 17 (11) | 396 | 6.7 TB | 40 (16× rtxpro6000, 15× gtx1080, 9× gtx1080ti) | 7 d | 1 day |
| `rtxa6000` | 8 (8) | 256 | 2.0 TB | 16× a6000 | 4 d | **none** |
| `a100` | 3 (3) | 336 | 3.0 TB | 3× a100 | 4 d | 1 day |

Cluster total, de-duplicated: **160 nodes (119 up), 3616 cores, 38.6 TB RAM,
142 GPUs.** ~26% of nodes were down/drained at survey time — check `sinfo`
before planning around a partition's headline count.

### Node shapes

| Partition | Per-node config |
|---|---|
| `shared` | 33× (16 cpu, 126 G) + 16× (16 cpu, 252 G); 2×8c |
| `highmem` | 31× (20 cpu, 252 G); plus 504 G outliers; 2×10c |
| `alphafold` | 20× (32 cpu, 251 G, **4× rtxa5000**) + 8× (32 cpu, 251 G, **2× rtxa6000**); 1×32c |
| `gpu` | 2× (**64 cpu, 755 G, 8× rtxpro6000**); rest are 16–20 cpu with 1–4 gtx1080/ti |
| `a100` | 3× (**112 cpu, 1008 G, 1× a100**); 2×56c |

### Partition gotchas

- **`rtxa6000` is a subset of `alphafold`** — the same 8 physical nodes
  (`nodeb215,217,219,315,317,319,615,617`). Choosing between them is a queue
  decision, not a hardware one.
- **`a100` is 3 GPUs total**, one per node. Those are excellent *CPU* nodes
  (112 cores, 1 TB RAM) with a single A100 bolted on. For most structure
  prediction an idle A6000 beats queueing for this.
- **`rtxpro6000` is the best GPU hardware here** — 2 nodes × 8 in the `gpu`
  partition, which also has the longest walltime (7 d). Both nodes were busy
  (`resv` / `alloc`) at survey time, so expect to queue.
- `alphafold` had 7 of 29 nodes down, `gpu` 6 of 17. Worst health on the cluster.
- **`--time` defaults to 1 day** everywhere except `rtxa6000` (`DefaultTime=NONE`
  — behaviour there untested). `shared`/`highmem` have *no max*, so a job that
  asks for more than a day gets it. Always set `--time` explicitly.

### VRAM — inferred, not measured

Slurm records only `gpu:<model>:<count>`, so these are from the model names and
have **not** been read off a node: rtxa5000 ≈ 24 GB, rtxa6000 ≈ 48 GB,
rtxpro6000 ≈ 96 GB (Blackwell), gtx1080 ≈ 8 GB, gtx1080ti ≈ 11 GB, a100 = 40 or
80 GB (**which one is unknown**). Confirm with `nvidia-smi` inside a GPU job
before sizing anything that depends on it.

## Filesystem

- Home `/gpfs/home/smansfield` on `gpfs1`. *verified 2026-10-26*
- **`/scratch` is a symlink to `/tmp` — node-local, NOT shared.** Anything a job
  writes there is invisible to the login node and gone when the job ends. Job
  dirs go under `~/claude-jobs/` on gpfs instead. *verified 2026-10-26*
- No `$SCRATCH` env var is set; no `~/scratch`. *verified 2026-10-26*
- `gpfs1` was **86% full** (1.1P of 1.2P, 180T free) on 2026-10-26 — that's the
  whole shared filesystem, not a personal quota. Check headroom before anything
  multi-hundred-GB. *verified 2026-10-26*
- Per-user quota: `mmlsquota` and `quota` both returned nothing. Actual limit
  unknown. *untested*
- No `/gpfs/group/seiple` visible to this account (other labs have group dirs at
  `/gpfs/group/<lab>`). Either it doesn't exist or it isn't readable — worth
  asking Samuel if shared lab space is needed. *verified 2026-10-26*

## Software

Deep module tree at `/opt/applications/modulefiles/applications`. `module load`
inside the job script — don't rely on login-shell PATH.

Structure / design, confirmed present *verified 2026-10-26*:

| Tool | Versions |
|---|---|
| `alphafold` | 2.3.2 (default), 3.0 |
| `boltz` | 2.2.0, 2.2.1 (default); also `boltzgen/1.0` |
| `chai` | 0.6.0 |
| `esmfold` | 2.0.0 |
| `openfold` | 2.2.0 |
| `colabfold` | 1.5.2 (default), 1.6.1 |
| `proteinmpnn` | 1.0.0, 1.0.1 (default) |
| `ligandmpnn` | 1.0 |
| `rfdiffusion` | 1.1.0; `rfdiffusionaa/1.0` |
| `rosetta` | 2020.03.61102, 2022.11 (default) |
| `evobind` | 2.0 |

Also present: `schrodinger/2025-3`, `pymol/3.1.0`, `gromacs/2022.5|2023`
(`-cuda` and `-gnu` builds), `amber/24`, `autodock-vina/1.2.5|1.2.7`,
`autodock/4.2.6`, `mmseqs2/14` (`-cuda`, `-gnu`), `antismash/6.0.0`,
`maxquant`, `minimap2/2.28`, plus a large bioinformatics tree.

Toolchains: `cuda/10.0` (default), `11.3`, `11.8`, `12.4`, `12.9`, `13.1`;
`python/2.7.11`, `3.8.3` (default), `3.11.4`. *verified 2026-10-26*

### Verified activations

- **`boltz/2.2.1`** — `module load boltz/2.2.1` then `boltz` works inside a job.
  Binary at `/opt/applications/boltz/2.2.1/boltz`; backed by a conda env
  (`miniforge3-24.11.3-2/envs/boltz-conda`, Python 3.10, torch + CUDA). Emits a
  harmless `pynvml is deprecated` FutureWarning on startup — ignore it.
  *verified 2026-10-26*

**Every other module above is unverified** — presence in `module avail` is
confirmed, working invocation is not. Run the entrypoint once via plain `ssh`
(or a 5-minute `shared` job) before building real work on it, then record the
activation here.

## Workflow notes

- The full loop in `SKILL.md` (mkdir → rsync → `sbatch --parsable` → background
  `squeue` waiter → `sacct` → rsync back → `rm -rf` the job dir) ran end to end
  on job 48266889: `COMPLETED`, exit `0:0`, 28 s on `nodeb0305`.
  *verified 2026-10-26*
- `sbatch` run from inside the job dir makes that dir the job's cwd — no
  `--chdir` needed, and `--output=slurm-%j.out` lands beside the inputs.
  *verified 2026-10-26*
- Queue wait on `shared` was seconds for a 1-cpu/1G job despite the partition
  showing 43 nodes allocated. *verified 2026-10-26*
- Files land group `sg-seiple`. *verified 2026-10-26*

## Open questions

- Per-user gpfs quota — unknown.
- Whether `standby` QOS is preemptible here and what the preemption limit is.
- Whether the lab has shared group space.

## Schrödinger (verified 2026-10-28)
- `module load schrodinger/2025-3` sets `SCHRODINGER=/opt/applications/schrodinger/2025-3` and
  `SCHRODINGER_FEATURE_FLAGS=+SCHRODINGER_LICENSE_MANAGER`. The license is a network license from
  `$SCHRODINGER/licenses/chem.lic`, a server-identifier file pointing at `flexlm.scripps.edu:53001`
  (Scripps' Schrödinger License Manager). Port 53001 can be reached from garibaldi and from Samuel's WSL box.
- The site `schrodinger.hosts` defines entries `hpc` (shared, nodeb[0301-0316], 96 h), `gpu`, and
  `hpc-gpurtxa5000` (alphafold partition) through `queue: SLURM2.1`. Their qargs have **no `--account`**;
  if that gets rejected, put a personal `~/.schrodinger/schrodinger.hosts` in front of it.
- No remote Job Server is registered (`jsc list` reports none), so desktop Maestro can't submit straight
  to garibaldi without HPC setting one up. The working path is to write the inputs locally, scp them over,
  and run `$SCHRODINGER/<prog> ... -HOST hpc` on the login node.
- Feature pool on flexlm.scripps.edu (verified 2026-10-28; `$SCHRODINGER/utilities/licutil -slurmconf -prefix ""`):
  maestro_main 1000, Glide (main/SP/XP/core-hopping) 25, Prime (primex/psp_*) 25, LigPrep/Epik 25,
  MacroModel 25 + ConfGen 65, Jaguar (main/pKa/QSite) 25, Phase 25, Canvas, QikProp 25, SiteMap 25,
  shape_screen 25, AutoQSAR 25, KNIME 50, desmond_gpgpu 16, spectroscopy 1, ffld_opls_main 1.
  **There is no FEP+ or WaterMap.** These are concurrent tokens shared across Scripps; the 2025-3 build
  can't report live usage because it ships no lmutil.
