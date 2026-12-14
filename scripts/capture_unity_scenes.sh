#!/usr/bin/env bash
# Open each dressed scene live in Unity (cinematic URP), screenshot the window, move on.
# Usage: bash scripts/capture_unity_scenes.sh [look=factory] [scenes...]
set -u
REPO="$(cd "$(dirname "$0")/.." && pwd)"; cd "$REPO"
LOOK="${1:-factory}"; shift || true
SCENES="${*:-kitchen cafe office mug}"
LOOKS=third_party/kinema/kinema-modules/06_unity_render_server/python/src/renderlink/looks
export SCENE2MJCF_CACHE=$REPO/.codex-logs/tmp/kinema-cache RENDERLINK_PLAYER=$REPO/scripts/kinema_player_big.sh
export KINEMA_PLAYER=${KINEMA_PLAYER:-$HOME/Documents/hbench-unity/Builds/RenderURP/KinemaRender.app/Contents/MacOS/KinemaRender}
export HB_SHADING=urp_cinematic KINEMA_CINE_LOOK=$REPO/$LOOKS/$LOOK.json
for s in $SCENES; do
  pkill -f unity_live.py; pkill -f KinemaRender; sleep 1
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/unity_live.py "$s" 2 > /tmp/hb_live_$s.log 2>&1 &
  sleep "${HB_WAIT:-26}"
  for k in 1 2; do
    wid=$(/Library/Frameworks/Python.framework/Versions/3.14/bin/python3 -c "
import Quartz
ws=[w for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly, Quartz.kCGNullWindowID) if w.get('kCGWindowOwnerName')=='KinemaRender' and w['kCGWindowBounds']['Width']>500]
print(ws[0]['kCGWindowNumber'] if ws else '')")
    [ -n "$wid" ] && screencapture -x -o -l "$wid" "docs/media/unity_${s}_${LOOK}_$k.png"; sleep 2.5
  done
  echo "$s: $(tail -1 /tmp/hb_live_$s.log)"
done
