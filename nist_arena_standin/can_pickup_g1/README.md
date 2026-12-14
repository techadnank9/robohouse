# G1 can tasks (stand-ins, experimental)

**Hand-written MuJoCo, not a Unity export and not the official arena. No policy has passed either task yet.**

| Folder | Task | Success (ours, provisional) |
|---|---|---|
| `can_pickup_g1/` | Braced Unitree G1 (29 DoF, no hands) clamps a 14 cm can between both wrists and lifts it off a table | can at least 8 cm above its rest height, both wrists touching, held 10 control steps |
| `can_handover_g1/` | Same, then holds the can at a handover point 12 cm up and 4 cm forward (yellow marker, where a person's hand would be) | can within 4 cm of the point, both wrists touching, held 10 steps |

- Both arms act (14 joints, `position_offset`, scale 0.8); every other joint holds `stand`; the torso is braced as in `nist_arena/drawer_g1`.
- The can's start position is seeded (2 cm in x and y). No camera, no object or person detection, no release.
- Both pass `python -m taskdef inspect`. Not yet run through `scripts/check_arena_export.py` or hbench.

Train, from `third_party/kinema/kinema-modules` (fetch the robot first: `python -m taskdef robots fetch g1`):

```sh
.venv-kinema/bin/python -m rlkit train --task-spec ../../../nist_arena_standin/can_pickup_g1/task.yaml \
  --backend mujoco_cpu --device cpu --envs 64 --iters 600 --seed 1 --run-name can_g1_s1
# CUDA machine: --backend mjwarp --device cuda --envs 4096
```

Status, Dec 13 16:25, Apple M5 CPU: **no policy has lifted the can.**
- Round 1 (8 seeds, stopped at iteration 280 of 600): 0% success. Playback showed the arms swatting the can off
  the table; the task ended the episode when the can fell, and with per-step penalties that made knocking it
  away the cheapest strategy.
- Fix now in `task.yaml`: no early termination on a fallen can, a penalty for a dropped can instead, lower
  action-rate penalty, action scale 0.8 to 0.4. `can_handover_g1/task.yaml` still has the round-1 settings.
- Round 2 (4 seeds with the fix, 4 at scale 0.8 stopped early): 0% success at iteration 380 of 500.
