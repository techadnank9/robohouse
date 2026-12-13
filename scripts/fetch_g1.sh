#!/usr/bin/env bash
# Fetch the Unitree G1 MJCF model (Apache-2.0/BSD, google-deepmind/mujoco_menagerie) for the mujoco_g1 adapter.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p third_party && cd third_party
[ -d mujoco_menagerie ] || git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie.git
cd mujoco_menagerie && git sparse-checkout set unitree_g1 && echo "G1 model at third_party/mujoco_menagerie/unitree_g1/scene.xml"
