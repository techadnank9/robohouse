#!/usr/bin/env bash
# Live 2-minute demo. Real physics, no Unity needed. Run from repo root: bash scripts/demo.sh
set -euo pipefail
export PYTHONWARNINGS=ignore
H=".venv/bin/hbench"
say() { printf '\n\033[1;36m== %s\033[0m\n' "$*"; }

say "1. Run: Unitree's pretrained walking policy, 5 NIST-style tasks, 3 seeded trials each (real MuJoCo physics)"
$H run --suite suites/g1_walk.yaml --adapter g1_walk --trials 3 --out results/demo --no-report
RUN="results/demo/$(ls -t results/demo | head -1)"

say "2. Verify: rerun every trial from its seed and diff the final-state hashes"
$H verify "$RUN" --sample 0

say "3. Break it on purpose: a nondeterministic sim must get caught"
$H run --suite suites/smoke.yaml --adapter mock --trials 3 --out results/demo -q --no-report >/dev/null
MOCK="results/demo/$(ls -t results/demo | head -1)"
$H verify "$MOCK" --adapter-arg drift=true | tail -4 || true

say "4. Compare two controllers on the same seeds (paired exact McNemar)"
A=$(ls -d examples/mujoco_g1/*hold_stiff* | head -1); B=$(ls -d examples/mujoco_g1/*hold_soft* | head -1)
$H power --runs "$A" "$B" | grep -E "Task|slope|lateral"

say "5. Scorecards"
G=$(ls -d examples/g1_walk/*rl_walk_0.5* 2>/dev/null | head -1 || true)
echo "live run:      $RUN/scorecard.html"
echo "full walk run: ${G:-examples/g1_walk}/scorecard.html (100 trials, videos)"
echo "leaderboard:   leaderboard/leaderboard.html"
[ -z "${NO_OPEN:-}" ] && command -v open >/dev/null && open "$RUN/scorecard.html" || true
