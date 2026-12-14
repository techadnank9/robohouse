# One-hand mug pick-up, Unitree G1 (scripted, first version)

The braced G1 lifts a mug with its right arm only. This G1 model has no colliding fingers, so one wrist cannot
grip a mug; instead the mug has an overhead hook handle (a post on the far side, a bar back over the mug, a lip
at the open end). The right wrist moves beside the mug, slides under the bar, lifts, and holds the mug at the
handover marker. The left arm stays at rest.

hbench-built stand-in, hand-written MJCF, not a Unity export, not the official arena. Controller: mode
`one_hand` in `examples/kinema_shim/g1_can_controller.py` (three waypoints, IK, an integral term for arm sag).

## Result through hbench (50 seeded trials, base seed 42)

**22/50** (44%); `hbench verify` 50/50 reproduced. Run in `examples/g1_cup_onehand/`; the command is at the top
of `suites/g1_cup_onehand.yaml`. No baseline or comparison was run.

## Limits

- First version, written in the last 15 minutes before the freeze: 28 of 50 fail, and the cause was not
  diagnosed (in the traces checked, the mug is not lifted). Handle height, lip, hook position and the handover
  height (0.86 m, lower than the two-arm task's 0.90 m) were set by hand on a few episodes of another seed.
- A hook lift, not a grasp. Success needs only the right wrist touching the mug; it does not check the left is clear.
- Otherwise as the two-arm task: torso braced, no person, no release, exact mug position from the simulator.
