# GPU training status (auto-updated)

Updated 2026-12-13 17:52 PST. Task: `nist_arena/can_handover_g1_learn` (braced Unitree G1 picks up the can and holds it at the handover point; staged rewards, same success test as the benchmark task). PPO (rlkit), MuJoCo Warp on one NVIDIA H200 (Nebius), 4,096 parallel envs. GPU now: 100 %, 12083 MiB.

| run | iteration | env steps | steps/s | episode return | episode length | **success** |
|---|---:|---:|---:|---:|---:|---:|
| can_learn_gpu_s1 | 80 | 7,864,320 | 14,611 | 7.20 | 132 | **0.0%** |
| can_learn_gpu_s2 | 50 | 4,915,200 | 15,021 | 4.28 | 109 | **0.0%** |

Reward terms, latest (per step, after weights; what the policy has learned to do):

| run | reach L | reach R | reach both | touch one | touch both | lift (gripped) | carry to person | success bonus |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| can_learn_gpu_s1 | 0.025 | 0.025 | 0.006 | 0.005 | 0.001 | 0.000 | 0.001 | 0.000 |
| can_learn_gpu_s2 | 0.022 | 0.022 | 0.003 | 0.002 | 0.000 | 0.000 | 0.000 | 0.000 |

![training curves](training_curves.png)

Reading it: `reach` rising means the wrists find the can; `touch both` means the clamp; `lift` and `carry` are the pick-up and the move to the person; success needs the can within 4 cm of the handover point, both wrists touching, held for 10 steps. Earlier run on the original rewards: 0% after 59M steps (the policy learned to knock the object off the table to end episodes early); see `.codex-logs/policy_report.md`.
