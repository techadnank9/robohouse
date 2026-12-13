#!/usr/bin/env bash
# One-time setup on a fresh Nebius Ubuntu GPU VM. Run from the repo root:  bash scripts/nebius_setup.sh
set -euo pipefail
sudo apt-get update -qq
sudo apt-get install -y -qq xvfb ffmpeg libglu1-mesa libxcursor1 libxrandr2 libxinerama1 libxi6 >/dev/null
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv venv -q -p 3.10 .venv
uv pip install -q -e '.[dev]'
# mlagents-envs 1.1 pins grpcio 1.48 which does not build on modern toolchains; install around the pin
uv pip install -q --no-deps mlagents-envs
uv pip install -q grpcio "protobuf<3.21" numpy cloudpickle pyyaml gym pettingzoo Pillow filelock
.venv/bin/python -c "from mlagents_envs.environment import UnityEnvironment; print('mlagents_envs OK')"
.venv/bin/python -m pytest -q
nvidia-smi --query-gpu=name,driver_version --format=csv,noheader || true
echo "setup done. next: bash scripts/nebius_run.sh /path/to/LinuxBuild/Humanoid.x86_64"
