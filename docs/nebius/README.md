# Nebius H200 results (Dec 13, 16:25–16:50 PST)

VM: Nebius `gpu-h200-sxm`, 1x NVIDIA H200 (driver 580.196.07), 16 vCPU Intel Xeon Platinum 8468, Ubuntu 24.04, preemptible. Stopped after the runs.

## Cross-machine reproducibility (Mac arm64 -> Linux x86_64)
`hbench verify --sample 0` on the committed runs, rerun from their seeds on the VM (raw log: `xrepro.log`, verify files: `verify_linux.tgz`).

| Run | Bit-exact final state | Same outcome (success/failure) |
|---|---|---|
| mujoco_g1 hold_stiff / hold_soft | 80/80, 80/80 | 160/160 |
| g1_walk rl_walk_0.5 / 0.8 | 185/200, 189/200 | 400/400 |
| g1_walk video run | 14/15 | 15/15 |
| g1_real (MuJoCo backend) | 15/15 | 15/15 |
| g1_handover (preview) | 5/5 | 5/5 |
| **Total** | **568/595** | **595/595** |

Every drift was in the final-state hash only (plus one sim time); no trial changed between pass and fail. Drift sits in the chaotic tasks (walk_push, step_field) where float differences between CPUs grow over hundreds of contacts. Scorecard numbers are identical across the two machines.

## GPU physics throughput (Kinema, Unity drawer task, env steps/s; raw: `gpu_bench.log`)
| Parallel envs | MuJoCo CPU | MuJoCo Warp (H200) |
|---|---|---|
| 1 | 295 | 186 |
| 64 | 6,121 | 5,912 |
| 1,024 | 10,276 | 46,379 (4.5x) |
| 4,096 | (not run) | 126,502 (12.3x the best CPU figure) |

GPU only pays off at scale; for a single robot the CPU is faster. The same-policy-on-both-engines evaluation did not complete (silent error) and is not reported.
