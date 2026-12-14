# Bottle handover to an open palm, Unitree G1 (scripted)

The braced G1 clamps a bottle between its wrists, lifts it, carries it to a fixed open palm, lowers it until it
touches, lets go and draws its arms back. The palm is a small fixed plate (10 x 10 cm, top at 0.775 m, 32 cm in
front of the robot) standing in for a person's hand. Success: the bottle rests on the palm, above 0.83 m, with
neither wrist touching it, for 25 control steps (0.5 s).

hbench-built stand-in, hand-written MJCF, not a Unity export, not the official arena. Controller: mode `to_palm`
in `examples/kinema_shim/g1_can_controller.py`. The bottle's body is the can's cylinder (9 cm across, 14 cm
high, 0.2 kg); its neck and cap are visual only.

## Result through hbench (50 seeded trials, base seed 42)

**37/50** (74%); the 13 failures are all timeouts; `hbench verify` 50/50 reproduced. Run in
`examples/g1_bottle_handover/`; the command is at the top of `suites/g1_bottle_handover.yaml`. No baseline or
comparison was run. After the controller change the can and mug tasks still give 46/50 and 49/50.

A rendered version with a seated person is in `unity_real_scene/`.

## Limits

- The palm is a rigid, fixed plate. No person is simulated: nothing closes around the bottle or takes its weight
  dynamically, and the "person" never moves.
- The palm height and position were set by hand to what the arms can reach: the robot cannot lift the bottle
  much above 0.88 m, and reaches about 0.30 m forward. Tuned on a few episodes of another seed, then run once
  on these 50.
- In the failures traced, the bottle slips out of the wrists during the lift. Not fixed.
- Wrist clamp, not a hand grasp; torso braced; the controller reads the bottle's exact position.
