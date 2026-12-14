#!/usr/bin/env bash
# On the GPU VM: PPO fine-tune of the behaviour-cloned can policy (62% closed loop on unseen seeds) with the
# anti-hack v2 rewards and the ORIGINAL observations (nist_arena/can_handover_g1_ft).
cd ~/Documents/robohouse-hbench
export OMP_NUM_THREADS=1 SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache"
third_party/kinema/kinema-modules/.venv-kinema/bin/python -m rlkit train \
  --task-spec "$PWD/nist_arena/can_handover_g1_ft/task.yaml" \
  --init-from "$PWD/.codex-logs/bc/can/export/ckpt/final.pt" \
  --backend mjwarp --device cuda --envs 4096 --iters 1500 --seed 20000 \
  --run-name can_bc_ft_gpu --runs-dir "$PWD/third_party/kinema/kinema-modules/runs" \
  --ppo std_type=log --ppo max_std=0.05 --ppo lr=0.00003 --ppo lr_max=0.00003 --ppo desired_kl=0 \
  --ppo entropy_coef=0 --ppo obs_noise=false --ppo rollout=64 --ppo log_every=10 \
  --ppo save_every=25 --ppo keep_every=50 > ~/train_bc_ft.log 2>&1
