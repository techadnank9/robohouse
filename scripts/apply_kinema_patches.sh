#!/usr/bin/env bash
# Idempotent: lets declarative task specs pick a robot MJCF variant (robot_variant: scene_with_hands.xml).
F="$(cd "$(dirname "$0")/.." && pwd)/third_party/kinema/kinema-modules/02_task_definition/python/src/taskdef/tasks/declarative/task.py"
grep -q '"robot_variant"' "$F" && { echo "already patched"; exit 0; }
python3 - "$F" <<'PY'
import sys; p=sys.argv[1]; s=open(p).read()
s=s.replace('    "robot",\n    "props",','    "robot",\n    "robot_variant",  # hbench patch\n    "props",',1)
s=s.replace('        scene = robot_scene(sp["robot"])\n','        scene = robot_scene(sp["robot"], sp.get("robot_variant", "scene.xml"))\n',1)
open(p,'w').write(s); print("patched", p)
PY
