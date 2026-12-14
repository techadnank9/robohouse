# GPU training status (auto-updated)

Updated 2026-12-13 18:11 PST. Task: `nist_arena/can_handover_g1_learn2` (v2: upright-gated grip/lift/carry rewards, penalty for pinning the can against the body, can-tilt termination at 70 deg, scripted controller passes 10/10 under these rules; braced Unitree G1 picks up the can and holds it at the handover point; staged rewards, same success test as the benchmark task). PPO (rlkit), MuJoCo Warp on one NVIDIA H200 (Nebius), 4,096 parallel envs. GPU now: 100 %, 18906 MiB.

| run | iteration | env steps | steps/s | episode return | episode length | **success** |
|---|---:|---:|---:|---:|---:|---:|
| can_bc_ft_gpu | starting | | | | | |
| can_v2_gpu_s1 | 50 | 4,915,200 | 13,729 | -0.40 | 151 | **0.0%** |
| can_v2_gpu_s2 | 20 | 1,966,080 | 14,368 | 1.61 | 96 | **0.0%** |

Reward terms, latest (per step, after weights; what the policy has learned to do):

| run | reach L | reach R | reach both | touch one | touch both | lift (gripped) | carry to person | pin on body (penalty, v2) | success bonus (v1) | success bonus (v2) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| can_v2_gpu_s1 | 0.018 | 0.018 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | -0.002 | 0.000 | 0.000 |
| can_v2_gpu_s2 | 0.018 | 0.018 | 0.001 | 0.000 | 0.000 | 0.000 | 0.000 | -0.002 | 0.000 | 0.000 |

![training curves](training_curves.png)

v1 (`can_learn_gpu_s*`, stopped at iteration ~200): learned to drag the can off the table, tip it and pin it against its belly with both forearms, which paid the contact reward without a lift. v2 blocks that. Reading it: `reach` rising means the wrists find the can; `touch both` means the clamp; `lift` and `carry` are the pick-up and the move to the person; success needs the can within 4 cm of the handover point, both wrists touching, held for 10 steps. Earlier run on the original rewards: 0% after 59M steps (the policy learned to knock the object off the table to end episodes early); see `.codex-logs/policy_report.md`.
