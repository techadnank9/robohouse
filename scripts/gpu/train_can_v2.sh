#!/usr/bin/env bash
# On the GPU VM: train the can handover (v2 rewards) with PPO on MuJoCo Warp, 2 seeds x 4096 envs.
pkill -f "rlkit train"; sleep 5
cd ~/Documents/robohouse-hbench
export SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd third_party/kinema/kinema-modules
run() { .venv-kinema/bin/python -m rlkit train --task-spec ../../../nist_arena/can_handover_g1_learn2/task.yaml \
  --backend mjwarp --device cuda --envs 4096 --iters 1500 --seed $1 --run-name can_v2_gpu_s$1 --runs-dir runs \
  --ppo 'hidden=[128,128]' --ppo lr_max=0.0003 --ppo gamma=0.98 --ppo rollout=24 --ppo init_std=1.0 \
  --ppo log_every=10 --ppo keep_every=50 > ~/train_canv2_s$1.log 2>&1; }
run 1 & sleep 90; run 2 & wait
