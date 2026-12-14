# Unitree G1 picks a can off a table and holds it at a handover point (stand-in, scripted)

**Hand-written MuJoCo, not a Unity export, not the official arena. Scripted controller, no learning. No person
is simulated.** Derived from `nist_arena_standin/can_handover_g1` (Lane B), which no policy passed.

The braced Unitree G1 (29 DoF, no working hands) raises both arms over the table, brings its wrists down either
side of a 14 cm can, clamps it between them, lifts it and holds it at a yellow marker 12 cm up and 4 cm forward,
where a person's hand would be.

| | |
|---|---|
| Success (ours, provisional; unchanged from Lane B) | can within 4 cm of the handover point with both wrists touching it, held 10 control steps (0.2 s) |
| Seeded per episode | can position (2 cm in x and y), arm start pose (joint noise 0.05) |
| Changes from the Lane B task | can and table 10 cm closer (at 0.30 m the wrists could not close around it); front torso brace narrowed from 20 cm to 8 cm (it blocked the elbows); episode 8 s instead of 5 |

Controller: `scripts/g1_scripted_handover.py`. Waypoints for both wrists, turned into the task's 14 joint-offset
actions by damped least-squares IK. It clamps with the wrist links' collision boxes, 4 cm above the can's
centre; the hand shells in the model are visual only and do not collide.

## Results (50 seeded episodes each, MuJoCo CPU, Apple M4)

| Controller | Seed 42 | Seed 43 |
|---|---|---|
| Default (gentle squeeze) | **47/50** | **45/50** |
| Firm squeeze | 43/50 (repeat run: 43/50, identical) | 40/50 |
| No raise step (arms go straight forward into the table) | 1/50 | |
| Trained PPO, 600 iterations, on the original Lane B task | 0% (2 seeds here, 8 in Lane B) | |

Median time to success 2.6 to 2.9 s of simulated time. The can was lifted at least 3 cm in every firm-squeeze
episode (100 of 100) and in 95 of the 100 default episodes.

```sh
cd third_party/kinema/kinema-modules      # needs: python -m taskdef robots fetch g1
.venv-kinema/bin/python ../../../scripts/g1_scripted_handover.py ../../../nist_arena/can_handover_g1/task.yaml 50 42 full
# modes: full | firm_squeeze | no_raise      TRACE=1 prints wrist, can and contact states for episode 0
```

`handover_seed42_episode0.mp4`: one successful episode (seed 42, episode 0) at half speed, drawn by MuJoCo's own
renderer (not Unity). The yellow ball is the handover point; the episode ends the moment the hold is achieved.

Limits:
- **Not run through `hbench`** (its Kinema adapter loads trained policies, not scripts): no state hashes, no
  `verify` badge, no paired test. Counts are the script's own, using the task's termination rule.
- The squeeze strength was first tried on seed 3 and the gentle setting was then seen to do better on seed 42
  itself, so the default's 47/50 is mildly optimistic; seed 43 was not used for any choice.
- It is a wrist clamp, not a hand grasp, and there is no release: "handover" means holding the can at a fixed
  point. No person, no camera; the controller reads the can's exact position from the simulator.
- The torso is braced (no balance controller), as in `nist_arena/drawer_g1`.
- A cylinder stands in for a cup.
