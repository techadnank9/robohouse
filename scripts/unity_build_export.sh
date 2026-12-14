#!/usr/bin/env bash
# Rebuild the HBench stand-in scenes in Unity and export them with Kinema, headless, on this machine.
# Needs: Unity 6000.7.0f1 (Hub, signed in) and a project from scripts/setup_unity_project.sh.
# Usage: bash scripts/unity_build_export.sh [out_dir]   (default: nist_arena_rebuilt/)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
U=/Applications/Unity/Hub/Editor/6000.7.0f1/Unity.app/Contents/MacOS/Unity
P="${UNITY_PROJECT:-$HOME/Documents/hbench-unity}"
OUT="${1:-$REPO/nist_arena_rebuilt}"
"$U" -batchmode -nographics -projectPath "$P" -executeMethod StandinArenaBuilder.BuildAndSave -quit -logFile "$OUT.build.log"
for t in StandinDrawer:DrawerTask:drawer StandinLever:LeverTask:lever_latch StandinDrawerG1:DrawerTask:drawer_g1 StandinLeverG1:LeverTask:lever_latch_g1; do
  IFS=: read -r scene root name <<< "$t"
  "$U" -batchmode -nographics -projectPath "$P" -executeMethod Sky.Kinema.Editor.KinemaTaskExporter.ExportFromCommandLine \
    -kinemaScene "Assets/Scenes/$scene.unity" -kinemaRoot "$root" -kinemaOut "$OUT/$name" -quit -logFile "$OUT/$name.log"
  echo "exported $name"
done
for name in drawer lever_latch drawer_g1 lever_latch_g1; do
  same=yes
  for f in task.yaml props.xml; do
    diff <(grep -v '^#\|^<!--' "$OUT/$name/$f") <(grep -v '^#\|^<!--' "$REPO/nist_arena/$name/$f") >/dev/null || same=no
  done
  echo "$name matches committed nist_arena/$name: $same"
done
