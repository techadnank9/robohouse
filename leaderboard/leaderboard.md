# Humanoid benchmark leaderboard

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Task brackets are Wilson 95% CIs. Each row is one run. Suite names may hide different versions or task coverage; inspect scorecards before comparing. rank-stable? describes only the leader versus the runner-up: no if any task intervals overlap, yes if none overlap, unknown for different task sets. This is not a significance test or a guarantee of rank stability; other rows are not assessed.

## baseline

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | curb_step | go_through_door | move_tote | open_drawer | press_buttons | ramp_traverse | stairs | step_field | turn_valve | walk_flat | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cautious / mock-humanoid | 92.0% | 100/100 reproduced exactly (n=100) | hbench-mock / mock | not recorded / not recorded | 100 | 2026-12-13T19:57:27+00:00 | no (intervals overlap) | 100.0% [72.2%, 100.0%] (n=10) provisional | 80.0% [49.0%, 94.3%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 60.0% [31.3%, 83.2%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | [scorecard](../examples/mock/baseline-mock-cautious-20261213-115727/scorecard.html) |
| 2 | baseline / mock-humanoid | 81.0% | 100/100 reproduced exactly (n=100) | hbench-mock / mock | not recorded / not recorded | 100 | 2026-12-13T19:57:27+00:00 | not assessed | 70.0% [39.7%, 89.2%] (n=10) provisional | 70.0% [39.7%, 89.2%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 80.0% [49.0%, 94.3%] (n=10) provisional | 60.0% [31.3%, 83.2%] (n=10) provisional | 40.0% [16.8%, 68.7%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | [scorecard](../examples/mock/baseline-mock-baseline-20261213-115727/scorecard.html) |


## g1_walk

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | curb_step | ramp_traverse | step_field | walk_flat | walk_push | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rl_walk_0.8 / unitree_g1 12-dof (unitree_rl_gym) | 85.0% | not verified | mujoco / g1_walk | 747ede40aa72 / not recorded | 100 | 2026-12-13T20:50:42+00:00 | unknown (different or empty task sets) | 65.0% [43.3%, 81.9%] (n=20) provisional | 100.0% [83.9%, 100.0%] (n=20) provisional | 75.0% [53.1%, 88.8%] (n=20) provisional | 100.0% [83.9%, 100.0%] (n=20) provisional | 85.0% [64.0%, 94.8%] (n=20) provisional | [scorecard](../examples/g1_walk/g1_walk-g1_walk-rl_walk_0.8-20261213-125042/scorecard.html) |
| 2 | rl_walk_0.5 / unitree_g1 12-dof (unitree_rl_gym) | not measured | not verified | mujoco / g1_walk | 747ede40aa72 / not recorded | 0 | 2026-12-13T20:50:59+00:00 | not assessed | not measured (n=0; CI [0%, 100%]) | not measured (n=0; CI [0%, 100%]) | not measured (n=0; CI [0%, 100%]) | not measured (n=0; CI [0%, 100%]) | not measured (n=0; CI [0%, 100%]) | [scorecard](../examples/g1_walk/g1_walk-g1_walk-rl_walk_0.5-20261213-125059/scorecard.html) |


## mujoco_g1

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | push_recovery_lateral | push_recovery_sagittal | slope_stand | stand_still | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hold_stiff / unitree_g1 (mujoco_menagerie) | 71.2% | 80/80 reproduced exactly (n=80) | mujoco / mujoco_g1 | 1b026daf4f34 / not recorded | 80 | 2026-12-13T20:08:40+00:00 | no (intervals overlap) | 60.0% [38.7%, 78.1%] (n=20) provisional | 50.0% [29.9%, 70.1%] (n=20) provisional | 75.0% [53.1%, 88.8%] (n=20) provisional | 100.0% [83.9%, 100.0%] (n=20) provisional | [scorecard](../examples/mujoco_g1/mujoco_g1-mujoco_g1-hold_stiff-20261213-120840/scorecard.html) |
| 2 | hold_soft / unitree_g1 (mujoco_menagerie) | 57.5% | 80/80 reproduced exactly (n=80) | mujoco / mujoco_g1 | 1b026daf4f34 / not recorded | 80 | 2026-12-13T20:29:56+00:00 | not assessed | 45.0% [25.8%, 65.8%] (n=20) provisional | 45.0% [25.8%, 65.8%] (n=20) provisional | 40.0% [21.9%, 61.3%] (n=20) provisional | 100.0% [83.9%, 100.0%] (n=20) provisional | [scorecard](../examples/mujoco_g1/mujoco_g1-mujoco_g1-hold_soft-20261213-122956/scorecard.html) |


## Regenerate

```sh
hbench leaderboard examples --out leaderboard
```

Manifests and trial provenance are available through each run scorecard.
