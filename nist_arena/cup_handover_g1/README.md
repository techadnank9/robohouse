# Mug handover, Unitree G1 (scripted)

Same task as `../can_handover_g1/`, with the solid can replaced by a hollow blue mug: 16 wall segments, a base, a
handle pointing away from the robot (toward the person), and a coffee-coloured disc inside (visual only).
14 cm high, 9 cm across, 0.2 kg: the same outer size and mass as the can, so it is a tall mug. A first version
10–12 cm high failed (15/50): the wrists passed over it at the nearer start positions.

hbench-built stand-in, hand-written MJCF, not a Unity export, not the official arena. Scripted controller, no
learning: `examples/kinema_shim/g1_can_controller.py` (it picks `props/cup` when the scene has one).

## Results through hbench (50 seeded trials each, base seed 42)

| Controller | Passed | `hbench verify` | Paired exact McNemar vs default |
|---|---|---|---|
| Default, `suites/g1_cup_handover.yaml` | **49/50** (98%) | 50/50 reproduced | |
| No raise step, `suites/g1_cup_handover_no_raise.yaml` | 0/50 | 50/50 reproduced | p = 3.6e-15 |

One seed set only; the mug's size was chosen after the shorter one failed, so treat 49/50 as tuned on these seeds.

Runs are committed in `examples/g1_cup_handover/`; the run command is at the top of `suites/g1_cup_handover.yaml`.

## Live window

`scripts/g1_cup_handover_live.py` opens MuJoCo's viewer and plays the handover in real time, episode after
episode (macOS: run it with Kinema's `mjpython`, from `third_party/kinema/kinema-modules`).

## Limits

Same as the can: wrist clamp, not a hand grasp (the handle is not used); no person and no release; torso braced;
the controller reads the mug's exact position from the simulator; the mug is empty (the "coffee" is a disc).
