#!/usr/bin/env bash
# Create the hbench Unity project with Kinema's Unity packages and the HBench arena scene builder.
# Usage: bash scripts/setup_unity_project.sh [project_dir]   (Unity 6000.7.0f1 via Unity Hub, license from Hub sign-in)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
P="${1:-$HOME/Documents/hbench-unity}"
U=/Applications/Unity/Hub/Editor/6000.7.0f1/Unity.app/Contents/MacOS/Unity
K="$REPO/third_party/kinema/kinema-modules"
if [ ! -d "$P/Assets" ]; then
  "$U" -batchmode -nographics -createProject "$P" -quit -logFile "$P.create.log" || { echo "createProject failed, see $P.create.log"; exit 1; }
fi
python3 - "$P/Packages/manifest.json" "$K" <<'PY'
import json, sys
path, k = sys.argv[1], sys.argv[2]
m = json.load(open(path))
d = m.setdefault("dependencies", {})
d["com.kinema-modules.scene-to-mjcf"] = f"file:{k}/01_unity_scene_to_mjcf/unity"
d["com.kinema-modules.render-server"] = f"file:{k}/06_unity_render_server/unity"
d["com.kinema-modules.policy-runtime"] = f"file:{k}/05_unity_mujoco_runtime/unity"
d.setdefault("com.unity.ai.inference", "2.6.1")
json.dump(m, open(path, "w"), indent=2)
print("manifest updated:", ", ".join(x for x in d if "kinema" in x))
PY
mkdir -p "$P/Assets/HBenchArena/Editor"
cp "$REPO"/unity/Assets/HBenchArena/Editor/StandinArenaBuilder.cs "$REPO"/unity/Assets/HBenchArena/Editor/HBenchViewer.cs "$P/Assets/HBenchArena/Editor/"   # StandinDrDataset.cs needs the Domain Randomizer package
echo "Project ready: $P  (open: \"$U\" -projectPath \"$P\")"
