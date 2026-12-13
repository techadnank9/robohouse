# Two-minute demo

**One command (13 s, real physics, no Unity):** `bash scripts/demo.sh`. It runs Unitree's walking policy on 5 seeded terrains, verifies 15/15 trials reproduce exactly, shows a nondeterministic sim getting caught (0/9), prints the paired McNemar comparison (stiff vs soft hold on slopes: 7 seeds only stiff survives, 0 the other way, p=0.016), and opens the scorecard.

Talk track: "Humanoid claims are marketing videos. This is a results file you can rerun." / "Every number has its n and a 95% interval." / "Verify reruns each seed and diffs a hash of the final joint state." / "Same seeds for both controllers, so we can use a paired test and need far fewer trials." / "Unity, MuJoCo, ROS or a vendor API: one adapter interface."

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
