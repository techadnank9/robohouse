# GPU training status (auto-updated)

Updated 2026-12-13 18:31 PST. Task: `nist_arena/can_handover_g1_learn2` (v2: upright-gated grip/lift/carry rewards, penalty for pinning the can against the body, can-tilt termination at 70 deg, scripted controller passes 10/10 under these rules; braced Unitree G1 picks up the can and holds it at the handover point; staged rewards, same success test as the benchmark task). PPO (rlkit), MuJoCo Warp on one NVIDIA H200 (Nebius), 4,096 parallel envs. GPU now: 100 %, 18908 MiB.

| run | iteration | env steps | steps/s | episode return | episode length | **success** |
|---|---:|---:|---:|---:|---:|---:|
| can_bc_ft_gpu | 60 | 15,728,640 | 14,261 | 56.09 | 180 | **66.6%** |
| can_v2_gpu_s1 | 190 | 18,677,760 | 12,922 | 21.73 | 364 | **0.0%** |
| can_v2_gpu_s2 | 160 | 15,728,640 | 13,085 | 17.38 | 337 | **0.0%** |

Reward terms, latest (per step, after weights; what the policy has learned to do):

| run | reach L | reach R | reach both | touch one | touch both | lift (gripped) | carry to person | pin on body (penalty, v2) | success bonus (v1) | success bonus (v2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| can_bc_ft_gpu | 0.029 | 0.029 | 0.014 | 0.010 | 0.018 | 0.010 | 0.033 | -0.018 | 0.000 | 0.188 |
| can_v2_gpu_s1 | 0.029 | 0.029 | 0.010 | 0.000 | 0.000 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 |
| can_v2_gpu_s2 | 0.027 | 0.026 | 0.007 | 0.000 | 0.000 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 |

![training curves](training_curves.png)

v1 (`can_learn_gpu_s*`, stopped at iteration ~200): learned to drag the can off the table, tip it and pin it against its belly with both forearms, which paid the contact reward without a lift. v2 blocks that. Reading it: `reach` rising means the wrists find the can; `touch both` means the clamp; `lift` and `carry` are the pick-up and the move to the person; success needs the can within 4 cm of the handover point, both wrists touching, held for 10 steps. Earlier run on the original rewards: 0% after 59M steps (the policy learned to knock the object off the table to end episodes early); see `.codex-logs/policy_report.md`.
