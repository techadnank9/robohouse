# Humanoid benchmark leaderboard

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Task brackets are Wilson 95% CIs. Each row is one run. Suite names may hide different versions or task coverage; inspect scorecards before comparing. rank-stable? describes only the leader versus the runner-up: no if any task intervals overlap, yes if none overlap, unknown for different task sets. This is not a significance test or a guarantee of rank stability; other rows are not assessed.

## baseline

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | curb_step | go_through_door | move_tote | open_drawer | press_buttons | ramp_traverse | stairs | step_field | turn_valve | walk_flat | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cautious / mock-humanoid | 92.0% | 100/100 reproduced exactly (n=100) | hbench-mock / mock | not recorded / not recorded | 100 | 2026-12-13T19:57:27+00:00 | no (intervals overlap) | 100.0% [72.2%, 100.0%] (n=10) provisional | 80.0% [49.0%, 94.3%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 60.0% [31.3%, 83.2%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | [scorecard](../examples/mock/baseline-mock-cautious-20261213-115727/scorecard.html) |
| 2 | baseline / mock-humanoid | 81.0% | 100/100 reproduced exactly (n=100) | hbench-mock / mock | not recorded / not recorded | 100 | 2026-12-13T19:57:27+00:00 | not assessed | 70.0% [39.7%, 89.2%] (n=10) provisional | 70.0% [39.7%, 89.2%] (n=10) provisional | 90.0% [59.6%, 98.2%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 80.0% [49.0%, 94.3%] (n=10) provisional | 60.0% [31.3%, 83.2%] (n=10) provisional | 40.0% [16.8%, 68.7%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | 100.0% [72.2%, 100.0%] (n=10) provisional | [scorecard](../examples/mock/baseline-mock-baseline-20261213-115727/scorecard.html) |


## g1_can_handover

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | can_handover_g1 | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | scripted_g1_can_handover_full / g1 | 92.0% | 50/50 reproduced exactly (n=50) | kinema / kinema | not recorded / not recorded | 50 | 2026-12-14T00:31:58+00:00 | not assessed (single run) | 92.0% [81.2%, 96.8%] (n=50) provisional | [scorecard](../examples/g1_can_handover/g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158/scorecard.html) |


## g1_can_handover_firm_squeeze

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | can_handover_g1 | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | scripted_g1_can_handover_firm_squeeze / g1 | 84.0% | 50/50 reproduced exactly (n=50) | kinema / kinema | not recorded / not recorded | 50 | 2026-12-14T00:32:13+00:00 | not assessed (single run) | 84.0% [71.5%, 91.7%] (n=50) provisional | [scorecard](../examples/g1_can_handover/g1_can_handover_firm_squeeze-kinema-scripted_g1_can_handover_firm_squeeze-20261213-163213/scorecard.html) |


## g1_can_handover_no_raise

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | can_handover_g1 | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | scripted_g1_can_handover_no_raise / g1 | 0.0% | 50/50 reproduced exactly (n=50) | kinema / kinema | not recorded / not recorded | 50 | 2026-12-14T00:32:29+00:00 | not assessed (single run) | 0.0% [0.0%, 7.1%] (n=50) provisional | [scorecard](../examples/g1_can_handover/g1_can_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-163229/scorecard.html) |


## g1_handover

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drink_handover | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | scripted_handover_ik / unitree_g1 29-dof + hands (MuJoCo) | 100.0% | 5/5 reproduced exactly (n=5) | mujoco (G1 with hands, base held) / g1_handover | not recorded / not recorded | 5 | 2026-12-14T00:06:59+00:00 | not assessed (single run) | 100.0% [56.6%, 100.0%] (n=5) provisional | [scorecard](../examples/g1_handover/g1_handover-g1_handover-scripted_handover_ik-20261213-160659/scorecard.html) |


## g1_real

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | step_in_place | walk_forward | walk_slow | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | real_walk_0.3 / unitree_g1 12-dof (MuJoCo) | 100.0% | 15/15 reproduced exactly (n=15) | mujoco (g1_real sim backend) / g1_real | not recorded / not recorded | 15 | 2026-12-13T23:50:12+00:00 | not assessed (single run) | 100.0% [56.6%, 100.0%] (n=5) provisional | 100.0% [56.6%, 100.0%] (n=5) provisional | 100.0% [56.6%, 100.0%] (n=5) provisional | [scorecard](../examples/g1_real/g1_real-g1_real-real_walk_0.3-20261213-155012/scorecard.html) |


## g1_walk

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | curb_step | ramp_traverse | step_field | walk_flat | walk_push | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rl_walk_0.5 / unitree_g1 12-dof (unitree_rl_gym) | 93.3% | 15/15 reproduced exactly (n=15) | mujoco / g1_walk | 747ede40aa72 / not recorded | 15 | 2026-12-13T20:58:11+00:00 | no (intervals overlap) | 100.0% [43.8%, 100.0%] (n=3) provisional | 100.0% [43.8%, 100.0%] (n=3) provisional | 66.7% [20.8%, 93.9%] (n=3) provisional | 100.0% [43.8%, 100.0%] (n=3) provisional | 100.0% [43.8%, 100.0%] (n=3) provisional | [scorecard](../examples/g1_walk_videos/g1_walk-g1_walk-rl_walk_0.5-20261213-125811/scorecard.html) |
| 2 | rl_walk_0.8 / unitree_g1 12-dof (unitree_rl_gym) | 86.5% | 200/200 reproduced exactly (n=200) | mujoco / g1_walk | 747ede40aa72 / not recorded | 200 | 2026-12-13T21:27:58+00:00 | not assessed | 70.0% [54.6%, 81.9%] (n=40) provisional | 100.0% [91.2%, 100.0%] (n=40) provisional | 72.5% [57.2%, 83.9%] (n=40) provisional | 100.0% [91.2%, 100.0%] (n=40) provisional | 90.0% [76.9%, 96.0%] (n=40) provisional | [scorecard](../examples/g1_walk/g1_walk-g1_walk-rl_walk_0.8-20261213-132758/scorecard.html) |
| 3 | rl_walk_0.5 / unitree_g1 12-dof (unitree_rl_gym) | 79.0% | 200/200 reproduced exactly (n=200) | mujoco / g1_walk | 747ede40aa72 / not recorded | 200 | 2026-12-13T21:27:34+00:00 | not assessed | 47.5% [32.9%, 62.5%] (n=40) provisional | 87.5% [73.9%, 94.5%] (n=40) provisional | 82.5% [68.0%, 91.3%] (n=40) provisional | 100.0% [91.2%, 100.0%] (n=40) provisional | 77.5% [62.5%, 87.7%] (n=40) provisional | [scorecard](../examples/g1_walk/g1_walk-g1_walk-rl_walk_0.5-20261213-132734/scorecard.html) |


## kinema_nist_g1

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drawer_g1 | lever_latch_g1 | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 100.0% | 100/100 reproduced exactly (n=100) | kinema / kinema | not recorded / not recorded | 100 | 2026-12-13T23:27:03+00:00 | not assessed (single run) | 100.0% [92.9%, 100.0%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | [scorecard](../examples/kinema_nist_g1/kinema_nist_g1-kinema-rlkit_policy-20261213-152703/scorecard.html) |


## kinema_nist_g1_standin

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drawer_g1_it100 | drawer_g1_it25 | drawer_g1_strong | drawer_g1_zero | lever_latch_g1_it100 | lever_latch_g1_it25 | lever_latch_g1_strong | lever_latch_g1_zero | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 34.8% | 400/400 reproduced exactly (n=400) | kinema / kinema | not recorded / not recorded | 400 | 2026-12-13T23:30:14+00:00 | not assessed (single run) | 78.0% [64.8%, 87.2%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | [scorecard](../examples/kinema_nist_g1/kinema_nist_g1_standin-kinema-rlkit_policy-20261213-153014/scorecard.html) |


## kinema_nist_g1_weak

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drawer_g1 | lever_latch_g1 | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 38.0% | 100/100 reproduced exactly (n=100) | kinema / kinema | not recorded / not recorded | 100 | 2026-12-13T23:28:08+00:00 | not assessed (single run) | 76.0% [62.6%, 85.7%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | [scorecard](../examples/kinema_nist_g1/kinema_nist_g1_weak-kinema-rlkit_policy-20261213-152808/scorecard.html) |


## kinema_nist_standin

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | cabinet | door | drawer | lever_latch | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 95.0% | 200/200 reproduced exactly (n=200) | kinema / kinema | not recorded / not recorded | 200 | 2026-12-13T22:24:40+00:00 | not assessed (single run) | 100.0% [92.9%, 100.0%] (n=50) provisional | 98.0% [89.5%, 99.6%] (n=50) provisional | 82.0% [69.2%, 90.2%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | [scorecard](../examples/kinema_nist_standin/kinema_nist_standin-kinema-rlkit_policy-20261213-142440/scorecard.html) |


## kinema_nist_standin_weak

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | cabinet | door | drawer | lever_latch | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 26.0% | 200/200 reproduced exactly (n=200) | kinema / kinema | not recorded / not recorded | 200 | 2026-12-13T22:25:08+00:00 | not assessed (single run) | 4.0% [1.1%, 13.5%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 0.0% [0.0%, 7.1%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | [scorecard](../examples/kinema_nist_standin/kinema_nist_standin_weak-kinema-rlkit_policy-20261213-142508/scorecard.html) |


## kinema_nist_unity

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drawer | lever_latch | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 100.0% | 100/100 reproduced exactly (n=100) | kinema / kinema | not recorded / not recorded | 100 | 2026-12-13T23:20:18+00:00 | not assessed (single run) | 100.0% [92.9%, 100.0%] (n=50) provisional | 100.0% [92.9%, 100.0%] (n=50) provisional | [scorecard](../examples/kinema_nist_unity/kinema_nist_unity-kinema-rlkit_policy-20261213-152018/scorecard.html) |


## kinema_nist_unity_weak

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | drawer | lever_latch | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 46.0% | 100/100 reproduced exactly (n=100) | kinema / kinema | not recorded / not recorded | 100 | 2026-12-13T23:21:04+00:00 | not assessed (single run) | 0.0% [0.0%, 7.1%] (n=50) provisional | 92.0% [81.2%, 96.8%] (n=50) provisional | [scorecard](../examples/kinema_nist_unity/kinema_nist_unity_weak-kinema-rlkit_policy-20261213-152104/scorecard.html) |


## kinema_tutorial

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | tutorial_reach | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 100.0% | 50/50 reproduced exactly (n=50) | kinema / kinema | not recorded / not recorded | 50 | 2026-12-13T21:24:31+00:00 | not assessed (single run) | 100.0% [92.9%, 100.0%] (n=50) | [scorecard](../examples/kinema/kinema_tutorial-kinema-rlkit_policy-20261213-132431/scorecard.html) |


## kinema_tutorial_weak

| Rank | Controller / robot | Overall score | Verify | Sim / adapter | Model / build hash | n trials | Date | rank-stable? | tutorial_reach | Run scorecard |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rlkit_policy / panda | 12.0% | 50/50 reproduced exactly (n=50) | kinema / kinema | not recorded / not recorded | 50 | 2026-12-13T21:24:41+00:00 | not assessed (single run) | 12.0% [5.6%, 23.8%] (n=50) | [scorecard](../examples/kinema/kinema_tutorial_weak-kinema-rlkit_policy-20261213-132441/scorecard.html) |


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
