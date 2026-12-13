# nist_arena: Kinema exports

**hbench-built stand-in, not the official arena.** These two tasks were built by us from Unity primitives
because the official NIST arena scene from Ultimate Bots had not arrived. They contain no Kinema or Unity
package code, only our own scene exported to MJCF and `task.yaml`.

| Folder | Task name | Apparatus | Success (pass criterion) | Where the threshold comes from |
|---|---|---|---|---|
| `drawer/` | `standin_drawer` | Drawer on a slide joint (0 to 0.22 m travel, damping 8), pull bar in front; the front panel is shrouded by the carcass so only the bar can be pulled | `open < 0.03`: pull bar within 3 cm of the point 0.20 m out (drawer at least 0.17 m open), held 10 control steps | Ours. 0.20 m is the example in the team handoff contract (TASKS.md). Provisional. |
| `lever_latch/` | `standin_lever` | Spring-return lever on a hinge (0 to 50 deg, spring 6, damper 0.1) | `press < 0.03`: press point within 3 cm of where it sits at 40 deg (lever past about 26 deg), held 10 steps | Ours. Provisional. |

| `drawer_g1/` | `standin_drawer_g1` | Same drawer, 0.14 m travel, placed inside the G1's right-hand reach | `open < 0.03`: pull bar within 3 cm of the point 0.12 m out, held 10 steps | Ours. Provisional. |
| `lever_latch_g1/` | `standin_lever_g1` | Same lever, placed inside the G1's right-hand reach | `press < 0.03`, as above | Ours. Provisional. |

Not exported yet: `cabinet/`, `door/`.

## How they were made

- Unity Editor 6000.7.0f1 on macOS (Apple M4), URP 17.7.0, project created from the Editor's `urp-blank` template.
- Scene built by `unity/Assets/HBenchArena/Editor/StandinArenaBuilder.cs` (menu **HBench > Build Stand-in Arena**,
  or batch `-executeMethod StandinArenaBuilder.BuildAndSave`). Scenes: `StandinDrawer.unity` (root `DrawerTask`),
  `StandinLever.unity` (root `LeverTask`).
- Exported with Kinema's exporter in batch mode:
  `-executeMethod Sky.Kinema.Editor.KinemaTaskExporter.ExportFromCommandLine -kinemaScene <scene> -kinemaRoot <root> -kinemaOut nist_arena/<task>`
- Robot: `panda` (Kinema's bundled sample robot), base at the origin facing +x. Action: `position_offset` on the
  seven arm actuators, scale 0.25, from the `home` keyframe. The gripper is not actuated.
- Seeding: `reset: {key: home, joint_noise: 0.1}`, so seeded starts differ in the arm's joint angles. The
  apparatus itself does not vary between trials (no spawn regions).
- There is no `meshes/` folder: every collider is a box, so the exporter wrote no mesh files.

## What `open`, `press` and `reach` mean

- `open` is the distance from the drawer body (origin at the pull bar) to the fixed goal `drawer_open`.
- `press` is the distance from the lever body (origin near its free end) to the fixed goal `lever_pressed`.
- `reach` is the distance from the point between the Panda's fingertips to that same body origin.

## Self-checks run before pushing (Kinema venv, MuJoCo 3.16)

- `python -m scene2mjcf check nist_arena/drawer` and `.../lever_latch`: round trip passes, joint range and
  motion errors below 1e-7.
- `python -m taskdef inspect --task-spec nist_arena/<task>/task.yaml`: both parse and compile.
- `scripts/check_arena_export.py nist_arena`: both OK (not touching at home, not solved at rest, a joint value
  reaches success, handle within 0.45 m of the fingertip).

## Version 2 (14:50): what changed and why

A contact log of the first export showed the trained arm never touched the pull bar: it wedged its fingers into a
5 mm gap behind the drawer front and dragged the panel. Version 2 closes that gap to 1 mm, shrouds the panel
edges (hood, sill, cheeks), halves the action scale (0.5 to 0.25), doubles the drawer damping and lever spring,
and adds reward terms: contact with the pull bar (+), contact with the carcass or backplate (-), action rate
and joint velocity (-). The success conditions are unchanged. **Policies trained on version 1 must be retrained.**

## Numbers for version 2 (Apple M4, MuJoCo CPU, 64 envs, `hbench --adapter kinema`, 50 seeded trials each)

| Policy | drawer | lever_latch |
|---|---|---|
| PPO 300 iterations (about 50 s) | 50/50 | 50/50 |
| PPO 100 iterations | 6/50 | 50/50 |
| PPO 25 iterations | 0/50 | 46/50 |
| Zero action | 0/50 | 0/50 |

`hbench verify --sample 0`: 400 of 400 trials reproduced exactly. In a logged drawer rollout the only robot-prop
contact is hand to pull bar.

Known weak points:
- **The lever is still too easy**: a 25-iteration policy passes 46/50. Use the drawer for strong-vs-weak contrast.
- The lever is struck by the palm, and two arm links brush the backplate on the way, despite the penalty.
- Peak hand speed is still about 2.7 m/s; successful trials finish in 0.3 to 0.5 s of simulated time.
- The apparatus does not vary between trials; only the arm's start pose is seeded.

## Unitree G1 variants (15:05)

`drawer_g1/` and `lever_latch_g1/` put a humanoid on the same two stations: `robot: g1` (menagerie Unitree G1,
29 DoF, no hands), standing at the origin on its `stand` keyframe.

- **Only the right arm acts**: `position_offset` on its seven joints, scale 0.8 rad. Every other joint holds the
  standing pose on its position servo. There is no balance or walking controller.
- **The torso is braced.** Two static plates, 5 mm in front of and behind the torso (`brace_front`, `brace_back`),
  keep the robot upright, as a safety gantry would. Without them it tips over as soon as the arm swings, and no
  policy learned the task in three attempts. So this measures braced right-arm manipulation, not whole-body
  loco-manipulation.
- The robot has no hands; it hooks the bar and presses the lever with its wrist link.
- A drop of the pelvis below 0.6 m is penalised every step rather than ending the episode.
- Stations sit inside the hand's sampled reach for that action scale.

Fetch the robot once, into the cache the hbench Kinema shim uses, or every trial reports `crash`:

```sh
SCENE2MJCF_CACHE=$PWD/.codex-logs/tmp/kinema-cache third_party/kinema/kinema-modules/.venv-kinema/bin/python -m taskdef robots fetch g1
```

Train (about 2.5 min per task for 500 iterations on an Apple M4), from `third_party/kinema/kinema-modules`:

```sh
.venv-kinema/bin/python -m rlkit train --task-spec ../../../nist_arena/drawer_g1/task.yaml --backend mujoco_cpu \
  --device cpu --envs 64 --iters 500 --seed 1 --run-name v5_drawer_g1_strong
```

`hbench_suite_g1.yaml` expects run dirs `runs/v5_<task>_strong`, `_it100` and `_it25` (local, gitignored).

| Policy (50 seeded trials each) | drawer_g1 | lever_latch_g1 |
|---|---|---|
| PPO 500 iterations | 50/50 | 50/50 |
| PPO 100 iterations | 41/50 | 10/50 |
| PPO 25 iterations | 0/50 | 0/50 |
| Zero action | 0/50 | 0/50 |

`hbench verify --sample 0`: 400 of 400 reproduced exactly. Caveats: peak wrist speed in a logged rollout is
above 5 m/s, successful trials finish in about 0.45 s of simulated time, the torso presses on the brace, and
the arm also touches the lever backplate and the front brace.
