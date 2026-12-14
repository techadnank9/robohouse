# Two-minute demo

**One command, 25 s:** `bash scripts/demo.sh`. Open the results site in a browser tab beforehand.

## 2-minute talk track (matches the demo's numbered steps)

| Time | On screen | Say |
|---|---|---|
| 0:00 | Title / repo | "Humanoid claims are marketing videos. hbench turns them into a results file anyone can rerun." |
| 0:10 | Step 1: Unity drawer run | "This drawer was built in the Unity Editor and exported by Unity's Kinema. Physics runs in MuJoCo, the policy was trained with Kinema's PPO, and hbench runs seeded trials. Then verify reruns every seed: 3 of 3 reproduced exactly." |
| 0:30 | Step 2–3: G1 walking + verify | "Same harness, a different robot: Unitree's own walking policy on seeded curbs, ramps, step fields and pushes. Fifteen trials, all reproduced exactly." |
| 0:45 | Step 4: drift caught | "If a sim is not deterministic, verify catches it. Today it also caught a real concurrency bug in our own harness." |
| 1:00 | Step 5: paired table | "Same seeds for both controllers, so we can use a paired test. Strong vs weak on the Unity drawer: 50 out of 50 vs 0 out of 50. On the Unitree G1 arm, 50 vs 38, and the test still separates them, p under 0.001. The Panda lever passes 46 of 50 even for the weak policy, so that task is too easy. And reviewing trials caught a drawer you could open without its handle; we withdrew those results and fixed the scene. That's the benchmark doing its job." |
| 1:20 | Site: curb curve | "Difficulty curves find the edge: this policy clears curbs below 3.8 centimetres and none above 5.5. And a faster walking command clears curbs better, which only the paired test detects." |
| 1:35 | Step 6: latency | "Latency before and after: ONNX makes inference 5.5 times faster with identical actions, but physics is 96% of the loop, so we report both honestly. Both clear 50 Hz by 26 times." |
| 1:50 | Site / close | "2,045 real-physics trials, every one reproduced, and the same outcomes on a Nebius Linux GPU box. Simulation only, thresholds marked provisional. Drop in the official NIST arena export and it runs the same way." |

Backup if anything breaks live: open the results site and `examples/*/scorecard.html` (committed, offline, no network needed).

The sections below are the longer manual script with Unity and fallbacks.

## Prepare before presenting

From the repository root:

```sh
uv venv
uv pip install -e '.[dev]'
source .venv/bin/activate
hbench run --suite suites/smoke.yaml --adapter mock
FALLBACK_RUN=$(ls -dt results/smoke-mock-* | head -n 1)
hbench verify "$FALLBACK_RUN"
hbench report "$FALLBACK_RUN"
```

Keep this terminal open so `FALLBACK_RUN` remains available. Open `$FALLBACK_RUN/scorecard.html` in a browser beforehand. This is a **pre-generated synthetic mock result**, not a Unity measurement. Keep the whole run directory and use its manifest if rerunning later.

For a Unity demo, complete [Unity setup](../unity/SETUP.md), install `uv pip install -e '.[dev,unity]'`, and confirm the `WalkFlat`, `Ramps`, and `MoveTote` scenes and success hooks exist. Connect the Editor as documented there. Rehearse the full run: 15 trials can exceed two minutes at real time. Use a pre-generated Unity scorecard if necessary and state when it was generated. Never describe mock output as the humanoid's measured performance.

## Live script (0:00–2:00)

**0:00–0:15 — Frame the problem.**

Say: “Humanoid claims are marketing videos. This is a results file you can rerun. We measure the same controller across seeded trials and save the evidence.”

**0:15–0:35 — Run three tasks, five trials each.**

With the prepared Unity connection:

```sh
hbench run --suite suites/smoke.yaml --adapter unity
RUN=$(ls -dt results/smoke-unity-* | head -n 1)
```

If Unity is not ready, use this exact replacement:

```sh
hbench run --suite suites/smoke.yaml --adapter mock
RUN=$(ls -dt results/smoke-mock-* | head -n 1)
```

Say: “The smoke suite contains flat walking, ramps, and moving a tote. Each task gets five seeded trials.” With mock, add: “This is synthetic data exercising the evaluation pipeline; it is not a robot capability claim.” If the Unity run is still going, show the prepared results and identify them as pre-generated.

**0:35–1:00 — Show outcomes and uncertainty.**

```sh
hbench report "$RUN"
```

Open `$RUN/scorecard.html`. Say: “Every success rate shows sample size and a Wilson 95% interval. Completion times use only successes, with median, IQR, and a bootstrap interval. Failures are still counted. Five trials are a demo, so these intervals are wide.” Point to the provisional label: “NIST supplies the task list. All of our numeric thresholds are provisional.”

**1:00–1:25 — Verify the claim.**

```sh
hbench verify "$RUN"
hbench report "$RUN"
cat "$RUN/verify.json"
```

Refresh the scorecard. Say: “Verification reruns sampled seeds and compares saved outcomes and final-state hashes. The manifest captures the suite, seeds, environment, and regeneration command. Unity reproducibility is scoped to the same build on the same machine.” If verification takes too long, show the prepared verification file and disclose that it was generated before the demo.

**1:25–1:45 — Show the comparison workflow.**

For a fast, explicitly synthetic comparison, run a second mock controller:

```sh
hbench run --suite suites/smoke.yaml --adapter mock --controller cautious
COMPARE_RUN=$(ls -dt results/smoke-mock-cautious-* | head -n 1)
hbench compare "$FALLBACK_RUN" "$COMPARE_RUN"
```

Optional 10 second wow: `hbench verify "$RUN" --adapter-arg drift=true` shows the badge turn red when the sim is nondeterministic.

Open the comparison path printed by the command. Say: “These two mock runs show the comparison workflow. With matching real runs, a lab can inspect controller regressions or changes in reliability. The mock controllers are synthetic; they show the workflow, not a real controller's performance.”

**1:45–2:00 — Close with deployment.**

Say: “We reused Unity, ML-Agents, the organizers' humanoid and controller, and the NIST task list. We built the runner, instrumentation, result format, verification, and scorecards. Any lab can publish this evidence; procurement teams and CI systems can use matched runs to make explicit acceptance decisions. We do no training.”

## Real-physics fallback (no Unity needed)

```sh
hbench run --suite suites/mujoco_g1.yaml --adapter mujoco_g1 --trials 3      # ~1 s, real MuJoCo physics
open examples/mujoco_g1/*hold_stiff*/scorecard.html                        # 80 trials with videos
hbench verify examples/mujoco_g1/*hold_stiff* --sample 10 --adapter-arg capture_video=false
```

Say: "Same runner, same scorecard, a real physics engine and a real humanoid model. Every shove is seeded, so verify reproduces the exact final joint state."

## Fallback if Unity or the live run fails

Use the mock commands above. If the CLI or environment fails too, open the pre-generated `$FALLBACK_RUN/scorecard.html`, show `manifest.json`, `trials.jsonl`, and `verify.json` from that same directory, and say: “This is a pre-generated synthetic run. Live execution is unavailable; these artifacts show what the pipeline records.” The HTML is self-contained and needs no network. Do not relabel a drifted or unverified run as reproduced. If no pre-generated run exists, show the suite and traceability table and disclose that execution has not been demonstrated.
