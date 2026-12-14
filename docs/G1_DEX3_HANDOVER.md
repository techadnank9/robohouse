# G1 Dex3: one-hand drink handover

The right Dex3 hand takes a real-size can from the side, closes its thumb against the index/middle fingers, lifts it upright, presents it at G1 chest height, opens after the receiver supports its weight, and starts retracting. The left arm stays in its relaxed standing-key pose. This is a scripted simulation, not a learned policy or a hardware result.

| Grasp | Carry | Present | Released/retracting |
|---|---|---|---|
| ![](media/dex3/grasp.png) | ![](media/dex3/carry.png) | ![](media/dex3/present.png) | ![](media/dex3/released.png) |

These are MuJoCo visual-mesh renders of development seed 7, checked against physical contact diagnostics. They are not illustrations. The collision model is the stock menagerie Dex3 model.

## Task and controller

- Task: `nist_arena/can_hand_g1_dex3/task.yaml`, `robot: g1`, `robot_variant: scene_with_hands.xml`. Requires `scripts/apply_kinema_patches.sh` to have been applied to Kinema.
- Can: cylinder, radius 0.033 m, height 0.122 m, mass 0.37 kg; friction `2 0.02 0.001`, from Kaushik's `can_give_g1`. Table top 0.75 m. Spawn center `(0.32, -0.20, 0.811)` with ±8 mm horizontal jitter; joint reset noise 0.015 rad.
- The front/back brace geoms are unchanged from `can_give_g1`. Legs, waist, left arm and left fingers retain standing-key actuator commands. No balance controller.
- Action: 14 position offsets, right shoulder/elbow/wrist (7) and thumb/index/middle (7), scale 3.2. The model has 43 actuators. Finger targets stay within their native joint limits and native torque limits.
- `examples/kinema_shim/g1_dex3_handover.py`: damped least-squares position **and orientation** IK, bounded joint-target increments, staged finger closure. The palm faces inward toward the can's side; the index/middle fingers curl around it against the thumb. Wrist orientation stays level rather than twisting the hand inward. The local grasp point is `(0.125, 0.045, 0)` relative to the wrist.
- Motion: raise clear, approach side, close, lift, extend, lower onto receiver, open, retract. Finger opposition is required before lifting. No object pose writes, robot-object welds, magnetism, or hidden support under the can during carry.
- Receiver: reused cupped rigid palm with rims, free body and compliant mocap weld, total mass 0.43 kg and gravity compensation. It advances at at most 0.15 m/s once the can is being presented. Palm top target is 0.95 m; can center goal is 1.011 m. This is chest height relative to the G1, not an adult standing human.
- Release requires at least 2 N palm normal contact force and can uprightness >0.97 for 10 consecutive control steps. Lack of support cannot be overridden by a timeout. The receiver remains at the presentation point after taking the can.
- Success: contact with the palm, **no contact with any part of the robot**, uprightness >0.97 (local z dot world z; about 14°), center within 4 cm of the handover goal, continuously for 25 control steps (0.5 s). Success ends the benchmark during the initial retraction; a complete return to the robot's side is not scored.

All dimensions, success tolerances and timing choices are **provisional (hbench)**. This is a hand-authored stand-in, not the official NIST arena or a NIST-certified threshold.

## Benchmark results

Computed from the two complete `trials.jsonl` files under
[`examples/g1_dex3_can_handover/`](../examples/g1_dex3_can_handover/), 50 matched
seeds (base seed 42) per controller, after development on seed 7:

| Controller | Successes | Wilson 95% CI |
|---|---:|---:|
| Full Dex3 closure | **50/50 (100%)** | **92.9–100%** |
| No finger closure | **0/50 (0%)** | **0–7.1%** |

**Full verification: 50/50 reproduced for each controller, 100/100 total**, with no state-hash or outcome drift (`--sample 0`).

All 50 ablation trials time out; neither final run has transport crashes. Median
successful simulated duration is 13.22 s. Paired exact McNemar p=1.78e-15 (50
full-only successes), from the [comparison](../examples/g1_dex3_can_handover/comparison/compare.md).
The ablation disables closure and permits the lift attempt without the opposing-contact
gate; it does not alter physics, success criteria, or seeds.

The first over-parallelized attempt caused memory paging and transport timeouts;
its unedited partial records are retained under
`.codex-logs/dex3/interrupted_parallel_runs/`. The reported runs repeat every seed
with one worker per suite and a 600-second bridge timeout. No physics or controller
tuning was performed after inspecting the benchmark outcomes.

## Reproduce

Run from the repo root with Kinema installed:

```bash
.venv/bin/hbench run --suite suites/g1_dex3_can_handover.yaml \
  --adapter kinema --workers 1 --adapter-arg timeout_s=600 \
  --adapter-arg task_spec=nist_arena/can_hand_g1_dex3/task.yaml \
  --adapter-arg run_dir= --adapter-arg script=g1_dex3_handover \
  --out examples/g1_dex3_can_handover

# Matched seeds; fingers stay open, the lift is attempted without a contact gate.
.venv/bin/hbench run --suite suites/g1_dex3_can_handover_no_finger_close.yaml \
  --adapter kinema --workers 1 --adapter-arg timeout_s=600 \
  --adapter-arg task_spec=nist_arena/can_hand_g1_dex3/task.yaml \
  --adapter-arg run_dir= --adapter-arg script=g1_dex3_handover \
  --adapter-arg script_mode=no_finger_close --out examples/g1_dex3_can_handover

.venv/bin/hbench verify <run-directory> --sample 0

# Rebuild phase images and contact/force diagnostics, development seed 7.
third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/dex3_preview.py --render

# Live Unity. Keep the scene cache absolute.
SCENE2MJCF_CACHE=$PWD/.codex-logs/tmp/kinema-cache \
RENDERLINK_PLAYER=$PWD/scripts/kinema_player_big.sh HB_SHADING=urp \
third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/unity_live.py dex3
```

The shim defaults to separate per-process composition caches for parallel hbench workers while sharing the downloaded menagerie assets. Avoid a shared writable scene cache for parallel composition.

Final checks: `.venv/bin/python -m pytest -q tests` — **128 passed, 1 skipped**. Live Unity lambert loop completed **two successful episodes** and exited cleanly.

## Room trajectory export

```bash
SCENE2MJCF_CACHE=$PWD/.codex-logs/tmp/kinema-cache \
third_party/kinema/kinema-modules/.venv-kinema/bin/python unity_real_scene/export_traj.py \
 "$PWD/nist_arena/can_hand_g1_dex3/task.yaml" "$PWD/examples/kinema_shim" \
 "$PWD/.codex-logs/dex3/room_export" dex3 traj_dex3
```

The export contains all articulated finger visual meshes, the can's real dimensions, a palm placement point, and `receiving_hand_poses` in Unity coordinates. Existing room rendering can use the static palm placement; animating the receiver requires consuming the additional track. A new dressed-room movie has not been rendered or visually validated. Only `export_traj.py` was changed under `unity_real_scene/`.

## Limits

Exact simulator state drives the robot and receiver. Reset variation is small; there is no visual perception, human behavior model, collision-aware motion planner, random mass/friction testing, or hardware validation. The can's high friction is inherited from `can_give_g1`; the receiver is a cupped plate, not articulated human fingers. The brace and scripted cooperating receiver make the problem easier. These results measure repeatability of this setup, not general human-robot handover safety or robustness.
