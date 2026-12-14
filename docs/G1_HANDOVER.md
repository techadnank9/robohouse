# Drink hand-over on the physical Unitree G1 (operator runbook)

**What it is:** a scripted demo, not a learned policy. The G1 takes a drink from a marked spot, holds it out at chest height, and releases it once a person is holding it. Right-arm waypoints come from inverse kinematics on the G1-with-hands model (`hbench/handover_plan.py`); every waypoint is reachable within 1 mm and free of arm-to-body contact in the model. They are played back slowly.

**On the real robot only the right arm is commanded**, through Unitree's `rt/arm_sdk`. Unitree's stock controller keeps the robot standing; we never command the legs. Preview: `docs/media/g1_handover_preview.mp4`.

**Needs:** an organizer present, the robot standing under its stock controller, a table about 0.72 m high, a light **closed** plastic bottle (never hot, never glass), one person on the Unitree remote, one on the laptop, the receiving person 1 m away until the arm stops.

## Confirm first
1. **Hands:** if the robot has **Dex3** hands, add `--adapter-arg hand=dex3`. The closing angles in `DEX3_CLOSE` are provisional: test the grip with the hand in the air before any drink. With no hands (`hand=none`, the default), the hand cups the bottle and nobody should expect a firm grip.
2. **Model:** a 29-DoF G1. The right arm is motors 22–28; on a 23-DoF G1, motors 27–28 do not exist. Stop and adapt the config first.
3. **Controller:** it accepts `rt/arm_sdk` while standing in its normal mode. Unitree's own `g1_arm7_sdk_dds_example` uses the same interface.

## Positions (pelvis frame: x forward, y left, z up)
- **Drink grasp point:** 0.32 m in front of the pelvis, 0.20 m to the robot's right, 0.02 m below pelvis height. Mark the spot on the table with tape, measuring from between the robot's feet.
- **Hand-over point:** 0.42 m forward, 0.08 m right, 0.20 m above the pelvis (about chest height).
- **To change them:** edit `HandoverSpec` in `hbench/handover_plan.py`, then rerun the planner. It prints the reach error and any arm-to-body contact.

## Run
```bash
.venv/bin/python -m pytest -q tests/test_g1_handover.py                        # gates + plan, every time
.venv-g1real/bin/hbench run --suite suites/g1_handover.yaml --adapter g1_handover --out results/handover_sim   # preview, 5/5
.venv-g1real/bin/hbench run --suite suites/g1_handover.yaml --adapter g1_handover --out results/handover_real \
   --adapter-arg backend=unitree --adapter-arg net=<iface> --adapter-arg allow_motion=true --trials 3   # [--adapter-arg hand=dex3]
```

Each trial:
1. Type **GO** at the prompt (first trial only).
2. **A**: the arm takes over (0.5 s blend). It moves to pre-grasp, then grasp (Dex3: close), lift, then the hand-over point, at ≤ 0.5 rad/s with smooth starts and stops.
3. The arm **holds still**. Only now does the person take the bottle. Press **A** when they hold it: the hand opens, the arm retracts home, and control goes back to the stock controller.
4. **Score it:** **X** = handed over, **Y** = failed. With no A press within 20 s, the trial fails and the arm retracts.

- **B**, at any point: the arm retracts slowly (holding B does not interrupt the retract), then control is released.
- **SELECT**: control is released at once, and the stock controller takes the arm back.

## What gets recorded
Per trial: success (operator-scored), time, per-waypoint tracking error (how far the real arm was from the commanded angles), and aborts. `verify` refuses physical runs; compare the real run with the preview run:
```bash
.venv/bin/hbench compare results/handover_real/<run> results/handover_sim/<run>
```

## Limits, said plainly
- **Not learned:** scripted waypoints only. No vision, so the drink must be on the marked spot.
- **No grasp sensing:** success is the operator's call.
- **Untested on hardware:** checked in MuJoCo and against the SDK's message types only. The first trials on the robot are the test; start with no bottle, then an empty one.
