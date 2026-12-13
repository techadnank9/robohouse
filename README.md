# hbench

**Humanoid claims are marketing videos. This is a results file you can rerun.**

hbench runs seeded humanoid tasks, records each outcome, and produces a portable scorecard with uncertainty and reproducibility evidence. Built for RoboHouse Hack **Track 3: Humanoids**, it measures an existing robot and controller in Unity. It does not train a policy.

## Quickstart

From this directory, with Python 3.10+ and `uv` installed:

```sh
uv venv
uv pip install -e '.[dev]'
source .venv/bin/activate
hbench run --suite suites/smoke.yaml --adapter mock
```

The run prints its results directory. Set `RUN` to that directory, then generate, verify, and regenerate the scorecard. The shell below selects the newest smoke/mock run automatically:

```sh
RUN=$(ls -dt results/smoke-mock-* | head -n 1)
hbench report "$RUN"
hbench verify "$RUN"
hbench report "$RUN"
```

Compare two controllers (the mock ships `baseline`, `cautious`, `aggressive`, which trade speed for stability):

```sh
hbench run --suite suites/smoke.yaml --adapter mock --controller cautious
RUN_B=$(ls -dt results/smoke-mock-cautious-* | head -n 1)
hbench compare "$RUN" "$RUN_B"
```

Demo drift detection (the mock perturbs its RNG with the wall clock, so `verify` must catch it):

```sh
hbench verify "$RUN" --adapter-arg drift=true    # exits 1, lists drifted trials
hbench verify "$RUN"                             # back to N/N reproduced
```

Every trial also gets a top-down trace SVG in `videos/` (a video stand-in when the sim gives no frames); the scorecard embeds a failure gallery of them inline.

Open `$RUN/scorecard.html` for the portable scorecard. Mock results are synthetic pipeline checks, not measurements of humanoid capability. For real simulation, install `uv pip install -e '.[dev,unity]'`, wire the Unity scene/controller hooks, and select `--adapter unity`; see [Unity setup](unity/SETUP.md). Confirm scene and parameter bindings before interpreting any Unity result.

The [two-minute demo](docs/DEMO.md) includes a mock fallback and preparation commands. Run the suite checks with:

```sh
.venv/bin/python -m pytest -q tests/test_suite_files.py
```

## Architecture

```text
hbench/
  types.py                shared task, suite, trial types and trial_seed
  suite.py                YAML loading and validation
  runner.py               seeded trial orchestration
  adapters/
    base.py               simulator contract
    mock.py               synthetic deterministic demo adapter
    unity.py              Unity / ML-Agents bridge
  metrics.py              trial measurements
  hashing.py              rounded final-state fingerprint
  manifest.py             environment and regeneration metadata
  stats.py                uncertainty and aggregation
  report.py               Markdown + self-contained HTML scorecards
  compare.py              run-to-run comparisons
  cli.py                  run / report / verify / compare
suites/                   baseline, smoke, workshop template
unity/Assets/HBench/       scene hooks and benchmark instrumentation
docs/nist_tasks.md        task-by-task source traceability
tests/                    component and suite checks
```

The runner consumes `SuiteConfig` and calls a simulator adapter. Adapters return trial outcomes, event logs, pose traces, and final state; the runner turns these into `TrialRecord` rows. Reporting uses the saved rows and manifest. Swap the adapter to evaluate another simulator while preserving the results contract.

## Results layout

```text
results/<suite>-<adapter>-<YYYYmmdd-HHMMSS>/
  trials.jsonl            one TrialRecord per trial, including seed and state_hash
  manifest.json           suite hash, robot/controller, seeds, git, platform,
                          packages, timestamps, exact regeneration command
  suite.yaml              copy of the suite used
  verify.json             sampled rerun checks, field diffs, reproduction badge
  scorecard.md
  scorecard.html          self-contained, no network needed
  videos/                 optional <task_id>_<trial_index>.mp4
```

`hbench compare` writes `compare.md` and `compare.html`. Keep the full run directory when sharing a scorecard: it contains the inputs and provenance needed to audit or rerun the claim.

## Statistics

Success rates show **n** and a **Wilson 95% interval**. Completion time is **median + IQR on successful trials only**, with a seeded bootstrap 95% confidence interval for the median; there is no completion-time estimate when no trial succeeds. Failure counts remain visible, so faster times among a small successful subset cannot conceal failures. Sample counts are always shown; smoke's five trials per task are a demo, not strong evidence of reliability. Category and overall summaries supplement the individual task results.

## Reproducibility model

`trial_seed(base_seed, task_index, trial_index)` derives each trial seed using:

```python
(base_seed * 1_000_003 + task_index * 10_007 + trial_index) % (2**31 - 1)
```

Task order therefore matters. Preserve the exact saved suite, fixed physics step, adapter, robot, controller, build, and machine. The manifest records the seed list, suite SHA-256, environment, git state, and regeneration command. `state_hash` fingerprints the final robot/object poses after rounding numeric values to four decimal places; it is a final-state check, not proof that every intermediate physics step matched.

`hbench verify` reruns sampled seeds and records field differences in `verify.json`, with `reproduced`, `drifted`, or `not_verified` status. A reproduced sample is evidence only for the trials and fields checked. Regenerate the report after verification to include its badge.

**Unity physics determinism holds only for the same build on the same machine.** Seeds alone do not establish cross-platform reproducibility. Retain the Unity build and controller assets alongside the run when publishing evidence.

## What we built today vs what we reused

**Reused:** Unity, ML-Agents, the organizers' humanoid and controller, and the NIST task list.

**Built today:** everything in `hbench/` and `unity/Assets/HBench`: orchestration, seeded resets, instrumentation, result serialization, manifests, verification, statistical summaries, reports, and comparisons. The suite files and traceability documents make our benchmark choices inspectable.

## Which tasks trace to NIST and which are provisional

The [NIST proposal](https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark) lists 19 tasks, including cognition. Our [traceability table](docs/nist_tasks.md) accounts for every one. Baseline maps nine of those tasks and adds `walk_flat` as an hbench control task; cognition is out of scope for v1. Smoke selects `walk_flat`, `ramp_traverse`, and `move_tote` for 15 trials total. Baseline runs 10 tasks × 10 trials.

NIST publishes **no numeric thresholds, apparatus dimensions, or timing limits on this page**. Every baseline/smoke criterion and numeric setting is our provisional choice: `provisional: true` with `params.threshold_source: "provisional (hbench)"`. A NIST source URL identifies task-list provenance, not validation or endorsement of our thresholds. `walk_flat` is not a named NIST task.

`workshop.yaml` is a template, with `TODO` scene identifiers and `source: "workshop scene"`. Replace its placeholders with organizer-supplied definitions before use. Only mark a task non-provisional when organizers supply the actual pass criteria, resolve the remaining provisional thresholds, and record their criterion reference.

## Track 3 and deployment

For Track 3, the contribution is a repeatable evaluation layer around the organizers' humanoid and controller. The deployment path is practical: any lab can publish a results file with its build, suite, seeds, and manifest; buyers can compare procurement evidence under matched conditions; robot teams can use the runner and comparison output for regression gates in CI. Gate thresholds and acceptance decisions must be chosen by that team. Transfer to physical hardware requires an appropriate adapter and real-world validation.

## Unity Kinema (the Track 3 pipeline)

Unity's Kinema splits robot learning: Unity authors scenes and renders, Python runs MuJoCo physics. hbench drives Kinema's Python side through the process adapter (Kinema pins MuJoCo 3.16 and lives in its own venv): any `task.yaml` exported from Unity becomes an hbench task, its own success predicate is the pass criterion, and a trained `rlkit` policy is the controller. See [docs/KINEMA.md](docs/KINEMA.md); the NIST arena export (door, lever latch, cabinets, drawers) drops in as one suite entry per task.

Proof on Kinema's tutorial reach task (`examples/kinema/`): PPO trained 150 iterations on CPU (23 s) passes **50/50**, a 25-iteration policy passes **6/50**; **100/100 trials reproduced exactly**.

## Latency, control frequency, throughput

Each trial records policy and physics wall time per control tick; the scorecard reports achievable control rate against the policy's required 50 Hz and the real-time factor (G1 walking: ~0.06 ms policy + ~0.2 ms physics per tick, ~3,500 Hz achievable). Timing is reported, never compared by `verify`. `hbench run --workers N` runs trials in parallel with results identical to serial (same state hashes): 200 G1 walking trials went from 9.1 to 15.1 trials/s with 4 workers.

## Results so far (real physics, all reproduced)

Unitree's pretrained G1 walking policy, MuJoCo, 40 seeded trials per task per controller, `examples/g1_walk/`. `hbench verify --sample 0`: **400 of 400 trials reproduced exactly.**

| Task (NIST proxy) | rl_walk_0.5 | rl_walk_0.8 | Paired exact McNemar |
|---|---|---|---|
| walk_flat (control) | 40/40 | 40/40 | p=1 |
| curb_step (Curbs) | 19/40 | 28/40 | **p=0.004** (9 seeds only 0.8 passes, 0 the reverse) |
| ramp_traverse (Ramps) | 35/40 | 40/40 | p=0.06 |
| step_field (Step fields) | 33/40 | 29/40 | p=0.39 |
| walk_push (not NIST) | 31/40 | 36/40 | p=0.06 |

Difficulty curves (rl_walk_0.5) locate the capability edge: curbs **100% below 3.8 cm, 0% above 5.5 cm**; ramps 100% up to 9.3 deg, 44% beyond; lateral shoves survived up to ~190 N, 56% at 190-236 N. The same seeds for both controllers make the comparison paired: the unpaired Fisher test on curbs gives p=0.07 and would have missed the effect. All thresholds and ranges are ours (provisional); this is simulation only.

## Real-physics backend: Unitree G1 in MuJoCo

A second sim behind the same adapter interface, so the pipeline is proven on genuine physics on any laptop:

```sh
uv pip install mujoco && bash scripts/fetch_g1.sh      # G1 model from google-deepmind/mujoco_menagerie
hbench run --suite suites/mujoco_g1.yaml --adapter mujoco_g1 --adapter-arg capture_video=true
hbench run --suite suites/mujoco_g1.yaml --adapter mujoco_g1 --controller hold_soft
hbench verify results/<run> --sample 0 --adapter-arg capture_video=false
```

Tasks: `stand_still`, `push_recovery_lateral` (seeded 100-200 N torso shove), `push_recovery_sagittal` (20-80 N), `slope_stand` (seeded 0-6 deg pitch/roll, proxy for NIST "Pitch & Roll Ramps"). Controller is a posture hold on the G1's own position actuators, no training: `hold_stiff` (stock gains) vs `hold_soft` (40%). Committed example (`examples/mujoco_g1/`): hold_stiff 57/80, hold_soft 46/80, **80/80 reproduced exactly on both**, MP4 per trial embedded in the scorecard. All thresholds provisional.

## Walking: Unitree's pretrained RL policy on NIST-style terrain

`g1_walk` runs Unitree's own pretrained G1 locomotion policy (`unitree_rl_gym/deploy/pre_train/g1/motion.pt`, BSD-3) exactly as their MuJoCo deploy script does. We do not train or modify it; we only set the commanded speed (`rl_walk_0.5` or `rl_walk_0.8` m/s).

```sh
uv pip install mujoco torch && bash scripts/fetch_g1.sh
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --adapter-arg capture_video=true
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --controller rl_walk_0.8
```

Every trial gets fresh, seeded terrain: `curb_step` (2-10 cm curb, proxy for NIST "Curbs"), `ramp_traverse` (3-12 deg, NIST "Ramps"), `step_field` (0-6 cm blocks, NIST "Step fields"), `walk_push` (100-300 N shove while walking), plus a `walk_flat` control. Success = pelvis reaches 3 m without falling or leaving a 1.2 m lane. Ranges and goal are ours (provisional). Torch runs single-threaded so reruns reproduce exactly.

## Any other sim: the process adapter

If the robot is driven through ROS, a vendor API, or a custom Unity bridge instead of ML-Agents, write a small shim that speaks newline-delimited JSON over stdio or TCP: see [docs/PROCESS_PROTOCOL.md](docs/PROCESS_PROTOCOL.md) and `examples/process_shim/`.

```sh
hbench run --suite suites/smoke.yaml --adapter process --adapter-arg cmd="python examples/process_shim/mock_shim.py"
```

## LLM failure analysis (optional, Nebius AI Studio)

```sh
export NEBIUS_API_KEY=...        # Nebius AI Studio key; read at runtime, never written to disk
hbench explain "$RUN"            # writes analysis.md and adds an Analysis section to the scorecard
```

The model (default `Qwen/Qwen3-30B-A3B-Instruct-2507`, temperature 0) sees only the summary statistics and is told never to invent numbers or NIST thresholds. The section is labelled LLM-written; the tables remain the result. Mock runs get a fixed "synthetic data" disclaimer prepended in code.

## Unity install notes

`mlagents-envs` 1.1 pins an old grpcio that does not build on recent Python. On Python 3.10:

```sh
uv venv -p 3.10 && uv pip install -e '.[dev]'
uv pip install --no-deps mlagents-envs
uv pip install grpcio "protobuf<3.21" numpy cloudpickle pyyaml gym pettingzoo Pillow filelock
```

## CI regression gate

`ci/hbench.yml` (copy it to `.github/workflows/` to enable) runs the tests, the smoke suite and `hbench verify --sample 0` on every push. Point it at a self-hosted runner with the headless Linux Unity build to gate controller changes on benchmark numbers.

## Known limits

- Simulation only; mock is synthetic, and simulation results do not establish real-world safety or capability.
- Thresholds and apparatus choices are provisional, with limited task coverage.
- Determinism is scoped to a build and machine; sampled verification is not exhaustive.
- Existing scene/controller hooks must implement the configured success predicates and parameters.
- No training, policy improvement, or cognition evaluation in v1.
