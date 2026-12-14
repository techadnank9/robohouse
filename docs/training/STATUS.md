# GPU training status (auto-updated)

Updated 2026-12-13 18:21 PST. Task: `nist_arena/can_handover_g1_learn2` (v2: upright-gated grip/lift/carry rewards, penalty for pinning the can against the body, can-tilt termination at 70 deg, scripted controller passes 10/10 under these rules; braced Unitree G1 picks up the can and holds it at the handover point; staged rewards, same success test as the benchmark task). PPO (rlkit), MuJoCo Warp on one NVIDIA H200 (Nebius), 4,096 parallel envs. GPU now: 90 %, 18908 MiB.

| run | iteration | env steps | steps/s | episode return | episode length | **success** |
|---|---:|---:|---:|---:|---:|---:|
| can_bc_ft_gpu | 30 | 7,864,320 | 13,831 | 61.64 | 284 | **36.7%** |
| can_v2_gpu_s1 | 120 | 11,796,480 | 11,588 | 11.66 | 282 | **0.0%** |
| can_v2_gpu_s2 | 90 | 8,847,360 | 11,712 | 6.95 | 227 | **0.0%** |

Reward terms, latest (per step, after weights; what the policy has learned to do):

| run | reach L | reach R | reach both | touch one | touch both | lift (gripped) | carry to person | pin on body (penalty, v2) | success bonus (v1) | success bonus (v2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| can_bc_ft_gpu | 0.031 | 0.032 | 0.018 | 0.014 | 0.022 | 0.005 | 0.035 | -0.010 | 0.000 | 0.067 |
| can_v2_gpu_s1 | 0.024 | 0.024 | 0.004 | 0.000 | 0.000 | 0.000 | 0.000 | -0.000 | 0.000 | 0.000 |
| can_v2_gpu_s2 | 0.022 | 0.022 | 0.003 | 0.000 | 0.000 | 0.000 | 0.000 | -0.001 | 0.000 | 0.000 |

![training curves](training_curves.png)

v1 (`can_learn_gpu_s*`, stopped at iteration ~200): learned to drag the can off the table, tip it and pin it against its belly with both forearms, which paid the contact reward without a lift. v2 blocks that. Reading it: `reach` rising means the wrists find the can; `touch both` means the clamp; `lift` and `carry` are the pick-up and the move to the person; success needs the can within 4 cm of the handover point, both wrists touching, held for 10 steps. Earlier run on the original rewards: 0% after 59M steps (the policy learned to knock the object off the table to end episodes early); see `.codex-logs/policy_report.md`.
