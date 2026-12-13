#!/usr/bin/env bash
# Fetch the Unitree G1 MJCF model (Apache-2.0/BSD, google-deepmind/mujoco_menagerie) for the mujoco_g1 adapter.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p third_party && cd third_party
[ -d mujoco_menagerie ] || git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google-deepmind/mujoco_menagerie.git
cd mujoco_menagerie && git sparse-checkout set unitree_g1 && echo "G1 model at third_party/mujoco_menagerie/unitree_g1/scene.xml"
# Unitree G1 12-dof model + pretrained RL walking policy (BSD-3) for the g1_walk adapter
cd ..   # back to third_party/
[ -d unitree_rl_gym ] || git clone -q --depth 1 https://github.com/unitreerobotics/unitree_rl_gym.git
echo "G1 walking policy at third_party/unitree_rl_gym/deploy/pre_train/g1/motion.pt"
