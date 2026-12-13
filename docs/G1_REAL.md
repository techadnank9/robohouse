# Running hbench on the physical Unitree G1 (operator runbook)

**Needs:** an organizer present, the robot on its hoist/gantry, a clear floor (4 m ahead, 1.5 m to each side), one person on the Unitree remote, one on the laptop, and the robot's hardware e-stop in reach. **Do not run without all of these.**

What runs: Unitree's own pretrained G1 walking policy (`unitree_rl_gym/deploy/pre_train/g1/motion.pt`), with the exact observation layout, gains and arm hold of Unitree's `deploy/deploy_real` for the G1. We do not modify the policy. hbench adds trials, safety gates and recording on top.

## Before the robot: confirm with the organizers
1. **Model:** a G1 with low-level (debug mode) access over Ethernet. Unitree's config assumes the 29-motor `hg` layout: legs are motors 0–11, waist and arms 12–28. If this robot is a 23-DoF G1, **stop**: the arm motor indices differ, and the config needs changing first.
2. **Firmware:** it accepts `rt/lowcmd` in debug mode (L2+R2 on the remote).
3. **Network:** the laptop's Ethernet is set to `192.168.123.222/24`, per Unitree's deploy guide. Find the interface name with `ifconfig` (macOS, for example `en7`).

## Laptop setup (once)
```bash
uv venv -p 3.10 .venv-g1real                                # cyclonedds 0.10.2 has no Python 3.12 build
uv pip install --python .venv-g1real -e '.[dev]' mujoco torch
uv pip install --python .venv-g1real -e third_party/unitree_sdk2_python   # clone github.com/unitreerobotics/unitree_sdk2_python first
bash scripts/fetch_g1.sh                                     # policy + G1 model
```

## 1. Dry run on the MuJoCo backend (no robot; do this every time)
```bash
.venv-g1real/bin/hbench run --suite suites/g1_real.yaml --adapter g1_real --out results/g1_sim
.venv/bin/python -m pytest -q tests/test_g1_real.py
```
Expect 15/15 and the safety tests green. The dry run goes through the same steps the real robot will: hoisted start, ramp to standing, operator gates, abort on tilt.

## 2. Physical run
1. Power on the G1 **hanging on the hoist**. Wait for zero-torque mode. Press **L2+R2** on the remote (debug mode: joints damped).
2. Connect the Ethernet cable and start:
   ```bash
   .venv-g1real/bin/hbench run --suite suites/g1_real.yaml --adapter g1_real --out results/g1_real \
     --adapter-arg backend=unitree --adapter-arg net=<iface> --adapter-arg allow_motion=true --only step_in_place --trials 3
   ```
3. Type **GO** at the prompt once the hoist, the area and the e-stop are checked.
4. **START** on the remote: the robot ramps to its standing pose over 2 s (still hoisted).
5. Lower the hoist until the feet are flat on the floor, with a little slack in the rope. **Keep the rope attached for every trial.**
6. **A** starts each trial. Between trials the robot steps in place.
   - **B**, or any joystick movement, aborts the current trial.
   - **SELECT** puts the robot into damping (it collapses onto the rope) and ends the session.
   - The adapter does the same by itself if the torso tilts more than 40°. After that, all remaining trials refuse to move the robot.
7. At the end the laptop asks for **SELECT**. Re-hoist the robot first, then press it.

**Start with `--only step_in_place --trials 3`.** Only then try `walk_slow` (0.2 m/s), then `walk_forward` (0.4 m/s). Speed is capped at 0.5 m/s and every trial at 10 s, whatever the suite says.

## 3. Results and the sim-to-real gap
- `verify` does not apply to physical runs (reality is not re-executable); it says so and marks the run "not verified".
- Compare the real run with the MuJoCo backend run of the same suite:
  ```bash
  .venv/bin/hbench compare results/g1_real/<run> results/g1_sim/<run>
  ```
  The Fisher exact column is the right test here: the trials are not paired, because seeds cannot control reality.
- Each trial records the commanded speed, max torso tilt, policy latency and achieved control rate on the real hardware.
- Distance is not measured on the real robot: no motion capture, and the policy has no odometry. If you want it, measure it with a tape and note it in `docs/WORKLOG.md`.

## Limits, said plainly
- **Not a stable controller:** Unitree describes this deployment example as "not a stable control program". Treat every trial as a possible fall onto the rope.
- **Flat floor only:** no curbs, ramps or pushes on the real robot today.
- **Thresholds are ours:** "completed the duration without falling or an abort" is our provisional success criterion.
- **Untested against hardware:** the adapter has been checked on the MuJoCo backend and against the SDK's message types, but not yet on a physical G1. The first real run is the test.
