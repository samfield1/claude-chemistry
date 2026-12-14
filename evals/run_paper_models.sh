#!/usr/bin/env bash
# Same-model comparison against the NMR paper: for one model, run forward (20x3) and inverse
# (8x3) in both arms on Bedrock. Usage: evals/run_paper_models.sh us.anthropic.claude-opus-4-7
set -u
m=$1; short=${m##*.}
cd "$(dirname "$0")/.."
export AWS_PROFILE=${AWS_PROFILE:-SAM-scripps} CHEM_BACKEND=bedrock
for arm in baseline harness; do
  uv run python evals/nmr/run_forward.py --arm $arm --model $m --reps 3 --tag paper-test \
    --concurrency 3 > evals/logs/paper-fwd-$arm-$short.log 2>&1
  uv run python evals/nmr/run_inverse.py --arm $arm --model $m --reps 3 --tag paper \
    --concurrency 3 > evals/logs/paper-inv-$arm-$short.log 2>&1
done
