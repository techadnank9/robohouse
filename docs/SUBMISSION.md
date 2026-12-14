# Submission: hbench, reproducible humanoid benchmarks

**Track 3: Humanoids (powered by Ultimate Bots).** Team: Adnan, Kaushik, Jason.
Repo: https://github.com/techadnank9/robohouse · Live demo: `bash scripts/demo.sh` (25 s) · Results site: shared from claude.ai

## One line
Humanoid claims are marketing videos. hbench turns them into a results file anyone can rerun: seeded NIST-style trials, a scorecard with confidence intervals, and a `verify` command that reruns every seed and proves the numbers reproduce.

## The problem
Humanoid capability is reported as demo videos and single success rates, with no sample size, no uncertainty and no way to check them. NIST has proposed a humanoid baseline benchmark (stairs, ramps, curbs, step fields, doors, drawers, cabinets, levers), but publishes no pass criteria and no tooling to run it reproducibly.

## What we built today
- **hbench**, a benchmark runner. One command runs a robot through a suite of tasks, with every random choice (start pose, terrain, push size and timing) derived from a seed. Its output:
  - `trials.jsonl`: one record per trial;
  - `manifest.json`: everything needed to reproduce the run;
  - a self-contained HTML scorecard.
- **`hbench verify`:** reruns every seed and diffs a hash of the final robot state. It caught both a deliberately nondeterministic sim and a real concurrency bug in our own harness (below).
- **Statistics that hold up:** Wilson 95% intervals on every rate with n shown, and paired exact McNemar tests when two controllers face the same seeds. Plus power analysis (how many trials you would need), difficulty curves (where a controller stops coping), and per-tick latency and control-frequency reporting.
- **The Unity Track 3 pipeline, end to end:**
  1. Scenes authored in the Unity Editor (Kaushik).
  2. Exported with Unity's Kinema exporter.
  3. Physics in MuJoCo through Kinema's Python stack, policies trained with Kinema's PPO.
  4. Benchmarked and verified by hbench.

  An export checker catches broken scenes before anyone trains on them. It caught real bugs: hinge limits in degrees, and a door intersecting the robot.
- **Many sims, one interface:** Kinema, MuJoCo G1 (standing and walking), a JSON-lines bridge for ROS or vendor APIs, and an ML-Agents harness (compile-checked).
- **Latency before/after** (Jason): ONNX Runtime vs PyTorch on a Kinema policy.

## Results (simulation; every trial reproduced exactly by `hbench verify`)
1. **Unitree G1 walking**, Unitree's own pretrained policy (unmodified), 40 seeded trials per task:
   - **Capability edge:** curbs 100% below 3.8 cm and 0% above 5.5 cm; ramps 100% up to 9.3°; lateral shoves survived up to about 190 N.
   - **Same seeds, paired test:** a faster walking command clears curbs better, 28/40 vs 19/40, paired p = 0.004. The unpaired test (p = 0.07) misses it.
2. **Unity → Kinema → hbench**, strong vs undertrained PPO, 50 seeded trials each, paired exact McNemar:
   - Panda arm: drawer 50/50 vs 0/50 (p = 2e-15); lever latch 50/50 vs 46/50 (p = 0.13, too easy to separate controllers: a benchmark-design finding).
   - Unitree G1 humanoid (right arm, torso braced): drawer 50/50 vs 38/50 (p = 5e-4); lever latch 50/50 vs 0/50 (p = 2e-15). Dose-response across 500 / 100 / 25 iterations / no action: drawer 50 / 39 / 0 / 0, lever 50 / 0 / 0 / 0.
   - Stand-in cabinet 50/50 vs 2/50, door 49/50 vs 0/50.
   - Review caught an exploit: version 1 of the drawer could be opened without its bar (fingers wedged behind the panel). We withdrew those results and fixed the scene (v2), which is exactly why a benchmark needs inspectable trials.
3. **Latency:**
   - Policy inference: 0.0333 ms in PyTorch vs 0.0061 ms in ONNX Runtime (5.5×), with actions matching to 1.9e-06.
   - Same on a humanoid: the Unitree G1 drawer policy goes from 0.0452 ms to 0.0070 ms (6.5×), actions matching to 2.4e-06 (`docs/LATENCY.md`).
   - The control loop gains only 1.4% (G1) to 3.9%, because physics is 96 to 98% of each tick. Every policy clears the required 50 Hz by at least 7×.
   - hbench's `--workers 4` runs trials 1.66× faster with identical hashes.
4. **Unitree G1 picks up a can and holds it out for a handover** (scripted controller run through hbench, braced torso): 46/50; firm squeeze 42/50; without the raise step 0/50 (paired McNemar p = 2.8e-14). All three verified 50/50.
5. **Reproducibility:** 2,045 real-physics trials across all committed runs, every one reproduced exactly on rerun on this Mac. On a Nebius H200 VM (Linux x86), 595 rerun trials gave 595/595 identical outcomes (568 bit-exact; drift only in final-pose hashes of chaotic tasks).
6. **GPU (Nebius H200):** Kinema physics on MuJoCo Warp reaches 126,502 env steps/s at 4,096 parallel environments, 12.3x the best CPU figure.

## Why it matters beyond the demo
- **Results that can be checked:** any lab can publish a results file (suite, seeds, manifest, hashes) that others rerun and check.
- **Regression gates:** buyers and teams can gate controller changes on paired comparisons with intervals, not on videos. A CI workflow is included.
- **A path to the official arena:** dropping in an official NIST arena export is a five-minute swap. Run the checker, point the suite at it, train or load policies, run.

## Honest limits
- **Simulation only.** No result here is a claim about a physical robot.
- **G1 manipulation is braced:** the G1 tasks hold the torso in a static brace (no balance controller), so they test arm manipulation, not loco-manipulation; peak wrist speed is unrealistic (> 5 m/s).
- **Our thresholds:** all thresholds and terrain ranges are ours and marked provisional; NIST publishes the task list, not pass criteria.
- **Not the official arena:** the Unity scenes are ours. The official Ultimate Bots NIST arena was not available to us in time.
- **Determinism is local:** it holds per machine and build; `verify` flags runs on a different OS or CPU.
- **No camera policies:** policies read joint state, not pixels, so Domain Randomizer lighting and texture sweeps would not change these numbers. We did not report them as robustness results.

## What we reused vs built
- **Reused:** MuJoCo, PyTorch, ONNX Runtime, Unitree G1 models and Unitree's pretrained walking policy (unitree_rl_gym, mujoco_menagerie), Unity 6 and Unity's pre-release Kinema (shared by the organizers), the Franka Panda model, ML-Agents, and the NIST task list.
- **Built today:**
  - the hbench runner, statistics, scorecards, verify, compare, power and leaderboard;
  - all adapters and the Kinema bridge;
  - terrain generation;
  - the Unity scenes and scene builder;
  - the export checker;
  - the latency harness;
  - the results site and the demo.
- **Trained today:** small PPO policies, as benchmark subjects only.
