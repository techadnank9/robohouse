# Drink can handed to a person's hand, Unitree G1 (scripted)

The braced G1 picks a 330 ml drink can off the table between its wrists and lifts it. A person's hand then
reaches in under it; the robot lowers the can onto the hand, lets go and draws its arms back; the hand
withdraws 23 cm with the can.

Success: the can is on the hand, neither wrist touches it, the hand is back within 3 cm of its withdrawn
position, and the can is still within 9 cm of the hand, for 25 control steps (0.5 s).

## What is simulated

- **Can:** a cylinder 66 mm across and 122 mm high weighing 0.37 kg (a full 330 ml can), friction 2.
- **Hand:** a cupped plate (10 x 9 cm palm, 1.2 cm rim) on a free body of 0.43 kg, pulled toward a scripted target
  by a soft weld, so it lags the target and sinks about 2 mm when it takes the can. It moves at up to 0.25 m/s:
  it waits 23 cm back, reaches in once the can is lifted clear, and withdraws after the robot's wrists are off.
  Its motion is part of the controller script (it reads the same simulator state); it is not a human model.
- **Controller:** mode `give` in `examples/kinema_shim/g1_can_controller.py`. Two changes from the earlier
  modes made a real-size can possible: the shoulders are kept from rolling into the torso (the upper arms were
  jamming against it, so the wrists could not close), and the IK also holds the wrists level and turned 0.3 rad
  inward (they were tilting and wedging the can out).

hbench-built stand-in, hand-written MJCF, not a Unity export, not the official arena.

## Results through hbench (50 seeded trials each, `--adapter kinema`)

| Run | Passed | `hbench verify` | Paired exact McNemar vs full |
|---|---|---|---|
| Full controller, base seed 42 (`suites/g1_can_give.yaml`) | **50/50** (95% CI 93 to 100%) | 50/50 reproduced | |
| Full controller, base seed 43, not used for any choice (`g1_can_give_heldout.yaml`) | **50/50** | 50/50 reproduced | |
| Ablation: no wrist levelling (`g1_can_give_no_level.yaml`) | 0/50 | 50/50 reproduced | p = 1.8e-15 |
| Ablation: shoulders free to roll into the torso (`g1_can_give_no_clamp.yaml`) | 0/50 | 50/50 reproduced | p = 1.8e-15 |
| No raise step (`g1_can_give_no_raise.yaml`) | 50/50 | 50/50 reproduced | p = 1 (the raise step is not needed here) |

Runs and comparisons are in `examples/g1_can_give/`; the run command is at the top of each suite file.
Settings were tuned on a separate seed (7) in a debug loop, then each suite was run once. The earlier can, mug
and bottle suites were re-run after the controller change and are unchanged (46/50, 49/50, 37/50).

## Limits

- 50/50 is with an exact, noise-free read of the can and hand positions, a start position that varies by only
  +/- 2 cm, and a "person" who always does the right thing at the right moment. It says the script is
  repeatable, not that the handover is robust.
- The hand is a rigid cupped plate, not fingers: it does not close around the can. It moves on a fixed line.
- The handover height is 0.84 m (hand top), because the robot's arms drop the can when lifting it much above
  0.95 m. That is low for a standing adult.
- Wrist clamp, not a hand grasp (this G1 model's hands do not collide). Torso still braced.
- Scripted, not learned.
