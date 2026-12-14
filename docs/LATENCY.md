# Policy inference latency: PyTorch vs ONNX Runtime

Track 3 asks for measured latency or frequency with before and after numbers. This is the per-step
inference cost of one trained policy, before (PyTorch eager) and after (ONNX export run by ONNX Runtime).

Measured Dec 13 2026 on an Apple M5 Mac (macOS 27.2.1, Python 3.12.14, torch 2.15.0, onnxruntime 1.32.0).
Raw numbers: [latency_reach.json](latency_reach.json). Script: [scripts/latency.py](../scripts/latency.py).

## Result

Policy: Kinema tutorial reach (Panda arm), PPO, 150 iterations, 256-128-64 MLP, state observations.

| Runtime | Calls | Mean | p50 | p99 | Max | Policy-only rate |
|---|---|---|---|---|---|---|
| Before: PyTorch eager | 10,000 | 0.0333 ms | 0.0328 ms | 0.0511 ms | 0.170 ms | 30,003 Hz |
| After: ONNX Runtime | 10,000 | 0.0061 ms | 0.0054 ms | 0.0134 ms | 0.070 ms | 164,352 Hz |
| Speedup (before / after) | | 5.5x | 6.1x | 3.8x | 2.4x | 5.5x |

**Actions still match:** the largest difference between the two runtimes over all 2,000 observations is
1.9e-06, on actions as large as 6.96 (float32 rounding).

## What it means for the control loop

The policy must run at 50 Hz (control step 0.02 s). One control tick is policy inference plus one physics
step. The physics step, measured in the same run on one MuJoCo CPU environment, takes 0.736 ms on average
(p50 0.704 ms, p99 1.297 ms, 2,000 steps).

| Runtime | Policy | Physics | Tick | Control rate achievable | Policy share of tick |
|---|---|---|---|---|---|
| Before: PyTorch eager | 0.0333 ms | 0.736 ms | 0.769 ms | 1,300 Hz | 4.3% |
| After: ONNX Runtime | 0.0061 ms | 0.736 ms | 0.742 ms | 1,347 Hz | 0.8% |

So ONNX makes inference 5.5x faster, but in simulation the whole loop gains only 3.7%, because physics is
96% of the tick. Both runtimes clear the required 50 Hz by a factor of at least 26. The inference saving
matters where the policy is the bottleneck: many policies on one CPU, or an onboard computer much slower
than this laptop.

## Arena task: Unity drawer (version 2 export)

Same script on a policy for a NIST-style task: `nist_arena/drawer` (Panda pulls the drawer bar 0.20 m out),
PPO, 300 iterations, 64 environments, trained on this machine in 119.6 s; 64/64 in `rlkit eval`.
Raw numbers: [latency_drawer.json](latency_drawer.json). Measured 15:08 with other apps open (load average
about 6), so absolute times are a little higher than the tutorial table above; the ratio is what carries over.

| Runtime | Calls | Mean | p50 | p99 | Max | Policy-only rate |
|---|---|---|---|---|---|---|
| Before: PyTorch eager | 10,000 | 0.0473 ms | 0.0405 ms | 0.1515 ms | 0.536 ms | 21,161 Hz |
| After: ONNX Runtime | 10,000 | 0.0073 ms | 0.0064 ms | 0.0290 ms | 0.121 ms | 137,453 Hz |
| Speedup (before / after) | | 6.5x | 6.3x | 5.2x | 4.4x | 6.5x |

**Actions still match:** largest difference 3.3e-06 over 2,000 observations, on actions as large as 7.57.

| Runtime | Policy | Physics | Tick | Control rate achievable | Policy share of tick |
|---|---|---|---|---|---|
| Before: PyTorch eager | 0.0473 ms | 1.019 ms | 1.066 ms | 938 Hz | 4.4% |
| After: ONNX Runtime | 0.0073 ms | 1.019 ms | 1.026 ms | 974 Hz | 0.7% |

Same picture as the tutorial task: inference is 6.5x faster, the whole loop gains 3.9%, and both
runtimes clear the required 50 Hz by a factor of at least 18. Physics p99 is 1.92 ms.

## Humanoid: Unitree G1 drawer (braced, right arm)

Same script on a G1 policy: `nist_arena/drawer_g1` (29-DoF Unitree G1, torso braced, right arm pulls the drawer
bar), PPO, 500 iterations, 64 environments, seed 1, trained on this machine in 418.8 s; 64/64 in `rlkit eval`.
Raw numbers: [latency_drawer_g1.json](latency_drawer_g1.json). Measured 16:23 on a busy machine (load average
about 11); other training jobs were paused for the measurement.

| Runtime | Calls | Mean | p50 | p99 | Max | Policy-only rate |
|---|---|---|---|---|---|---|
| Before: PyTorch eager | 10,000 | 0.0452 ms | 0.0425 ms | 0.1226 ms | 0.420 ms | 22,114 Hz |
| After: ONNX Runtime | 10,000 | 0.0070 ms | 0.0067 ms | 0.0137 ms | 0.085 ms | 143,247 Hz |
| Speedup (before / after) | | 6.5x | 6.3x | 9.0x | 5.0x | 6.5x |

**Actions still match:** largest difference 2.4e-06 over 2,000 observations, on actions as large as 6.84.

| Runtime | Policy | Physics | Tick | Control rate achievable | Policy share of tick |
|---|---|---|---|---|---|
| Before: PyTorch eager | 0.0452 ms | 2.699 ms | 2.744 ms | 364 Hz | 1.6% |
| After: ONNX Runtime | 0.0070 ms | 2.699 ms | 2.706 ms | 370 Hz | 0.3% |

The humanoid's physics step is about 2.6 times the Panda's (2.70 ms, p99 4.72 ms), so the policy is an even
smaller share of the tick: ONNX makes inference 6.5x faster and the whole loop gains 1.4%. Both runtimes
clear the required 50 Hz by a factor of 7.

## Method

- Same machine, same inputs, same process. Batch size 1, one CPU thread for each runtime.
- Inputs are 2,000 real observations, collected by rolling the policy out in one MuJoCo environment (seed 42).
- Both paths take the raw observation as a numpy array and return a numpy action. The observation
  normalizer is inside both (folded into the ONNX graph by Kinema's exporter).
- 300 warm-up calls each, not timed. Then 5 rounds over all 2,000 observations, alternating which runtime
  goes first, so drift on the machine hits both equally.
- ONNX file: `python -m policydeploy onnx --run runs/reach --out runs/reach/onnx/policy.onnx` (opset 17).
  The exporter's own check reported a max difference of 2.9e-06.

## Limits

- One small MLP policy on one laptop CPU. A camera policy, a larger network or a GPU would give different numbers.
- Timing varies between runs and machines; `hbench verify` does not compare it.
- Not measured: Unity's in-engine ONNX runtime (Kinema module 5), which needs a Unity Editor.

## Reproduce

In `third_party/kinema/kinema-modules`, with the Kinema venv:

```bash
P=.venv-kinema/bin/python
$P -m rlkit train --task-spec 01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml --backend mujoco_cpu --device cpu --envs 64 --iters 150 --run-name reach
$P -m policydeploy onnx --run runs/reach --out runs/reach/onnx/policy.onnx
$P ../../../scripts/latency.py --run runs/reach --onnx runs/reach/onnx/policy.onnx --out ../../../docs/latency_reach.json
```
