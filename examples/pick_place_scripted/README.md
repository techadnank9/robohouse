# Scripted pick-and-place (Panda gripper), stand-in for "hand an item to a person"

**Not the official arena, not a humanoid, not a cup, and no person is simulated.** This is Kinema's built-in
`pickplace` task: a Franka Panda with a two-finger gripper picks a 4 cm block off the table and carries it to a
10 cm raised stand, which stands in for a receiving hand. The object and stand positions are seeded per episode.

The controller is `scripts/scripted_pick_place.py`: a hand-written waypoint sequence (hover, square the fingers
to the object, descend, grip, lift, carry, lower, release), driven through Kinema's end-effector IK helper.
**No learning.** We wrote it because nothing we could train before the freeze picks an object up: the G1 can
tasks (`nist_arena_standin/can_*_g1`) reached 0% in ten runs, and Kinema's task files cannot drive the Panda's
gripper, so only this Python task has one.

## Results (50 seeded episodes each, MuJoCo CPU, Apple M4)

| Controller | Seed 42 | Seed 43 |
|---|---|---|
| Tuned: gentle grip (finger gap 18 mm per side), aligned approach | **39/50** | **31/50** |
| Same, run again (determinism check) | 39/50, identical | |
| Weaker: fingers squeezed fully shut | 17/50 | |
| Weaker: no hover-and-align step | 12/50 | |

Median time to success about 6.5 s of simulated time. Raw output: `results.txt`.

**What "success" means here** (Kinema's rule, not ours): the object came within 4 cm of the target point on the
stand at some moment in the 10 s episode. It does not require the gripper to have let go, and the script stops
counting an episode once this is met, so the release step is not measured.

Run it, from `third_party/kinema/kinema-modules`:

```sh
.venv-kinema/bin/python ../../../scripts/scripted_pick_place.py 50 42 full        # or: no_align
GRIP=0 .venv-kinema/bin/python ../../../scripts/scripted_pick_place.py 50 42 full  # full squeeze
```

Limits:
- **Not run through `hbench`**: the Kinema adapter loads trained policies, not scripts, so there are no state
  hashes, no `verify` badge and no paired test. The numbers above are the script's own count.
- 20 to 40% of episodes still fail, mostly the object slipping out as the lift starts. The grip gap was tuned
  on seeds 3 and 5 and then measured on 42 and 43.
- The controller reads the object's exact position from the simulator. There is no camera or detection.
- What would make it the real task: a cup-shaped object, the G1 with working hands, a person or moving target,
  a release test, and a learned or vision-driven policy.
