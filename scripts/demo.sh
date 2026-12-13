#!/usr/bin/env bash
# Live 2-minute demo. Run from repo root: bash scripts/demo.sh   (NO_OPEN=1 to skip opening the browser)
# Needs: .venv (hbench), scripts/fetch_g1.sh done; the Kinema step needs third_party/kinema/kinema-modules/.venv-kinema
set -euo pipefail
export PYTHONWARNINGS=ignore
H=".venv/bin/hbench"
OUT="results/demo"
say() { printf '\n\033[1;36m== %s\033[0m\n' "$*"; }
latest() { echo "$OUT/$(ls -t "$OUT" | head -1)"; }

if [ -x third_party/kinema/kinema-modules/.venv-kinema/bin/python ] && [ -d third_party/kinema/kinema-modules/runs/v2_drawer_strong ]; then
  say "1. Unity -> Kinema -> hbench: a drawer authored in the Unity Editor, exported by Kinema, run in MuJoCo (3 seeded trials)"
  $H run --suite suites/kinema_nist_unity.yaml --adapter kinema --only drawer --trials 3 --out "$OUT" --no-report
  KIN=$(latest)
  $H verify "$KIN" --sample 0 | grep -E "reproduced|WARNING"
else
  say "1. (skipped: Kinema venv or trained drawer policy missing; see docs/KINEMA.md)"
fi

say "2. Unitree G1 walking (Unitree's own pretrained policy) on seeded curb, ramp, step field, push: 3 trials each"
$H run --suite suites/g1_walk.yaml --adapter g1_walk --trials 3 --workers 4 --out "$OUT" --no-report
RUN=$(latest)

say "3. Verify: rerun every trial from its seed and diff the final-state hashes"
$H verify "$RUN" --sample 0 | grep -E "reproduced|WARNING"

say "4. Break it on purpose: a nondeterministic sim must get caught"
$H run --suite suites/smoke.yaml --adapter mock --trials 3 --out "$OUT" -q --no-report >/dev/null
$H verify "$(latest)" --adapter-arg drift=true | grep -E "reproduced" || true

say "5. Strong vs weak controller on the same seeds (paired exact McNemar), from the committed 50-trial runs"
UA=$(ls -d examples/kinema_nist_unity/kinema_nist_unity-* | head -1); UB=$(ls -d examples/kinema_nist_unity/*weak* | head -1)
$H power --runs "$UA" "$UB" | grep -E "^\| (Task|drawer|lever)"
GA=$(ls -d examples/kinema_nist_g1/kinema_nist_g1-* | head -1); GB=$(ls -d examples/kinema_nist_g1/kinema_nist_g1_weak-* | head -1)
$H power --runs "$GA" "$GB" | grep -E "^\| (drawer|lever)"
A=$(ls -d examples/g1_walk/*rl_walk_0.5* | head -1); B=$(ls -d examples/g1_walk/*rl_walk_0.8* | head -1)
$H power --runs "$A" "$B" | grep -E "^\| curb"

say "6. Latency before/after (docs/LATENCY.md): PyTorch eager vs ONNX Runtime"
grep -E "^\| (Before|After|Speedup)" docs/LATENCY.md | head -3

say "7. Scorecards"
echo "live G1 run:       $RUN/scorecard.html"
echo "Unity drawer runs: $UA/scorecard.html"
echo "results site:      https://claude.ai/artifact/KfJ9dbhAwMbWhLoa5MMQMd"
[ -z "${NO_OPEN:-}" ] && command -v open >/dev/null && open "$RUN/scorecard.html" || true
