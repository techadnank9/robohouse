# hbench: reproducible humanoid benchmarks

**Humanoid claims are marketing videos. This is a results file you can rerun.**

hbench runs a humanoid through seeded, NIST-style tasks and writes a scorecard anyone can regenerate to the same numbers. Built in one day at RoboHouse Hack, Track 3 (Humanoids, powered by Ultimate Bots). We benchmark existing controllers; we do not train or modify them.

> Agents and teammates: start with [HANDOFF.md](HANDOFF.md) (current status, blockers, next steps) , [TASKS.md](TASKS.md) (pending work and owners) and [docs/WORKLOG.md](docs/WORKLOG.md) (what changed, newest first).


**Live GPU training stats:** [docs/training/STATUS.md](docs/training/STATUS.md), updated every 10 minutes from the Nebius H200.

## Videos

| Video | What it shows |
|---|---|
| [Unity Editor, Play mode](docs/media/videos/unity_editor_handover.mp4) | Screen recording of Unity 6: the G1 hands the can to the seated person |
| [Dex3 handover, furnished room](unity_real_scene/g1_dex3_can_handover_room.mp4) · [close-up](unity_real_scene/g1_dex3_can_handover_room_close.mp4) | One-hand finger grasp, carry, release on the palm (50/50) |
| [Kitchen](docs/media/videos/g1_dex3_kitchen.mp4) · [Café](docs/media/videos/g1_dex3_cafe.mp4) · [Office](docs/media/videos/g1_dex3_office.mp4) | The same Dex3 handover in Sand3D-furnished rooms |
| [Can, clamp](unity_real_scene/g1_can_handover_real_scene.mp4) · [Bottle to palm](unity_real_scene/g1_bottle_handover_real_scene.mp4) · [Mug](unity_real_scene/g1_mug_handover_real_scene.mp4) | Earlier two-wrist handovers in the Unity room |

## The G1 hands a can over with its fingers (Dex3 hands)

![G1 with Dex3 hands hands a can to a seated person](docs/media/unity_real_dex3.jpg)

One-hand side grasp with the thumb opposing two fingers, upright carry, present, and release once the person's
palm takes the weight: **50/50** (Wilson 95% CI 92.9–100%), fingers-open ablation **0/50**, **100/100 reproduced**.
`nist_arena/can_hand_g1_dex3`, `docs/G1_DEX3_HANDOVER.md`; video `unity_real_scene/g1_dex3_can_handover_room.mp4`.

## Learned policy: the G1 picks up the can from a neural network

![learned policy gripping the can](docs/media/unity_bc_policy_live.png)

A neural network (no script at run time) succeeds on **31/50 unseen seeds (62%, Wilson 95% CI 48–74%)** on
`nist_arena/can_handover_g1`: behaviour cloning from the scripted controller with DAgger (the expert relabels the
learner's own states) and anticipatory targets. Per-trial results: `docs/training/bc_can_unseen_trials.jsonl`; method and
every failed variant: `docs/training/BC_REPORT.md`. It is now being fine-tuned with PPO on the Nebius H200
(`scripts/gpu/finetune_can_bc.sh`), with rewards that block the two shortcuts pure PPO found
(`docs/training/PPO_DIAGNOSIS.md`: knocking the object off the table; tipping the can and pinning it against the body).
Live stats: [docs/training/STATUS.md](docs/training/STATUS.md).

## The G1 hands a can to a person

![G1 holds a red can out to a person, Unity](docs/media/unity_real_can.jpg)

`nist_arena/can_handover_g1`: **46/50** through hbench, reproduced 50/50. Same furnished Unity room; video `unity_real_scene/g1_can_handover_real_scene.mp4`.

## The G1 hands a bottle to a person and lets go

![G1 places a bottle on a seated person's open palm, Unity](docs/media/unity_real_bottle.jpg)

`nist_arena/bottle_handover_g1`: the braced G1 picks up a bottle, sets it on an open palm and releases it.
**37/50** through hbench, **50/50 reproduced** (on the author's machine and again on a second Mac). Rendered in a
furnished Unity room (Poly Haven CC0, Microsoft Rocketbox avatar MIT); see `unity_real_scene/`.

## Live in Unity: Unitree G1 picks up a mug and hands it over

![G1 mug handover rendered live in Unity (URP)](docs/media/unity_live_mug_1.png)

MuJoCo (through Kinema) steps the physics and the grasp/handover controller; Kinema's Unity render player draws every
frame live with URP lighting and shadows. Mug handover: **49/50** through hbench, reproduced 50/50.

```bash
RENDERLINK_PLAYER=$PWD/scripts/kinema_player_big.sh HB_SHADING=urp \
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/unity_live.py mug   # or: can
```

### Scenes (Unity, cinematic URP, `factory` look)

| Kitchen | Café | Office |
|---|---|---|
| ![kitchen](docs/media/unity_kitchen_factory_1.png) | ![cafe](docs/media/unity_cafe_factory_1.png) | ![office](docs/media/unity_office_factory_1.png) |

Rooms come from `scripts/make_scenes_sand3d.py`, furnished with real 3D models from [Sand3D](https://sandflow.ai/sand3d/) SimReady (NVIDIA SimReady assets as sand3d programs, CC-BY-4.0, exported by `scripts/sand3d_export.py`; attributions in `assets/sand3d/assets.json`). Every added object is visual only (no contacts), so the physics, and the
49/50 handover result, are identical across scenes. `bash scripts/capture_unity_scenes.sh factory kitchen cafe office`
opens each one live in Unity and saves screenshots. Live: `scripts/unity_live.py kitchen` (or `cafe`, `office`, `mug`, `can`).

![Results](docs/media/results.png)
![Infrastructure](docs/media/infra.png)

## Headline results (simulation, every trial reproduced)

**Unitree G1 walking** with Unitree's own pretrained policy, MuJoCo, 40 seeded trials per task per controller (`examples/g1_walk/`):

| Task (NIST proxy) | 0.5 m/s command | 0.8 m/s command | Paired exact McNemar |
|---|---|---|---|
| walk_flat (control) | 40/40 | 40/40 | p = 1 |
| curb_step (Curbs) | 19/40 | 28/40 | **p = 0.004** (9 seeds only 0.8 passes, 0 the reverse) |
| ramp_traverse (Ramps) | 35/40 | 40/40 | p = 0.06 |
| step_field (Step fields) | 33/40 | 29/40 | p = 0.39 |
| walk_push (not in NIST list) | 31/40 | 36/40 | p = 0.06 |

- **Capability edge from difficulty curves:** curbs 100% below 3.8 cm and 0% above 5.5 cm; ramps 100% up to 9.3°, then 44%; lateral shoves survived up to about 190 N.
- **Paired seeds matter:** both controllers saw identical terrain on every seed. The unpaired Fisher test on curbs gives p = 0.07 and misses the effect.
- **Unity Kinema** (the Track 3 pipeline), on Kinema's tutorial reach task (`examples/kinema/`): PPO policy 50/50, weak 25-iteration policy 6/50.
- **Unity → Kinema → hbench, end to end:** scenes authored in the Unity Editor (6000.7) and exported with Kinema's exporter (`nist_arena/`, hbench-built, not the official arena). 50 seeded trials per policy, same seeds, paired exact McNemar:
  - Panda arm, v2 exports (`examples/kinema_nist_unity/`): drawer 50/50 vs 0/50 for a 25-iteration policy (p = 2e-15), lever latch 50/50 vs 46/50 (p = 0.13, too easy to separate controllers). Version 1 of the drawer could be opened without the bar (fingers behind the panel); Kaushik's review caught it and v1 results were withdrawn.
  - Unitree G1, right arm, torso braced (`examples/kinema_nist_g1/`): drawer 50/50 vs 38/50 for a 100-iteration policy (p = 5e-4), lever latch 50/50 vs 0/50 (p = 2e-15). Dose-response (500 / 100 / 25 iterations / no action): drawer 50 / 39 / 0 / 0, lever 50 / 0 / 0 / 0.
- **Policy latency before/after** ([docs/LATENCY.md](docs/LATENCY.md)): ONNX Runtime vs PyTorch eager, 10,000 calls: tutorial policy 0.0333 to 0.0061 ms mean (5.5x, actions match to 1.9e-06); Unity drawer policy 6.5x (actions match to 3.3e-06); **Unitree G1 drawer policy 0.0452 to 0.0070 ms (6.5x, actions match to 2.4e-06)**. The whole sim control loop gains only 1.4% (G1) to 3.9%, because physics is 96 to 98% of each tick; all clear 50 Hz by at least 7x.
- **NIST arena stand-in** (Kinema + Panda, `examples/kinema_nist_standin/`, NOT the official arena; our thresholds): strong PPO vs 25-iteration policy, 50 seeded trials each: cabinet 50/50 vs 2/50, door 49/50 vs 0/50, drawer 41/50 vs 0/50 (all paired p < 1e-12), lever latch 50/50 vs 50/50 (too easy from the Panda's home pose: does not discriminate). 400/400 reproduced.
- **Cross-machine (Nebius H200 VM, Linux x86):** 568/595 trials bit-exact and **595/595 identical outcomes** vs the Mac; GPU physics 12.3x CPU at 4,096 envs ([docs/nebius/README.md](docs/nebius/README.md)).
- **Reproducibility:** `hbench verify` reruns every seed and diffs a hash of the final state. All real-physics runs reproduce exactly.

All thresholds and terrain ranges are ours and marked `provisional: true`. NIST publishes the task list but no pass criteria ([docs/nist_source.md](docs/nist_source.md)).

## Quickstart

```bash
git clone https://github.com/techadnank9/robohouse && cd robohouse
uv venv && uv pip install -e '.[dev]' mujoco torch
bash scripts/fetch_g1.sh          # Unitree G1 models + pretrained walking policy (third_party/, gitignored)
bash scripts/demo.sh              # 13 s live demo: run, verify, catch a broken sim, paired comparison
```

Core commands:

```bash
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --workers 4        # seeded trials, scorecard
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --controller rl_walk_0.8
hbench verify results/<run> --sample 0                                       # rerun every seed, diff hashes
hbench compare results/<a> results/<b>                                       # paired McNemar + Fisher per task
hbench power --runs results/<a> results/<b>                                  # how many trials you would need
hbench leaderboard examples results --out leaderboard/
hbench explain results/<run>                                                 # LLM failure analysis (NEBIUS_API_KEY)
```

## What a run produces

```
results/<run_id>/
  trials.jsonl      one record per trial: seed, success, failure reason, state_hash, conditions, timing
  manifest.json     everything to reproduce: suite hash, seeds, adapter + kwargs, model/policy hashes, git, platform
  suite.yaml        exact copy of the suite used
  verify.json       rerun result: N/N reproduced or the list of drifted trials
  scorecard.html    one offline file: rates with n and Wilson 95% CI, difficulty curves, latency,
                    failure gallery, trial videos, LLM analysis (labelled), regenerate command, manifest
  videos/           per-trial MP4 (sim) or top-down trace SVG
```

## Getting Kinema and Domain Randomizer

Kinema and Domain Randomizer are pre-release Unity software and are **not in this repo**. Download them from the organizers' Track 3 doc, "Unity pipeline quick start: Kinema and Domain Randomizer" (first tab, "Files" table): `kinema-modules.zip`, and the `Domain Randomizer` folder with the package tarball, its `.sha256` and `HANDOVER.md`. The doc link is in the team chat; it is left out here because this repo is public and the doc asks that its files and links stay inside the team.

Unzip Kinema to `third_party/kinema/kinema-modules` (gitignored), then follow [docs/KINEMA.md](docs/KINEMA.md).

## Unity scenes, Kinema exports and the G1 viewer

The stations under `nist_arena/` are built in the Unity Editor by a script and exported with Kinema. They are
hbench-built stand-ins, **not the official NIST arena** (the official scene has not been received).

| Folder | Robot | Task |
|---|---|---|
| `nist_arena/drawer`, `nist_arena/lever_latch` | Panda arm | Pull a drawer open by its bar; press a spring-return lever |
| `nist_arena/drawer_g1`, `nist_arena/lever_latch_g1` | Unitree G1, right arm, torso braced | Same two stations, placed inside the G1's reach |

- **Rebuild the scenes:** copy `unity/Assets/HBenchArena/Editor/*.cs` into a Unity 6000.7 project that has the
  Kinema scene-to-MJCF package, then use the `HBench` menu (`Build Stand-in Arena (Panda)` or `(Unitree G1)`,
  and `Show ...` to open a scene and frame its station), or run
  `-executeMethod StandinArenaBuilder.BuildAndSave` in batch mode.
- **Export:** `Kinema > Export Selection as Task...`, or Kinema's batch exporter. The scene holds only the
  station; the robot comes from the simulator, so no robot is visible in the Unity scene itself.
- **Criteria, version history, training commands and results:** [nist_arena/README.md](nist_arena/README.md).
- **Unity-rendered video and a Domain Randomizer dataset:** [docs/UNITY_RENDER_AND_DR.md](docs/UNITY_RENDER_AND_DR.md). Kinema's render server drew an 8 s URP video of the G1 opening the drawer, and Domain Randomizer wrote 40 labelled frames of the drawer station (pull bar, front, carcass) with varied opening, light and camera. Recipes and text outputs are committed; the renders are not.
- **G1 picks up a can and holds it out for handover** (`nist_arena/can_handover_g1/`, hand-written stand-in, scripted controller, `suites/g1_can_handover.yaml`, runs in `examples/g1_can_handover/`): 46/50 through hbench with 50/50 reproduced, against 0/50 without the raise step (paired p = 2.8e-14). A Panda gripper pick-and-place by script is in `examples/pick_place_scripted/` (39/50, 31/50).
- **See the G1 do it in Unity:** `policies/standin_drawer_g1/` has the trained drawer policy (ONNX) and the
  steps to build Kinema's standalone viewer, which runs the policy live in a Unity window. The built app is not
  in this repo because it embeds Kinema.

**Unity export, reproducible:** `bash scripts/setup_unity_project.sh && bash scripts/unity_build_export.sh` rebuilds the Unity scenes and re-exports them through Kinema headless; on a second machine all four exports matched the committed files exactly.

## Adapters (one interface, many sims)

| Adapter | What it runs | Status |
|---|---|---|
| `g1_real` | **Physical Unitree G1**: Unitree's walking policy via their `deploy_real` logic + hbench trials and safety gates (operator remote gates, tilt auto-damping, speed/time caps); MuJoCo backend for dry runs. Runbook: [docs/G1_REAL.md](docs/G1_REAL.md) | dry run 15/15; not yet run on hardware |
| `g1_handover` | **Scripted drink hand-over on the physical G1**: IK waypoints (reach within 1 mm, no arm-body contact), right arm only via Unitree's `rt/arm_sdk` while the stock controller stands, optional Dex3 grip, operator-gated and operator-scored. Runbook: [docs/G1_HANDOVER.md](docs/G1_HANDOVER.md), preview `docs/media/g1_handover_preview.mp4` | preview 5/5 reproduced; not yet run on hardware |
| `g1_walk` | Unitree G1, Unitree's pretrained RL walking policy (unitree_rl_gym), seeded curb / ramp / step field / push terrain, MuJoCo | verified, 400/400 reproduced |
| `mujoco_g1` | Unitree G1 (mujoco_menagerie) standing posture hold: push recovery, slopes | verified, 160/160 reproduced |
| `kinema` | Unity Kinema task.yaml exports + trained rlkit policies (Kinema's own venv, via the process protocol) | verified on tutorial task; NIST arena export pending |
| `unity` | ML-Agents side channel + C# harness (`unity/Assets/HBench`) | compiles (ci/csharp-check), never run in an Editor |
| `process` | any sim behind a JSON-lines stdio/TCP bridge (ROS, vendor API) | verified with mock shim |
| `mock` | deterministic synthetic sim for tests | synthetic only |

Setup for each: [docs/KINEMA.md](docs/KINEMA.md), [docs/PROCESS_PROTOCOL.md](docs/PROCESS_PROTOCOL.md), [unity/SETUP.md](unity/SETUP.md).

## Latency, control frequency, throughput

The Track 3 brief asks for measured latency or frequency with before-and-after numbers.
- **Per tick:** every trial records policy and physics wall time. The scorecard reports the control rate achievable against the policy's required 50 Hz, and the real-time factor. G1 walking: about 0.06 ms policy plus 0.2 ms physics per tick, roughly 3,500 Hz achievable.
- **Throughput:** `--workers N` runs trials in parallel with results identical to serial (same state hashes). 200 G1 trials went from 9.1 to 15.1 trials/s with 4 workers.
- **Not compared by verify:** timing varies between runs, so it is reported but excluded from reproducibility checks.

## Statistics

Wilson 95% intervals on every rate, with n always shown. Medians and IQR on successful trials only, plus a bootstrap CI. Exact McNemar when two runs share seeds (paired), Fisher exact otherwise. Power analysis for planning sample sizes. No p-value is adjusted for multiple tasks. Details: [docs/STATISTICS.md](docs/STATISTICS.md).

## Reproducibility model

Per-trial seeds come from `hbench.types.trial_seed(base_seed, task_index, trial_index)`. Every random choice (start jitter, terrain, push size and timing) comes from that seed. `state_hash` is the SHA-256 of the final robot and object state rounded to 4 decimals. MuJoCo plus single-threaded torch reproduce exactly on the same machine and build. Across machines, drift can be legitimate, and `verify` says when it runs on a different OS or CPU than the original.

## Architecture

```
hbench/
  cli.py          run, report, verify, compare, explain, power, leaderboard
  runner.py       trial loop, crash isolation, resume, --workers parallelism
  suite.py        suites/*.yaml -> tasks x seeds
  metrics.py      per-trial record, conditions, timing
  stats.py        Wilson, bootstrap, aggregation
  power.py        McNemar, Fisher, sample sizes
  report.py       scorecard.md / scorecard.html
  compare.py      side-by-side comparison
  manifest.py     reproduction manifest (home folder redacted as ~)
  adapters/       mock, mujoco_g1, g1_walk, kinema, process, unity
suites/           baseline, smoke, g1_walk, mujoco_g1, kinema_tutorial, workshop
examples/         committed runs (scorecards, trials, verify results)
scripts/          demo.sh, fetch_g1.sh, build_site.py, nebius_setup.sh, nebius_run.sh
nist_arena/       Unity-authored stations exported with Kinema (props.xml, task.yaml per task); stand-ins
policies/         trained policies as ONNX, with viewer build steps
unity/            C# harness for ML-Agents projects; HBenchArena/Editor scene builder for the stations
ci/               GitHub Actions workflow (move to .github/workflows to enable), C# compile check
```

Interfaces between parts are in [CONTRACT.md](CONTRACT.md).

## What we built today vs reused

- **Reused:** MuJoCo, PyTorch, Unitree G1 models (mujoco_menagerie, unitree_rl_gym), Unitree's pretrained walking policy, Unity Kinema (pre-release, shared by the organizers), ML-Agents, the NIST task list.
- **Built today:** everything in `hbench/`, the suites, terrain generation, the C# harness, scripts, scorecards and statistics.
- **Also built today:** the drawer and lever stations in Unity (scene builder, task definitions, rewards and pass criteria) for the Panda arm and the Unitree G1.
- **Also trained today:** PPO policies with Kinema's trainer on CPU, used only as benchmark subjects: two on the tutorial task (23 s and 4 s), and strong and weak policies on each Unity-authored station (50 s to 2.5 min each).

## Known limits

- Simulation only. No result here is a claim about a physical robot.
- Thresholds and terrain ranges are ours (provisional). NIST has not published pass criteria.
- Determinism holds per build and per machine.
- The official NIST arena scene is not in hand. The Unity-authored stations are our own stand-ins, and only drawer and lever latch are exported from Unity.
- The G1 manipulation tasks use the right arm only with the torso held by a static brace; there is no balance controller. Unbraced, the robot tips over.
- Trained arms move unrealistically fast (peak hand speed about 2.7 m/s on the Panda, above 5 m/s on the G1).
- The stations do not vary between trials; only the robot's start pose is seeded.
- Camera-based policies are not supported by the Kinema shim yet.

## Optional extras

- **LLM analysis:** `NEBIUS_API_KEY=... hbench explain <run>` writes a labelled analysis from summary statistics only. The key is read at runtime and never stored.
- **ML-Agents on Python 3.10:** `uv pip install --no-deps mlagents-envs && uv pip install grpcio "protobuf<3.21" numpy cloudpickle pyyaml gym pettingzoo Pillow filelock`.
- **CI:** copy `ci/hbench.yml` into `.github/workflows/`. It needs a GitHub token with `workflow` scope.
- **Results site:** `python scripts/build_site.py` writes `site/` (landing page, leaderboard, scorecards, videos).
