#!/usr/bin/env bash
# Full benchmark against a headless Linux Unity player, then verify + report.
#   bash scripts/nebius_run.sh <build.x86_64> [suite.yaml] [video:0|1]
set -euo pipefail
BUILD="${1:?path to Linux player binary (.x86_64)}"
SUITE="${2:-suites/smoke.yaml}"
VIDEO="${3:-0}"
chmod +x "$BUILD"
ARGS=(--adapter-arg "build_path=$BUILD")
WRAP=()
if [ "$VIDEO" = "1" ]; then
  # frame capture needs a GPU context: render offscreen into a virtual display instead of -nographics
  ARGS+=(--adapter-arg no_graphics=false --adapter-arg capture_video=true)
  WRAP=(xvfb-run -a -s "-screen 0 1280x720x24")
fi
"${WRAP[@]}" .venv/bin/hbench run --suite "$SUITE" --adapter unity "${ARGS[@]}" --out results
RUN="results/$(ls -t results | head -1)"
"${WRAP[@]}" .venv/bin/hbench verify "$RUN" --sample 0 || echo "verify reported drift, see $RUN/verify.json"
echo "scorecard: $RUN/scorecard.html   (scp it back: scp -r \$HOST:$(pwd)/$RUN .)"
