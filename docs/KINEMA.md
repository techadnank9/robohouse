# Kinema adapter

Run from the hbench checkout:

```sh
.venv/bin/hbench run --suite suites/kinema_tutorial.yaml --adapter kinema --trials 3 --out /tmp/kin
.venv/bin/hbench verify /tmp/kin/<run-directory> --sample 0
.venv/bin/python -m pytest -q tests/test_kinema_adapter.py
```

The adapter starts `examples/kinema_shim/kinema_shim.py` with
`third_party/kinema/kinema-modules/.venv-kinema/bin/python`. Keep this interpreter
separate from hbench's `.venv`: Kinema uses MuJoCo 3.16 APIs; hbench uses 4.1.
Install Kinema's taskdef, warpsim, rlkit and their dependencies in that venv as
described in its README. The shim uses the existing newline JSON
[process protocol](PROCESS_PROTOCOL.md); diagnostics go to `.hbench-process.log`.
Composed scene caches default to `.codex-logs/tmp/kinema-cache`; override with
`SCENE2MJCF_CACHE` if needed.
No Unity player is required: this evaluates Unity-exported tasks with Kinema's
MuJoCo CPU backend, not physics running inside Unity.

`params.task_spec` is required. Paths may be absolute, checkout-relative, or
Kinema-module-relative. `params.run_dir` is relative to kinema-modules (absolute
paths also work). The policy loader follows `rlkit eval`: `args.json`, then
`ckpt/final.pt` if present, otherwise `ckpt/latest.pt`. It overrides the saved
spec with the suite's task spec and uses normalized observations and deterministic
mean actions (argmax for discrete branches). Missing run_dir, args.json or
checkpoint selects `zero_policy`; malformed existing checkpoints are errors.

Hello reports the default tutorial task and run, MuJoCo version, backend, task
spec path/SHA256, checkpoint path/SHA256, controller and any fallback reason.
For a different suite, set `--adapter-arg task_spec=/absolute/task.yaml` and
`--adapter-arg run_dir=/absolute/run` to describe that default in hello.
Each trial also reports its actual task and policy metadata in conditions;
its params are authoritative, and an absent trial run_dir always means zero
policy. Policies (including fallback decisions) are cached per spec/run within
a shim process, so a checkpoint arriving during a run does not switch its policy.
Finish training and retain unchanged checkpoints and task/asset files before
collecting results intended for replay. Task hashes cover YAML, not referenced
props/robot meshes. Changing those assets can change results without changing
the YAML hash.

## Exporting a NIST arena from Unity

Use Kinema module 01's scene exporter and `KinemaTaskAuthoring` to export
`props.xml` plus `task.yaml`. Keep referenced meshes alongside the export and
set the task's `props` path to the exported directory. Check the export using
Kinema's `python -m scene2mjcf check <export-directory>` and
`python -m taskdef inspect --task-spec <export-directory>/task.yaml`.
Define the apparatus, robot, observations, actions and success predicate in the
exported task; the adapter reads the task's success latch and invents no NIST
thresholds. Train a compatible policy per task using `rlkit train --task-spec`.

Create one suite entry per arena task. These are path templates, not supplied
arena exports or validated NIST tests; replace the paths and timeouts with your
actual exported task configuration. Keep `provisional: true` until the source
and thresholds have been validated against the applicable procedure.

```yaml
suite: kinema_arena
trials_per_task: 3
base_seed: 42
robot: your_exported_robot
controller: rlkit_policy
fixed_dt: 0.02
tasks:
  - id: door
    category: manipulation
    scene: door
    timeout_s: 30
    success: kinema_success
    source: "workshop scene"
    provisional: true
    params: {task_spec: /exports/door/task.yaml, run_dir: runs/door}
  - id: lever_latch
    category: manipulation
    scene: lever_latch
    timeout_s: 30
    success: kinema_success
    source: "workshop scene"
    provisional: true
    params: {task_spec: /exports/lever_latch/task.yaml, run_dir: runs/lever_latch}
  - id: cabinet
    category: manipulation
    scene: cabinet
    timeout_s: 30
    success: kinema_success
    source: "workshop scene"
    provisional: true
    params: {task_spec: /exports/cabinet/task.yaml, run_dir: runs/cabinet}
  - id: drawer
    category: manipulation
    scene: drawer
    timeout_s: 30
    success: kinema_success
    source: "workshop scene"
    provisional: true
    params: {task_spec: /exports/drawer/task.yaml, run_dir: runs/drawer}
```

## Determinism and measurements

Every trial constructs one fresh CPU environment, seeds Python random, NumPy,
torch and the task-local torch generator through `KinemaVecEnv(seed=...)`, and
disables reset staggering. Inference uses one torch thread and deterministic
algorithms. Trials stop on success, termination, truncation, or the suite timeout
(rounded up to a control step). Terminal auto-reset is suppressed so the returned
qpos is the episode's terminal state, rounded to eight decimals before hbench
hashes it. The trace samples the `hand` body's origin, or the first non-world
body, at approximately 10 Hz plus the final pose. This is not necessarily the
task's offset end-effector point.

`events[0]` is a `task_start` event containing these numbers, copied by hbench
into each `trials.jsonl` record's `conditions`:

- `policy_latency_ms_mean`: mean elapsed time for observation normalization and
  policy forward/deterministic action selection (zero-action creation for fallback).
- `policy_latency_ms_p95`: 95th percentile of those elapsed times.
- `physics_step_ms_mean`: mean elapsed time around `env.step`, including physics,
  task reward/success computation and observation construction.

All use `time.perf_counter`; setup/loading is excluded. Latencies vary with host
load and are not part of the state hash or determinism verification. Simulation
time is control steps times the backend timestep and decimation. This adapter
supports state-observation declarative tasks; camera policies need a renderer
and are outside this shim's scope. The tutorial uses a Panda arm, not a humanoid.

## NIST arena stand-in (until the official export lands)

`nist_arena_standin/{drawer,lever_latch,cabinet,door}` follows the exact export layout (props.xml + task.yaml per task, `robot: panda`, geometric success predicate). It is NOT the official Ultimate Bots arena; dimensions and thresholds are ours.

```bash
K=third_party/kinema/kinema-modules
$K/.venv-kinema/bin/python scripts/check_arena_export.py nist_arena_standin      # sanity-check every task
cd $K && .venv-kinema/bin/python -m rlkit train --task-spec ../../../nist_arena_standin/drawer/task.yaml \
   --backend mujoco_cpu --device cpu --envs 64 --iters 300 --seed 0 --run-name standin_drawer_strong   # ~50 s
cd - && .venv/bin/hbench run --suite suites/kinema_nist_standin.yaml --adapter kinema --workers 4
```

When Kaushik's official export lands in `nist_arena/<task>/`: run the checker on it, copy the two stand-in suites, point `task_spec` at `nist_arena/<task>/task.yaml`, set `source: "workshop scene"`, and train the same strong + weak pair.
