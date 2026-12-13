# Humanoid benchmark — g1_walk

Robot: unitree_g1 12-dof (unitree_rl_gym) · Controller: rl_walk_0.5 · Suite: g1_walk · Run: g1_walk-g1_walk-rl_walk_0.5-20261213-132734 · Date: 2026-12-13T21:27:34+00:00

200/200 reproduced exactly (n=200)

## Overall score

79.0% [mean Wilson bounds 65.7%, 87.2%] (n=5 measured tasks; n=200 trials; n=5 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

79.0% [mean Wilson bounds 65.7%, 87.2%] (n=5 measured tasks; n=200 trials; n=5 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| walk_flat | n=40 | 100.0% [91.2%, 100.0%] (n=40) | 6.64 (6.64–6.66; n=40) | 0.00 (n=40) | hbench control task (not in NIST list) | provisional |
| curb_step | n=40 | 47.5% [32.9%, 62.5%] (n=40) | 6.92 (6.88–7.05; n=19) | 0.53 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| ramp_traverse | n=40 | 87.5% [73.9%, 94.5%] (n=40) | 10.02 (8.68–12.02; n=35) | 0.00 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| step_field | n=40 | 82.5% [68.0%, 91.3%] (n=40) | 7.02 (6.86–7.38; n=33) | 0.17 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| walk_push | n=40 | 77.5% [62.5%, 87.7%] (n=40) | 6.88 (6.80–7.07; n=31) | 0.03 (n=40) | hbench (disturbance rejection while walking; not in NIST list) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 29 (n=200 trials) |
| out_of_bounds | 12 (n=200 trials) |
| timeout | 1 (n=200 trials) |


## Failure gallery

42 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| walk_flat | 0.063 (p99 max 0.872) | 0.217 | 3,666 vs 50.0 required | 73.3× | n=40 |
| curb_step | 0.097 (p99 max 2.379) | 0.330 | 2,609 vs 50.0 required | 52.2× | n=40 |
| ramp_traverse | 0.084 (p99 max 1.344) | 0.279 | 2,866 vs 50.0 required | 57.3× | n=40 |
| step_field | 0.057 (p99 max 0.613) | 0.221 | 3,673 vs 50.0 required | 73.5× | n=40 |
| walk_push | 0.065 (p99 max 0.488) | 0.227 | 3,526 vs 50.0 required | 70.5× | n=40 |

Run throughput: 9.417 trials/s with 4 worker(s), 200 trials in 21.238 s.


## Difficulty curves

### curb_step vs curb_height_m

| curb_height_m | success [95% CI] (n) |
|---|---|
| 0.0204–0.0379 | 100% [74%, 100%] (n=11) |
| 0.0379–0.0555 | 73% [43%, 90%] (n=11) |
| 0.0555–0.0731 | 0% [0%, 23%] (n=13) |
| 0.0731–0.0906 | 0% [0%, 43%] (n=5) |

### curb_step vs curb_x_m

| curb_x_m | success [95% CI] (n) |
|---|---|
| 1.21–1.36 | 36% [15%, 65%] (n=11) |
| 1.36–1.5 | 62% [39%, 82%] (n=16) |
| 1.5–1.65 | 56% [27%, 81%] (n=9) |
| 1.65–1.8 | 0% [0%, 49%] (n=4) |

### ramp_traverse vs ramp_deg

| ramp_deg | success [95% CI] (n) |
|---|---|
| 3–5.11 | 100% [70%, 100%] (n=9) |
| 5.11–7.21 | 100% [70%, 100%] (n=9) |
| 7.21–9.31 | 100% [77%, 100%] (n=13) |
| 9.31–11.4 | 44% [19%, 73%] (n=9) |

### step_field vs step_mean_h_m

| step_mean_h_m | success [95% CI] (n) |
|---|---|
| 0.0241–0.0272 | 86% [49%, 97%] (n=7) |
| 0.0272–0.0302 | 77% [50%, 92%] (n=13) |
| 0.0302–0.0333 | 83% [55%, 95%] (n=12) |
| 0.0333–0.0364 | 88% [53%, 98%] (n=8) |

### walk_push vs push force, N (abs)

| push force, N (abs) | success [95% CI] (n) |
|---|---|
| 105–148 | 100% [74%, 100%] (n=11) |
| 148–192 | 100% [70%, 100%] (n=9) |
| 192–236 | 56% [27%, 81%] (n=9) |
| 236–280 | 55% [28%, 79%] (n=11) |

## Analysis (LLM-written, not a measurement)

**Summary**  
The unitree_g1 12-dof robot achieved an overall success rate of 79% across five mobility tasks, with a 95% confidence interval of [0.657, 0.872]. The controller succeeded on flat walking (100%) and ramp traversal (87.5%), but struggled with curb stepping (47.5%) and step field navigation (82.5%). Failure analysis shows falls dominate in curb stepping and step field tasks, with most occurring early in execution.

**Failure modes**  
- *curb_step*: Failed in 21 trials, all due to falls; 19 of 21 occurred between 3.8 and 4.8 seconds into the task.  
- *step_field*: 7 falls occurred, primarily in the first 4 seconds (median failure time: 3.1 s).  
- *ramp_traverse*: 4 out-of-bounds and 1 timeout; failures occurred near task completion (median: 14.9 s).  
- *walk_push*: 8 out-of-bounds and 1 fall; failures occurred between 3.5 and 6.9 s.  

**Statistical caveats**  
All success rates are based on *n* = 40 trials per task, with wide confidence intervals (e.g., curb_step: [0.329, 0.625]). Overlapping intervals prevent definitive comparisons between tasks. All thresholds are provisional and not NIST-defined.

**Recommended next tests**  
- Repeat curb_step with modified step height or foothold policy to reduce fall rate.  
- Test controller robustness under perturbations (e.g., lateral pushes) in walk_push.  
- Evaluate performance on a different hardware build or OS to assess determinism limits.

<details><summary>Per-trial observations (n=200)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| walk_flat | 2 | true | — | 6.66 (n=1) | 0313f124dcab | [videos/walk_flat_002.svg](videos/walk_flat_002.svg) |
| walk_flat | 1 | true | — | 6.64 (n=1) | 9a37a48e7950 | [videos/walk_flat_001.svg](videos/walk_flat_001.svg) |
| walk_flat | 3 | true | — | 6.66 (n=1) | 42fd495c8c9b | [videos/walk_flat_003.svg](videos/walk_flat_003.svg) |
| walk_flat | 0 | true | — | 6.66 (n=1) | f22a1b780c8f | [videos/walk_flat_000.svg](videos/walk_flat_000.svg) |
| walk_flat | 7 | true | — | 6.66 (n=1) | d41f7c9c4f0b | [videos/walk_flat_007.svg](videos/walk_flat_007.svg) |
| walk_flat | 6 | true | — | 6.64 (n=1) | 6cc1f05918fa | [videos/walk_flat_006.svg](videos/walk_flat_006.svg) |
| walk_flat | 5 | true | — | 6.66 (n=1) | bccb7da7c4e8 | [videos/walk_flat_005.svg](videos/walk_flat_005.svg) |
| walk_flat | 4 | true | — | 6.64 (n=1) | 8a69f33fcb7d | [videos/walk_flat_004.svg](videos/walk_flat_004.svg) |
| walk_flat | 10 | true | — | 6.64 (n=1) | 781bac2c3cf0 | [videos/walk_flat_010.svg](videos/walk_flat_010.svg) |
| walk_flat | 9 | true | — | 6.66 (n=1) | 8c4bb74837ea | [videos/walk_flat_009.svg](videos/walk_flat_009.svg) |
| walk_flat | 8 | true | — | 6.64 (n=1) | 3fedde685aba | [videos/walk_flat_008.svg](videos/walk_flat_008.svg) |
| walk_flat | 11 | true | — | 6.66 (n=1) | 28f82579667b | [videos/walk_flat_011.svg](videos/walk_flat_011.svg) |
| walk_flat | 14 | true | — | 6.64 (n=1) | 2208c756706e | [videos/walk_flat_014.svg](videos/walk_flat_014.svg) |
| walk_flat | 12 | true | — | 6.64 (n=1) | 10cd93e48b8a | [videos/walk_flat_012.svg](videos/walk_flat_012.svg) |
| walk_flat | 13 | true | — | 6.66 (n=1) | 7faff4afdeeb | [videos/walk_flat_013.svg](videos/walk_flat_013.svg) |
| walk_flat | 15 | true | — | 6.64 (n=1) | fa350b9b2594 | [videos/walk_flat_015.svg](videos/walk_flat_015.svg) |
| walk_flat | 18 | true | — | 6.64 (n=1) | ea7f68cce17c | [videos/walk_flat_018.svg](videos/walk_flat_018.svg) |
| walk_flat | 16 | true | — | 6.66 (n=1) | 801be6d32d86 | [videos/walk_flat_016.svg](videos/walk_flat_016.svg) |
| walk_flat | 17 | true | — | 6.66 (n=1) | ee240d348e0c | [videos/walk_flat_017.svg](videos/walk_flat_017.svg) |
| walk_flat | 19 | true | — | 6.66 (n=1) | f24599450304 | [videos/walk_flat_019.svg](videos/walk_flat_019.svg) |
| walk_flat | 20 | true | — | 6.64 (n=1) | 5de8f8a738b0 | [videos/walk_flat_020.svg](videos/walk_flat_020.svg) |
| walk_flat | 21 | true | — | 6.64 (n=1) | cfd98c7384a5 | [videos/walk_flat_021.svg](videos/walk_flat_021.svg) |
| walk_flat | 23 | true | — | 6.66 (n=1) | cf208b145b99 | [videos/walk_flat_023.svg](videos/walk_flat_023.svg) |
| walk_flat | 22 | true | — | 6.64 (n=1) | 434846d64bd5 | [videos/walk_flat_022.svg](videos/walk_flat_022.svg) |
| walk_flat | 24 | true | — | 6.66 (n=1) | 80901bcfc9dd | [videos/walk_flat_024.svg](videos/walk_flat_024.svg) |
| walk_flat | 26 | true | — | 6.64 (n=1) | e5d3353f8358 | [videos/walk_flat_026.svg](videos/walk_flat_026.svg) |
| walk_flat | 25 | true | — | 6.66 (n=1) | 42edb67b3a82 | [videos/walk_flat_025.svg](videos/walk_flat_025.svg) |
| walk_flat | 27 | true | — | 6.64 (n=1) | cb1d078a676a | [videos/walk_flat_027.svg](videos/walk_flat_027.svg) |
| walk_flat | 28 | true | — | 6.64 (n=1) | ebe7c5c95fe5 | [videos/walk_flat_028.svg](videos/walk_flat_028.svg) |
| walk_flat | 29 | true | — | 6.64 (n=1) | a141c0420812 | [videos/walk_flat_029.svg](videos/walk_flat_029.svg) |
| walk_flat | 30 | true | — | 6.66 (n=1) | 77ebba1e7c86 | [videos/walk_flat_030.svg](videos/walk_flat_030.svg) |
| walk_flat | 31 | true | — | 6.64 (n=1) | 11408c13f005 | [videos/walk_flat_031.svg](videos/walk_flat_031.svg) |
| walk_flat | 33 | true | — | 6.64 (n=1) | c35f25c30022 | [videos/walk_flat_033.svg](videos/walk_flat_033.svg) |
| walk_flat | 32 | true | — | 6.66 (n=1) | 0165d4896617 | [videos/walk_flat_032.svg](videos/walk_flat_032.svg) |
| walk_flat | 35 | true | — | 6.64 (n=1) | 94af6c97099d | [videos/walk_flat_035.svg](videos/walk_flat_035.svg) |
| walk_flat | 34 | true | — | 6.64 (n=1) | 627edc145231 | [videos/walk_flat_034.svg](videos/walk_flat_034.svg) |
| walk_flat | 38 | true | — | 6.64 (n=1) | a5547193b7f5 | [videos/walk_flat_038.svg](videos/walk_flat_038.svg) |
| walk_flat | 39 | true | — | 6.64 (n=1) | 12b8a3daea49 | [videos/walk_flat_039.svg](videos/walk_flat_039.svg) |
| walk_flat | 37 | true | — | 6.64 (n=1) | d86f6cf4c9f4 | [videos/walk_flat_037.svg](videos/walk_flat_037.svg) |
| walk_flat | 36 | true | — | 6.66 (n=1) | 98aeccbbb6fa | [videos/walk_flat_036.svg](videos/walk_flat_036.svg) |
| curb_step | 10007 | true | — | 6.76 (n=1) | 7b0868835f61 | [videos/curb_step_000.svg](videos/curb_step_000.svg) |
| curb_step | 10010 | false | fall | 3.86 (n=1) | 0562b6d10113 | [videos/curb_step_003.svg](videos/curb_step_003.svg) |
| curb_step | 10009 | true | — | 7.26 (n=1) | 7101585123b2 | [videos/curb_step_002.svg](videos/curb_step_002.svg) |
| curb_step | 10008 | true | — | 6.92 (n=1) | 647c7c75c3d5 | [videos/curb_step_001.svg](videos/curb_step_001.svg) |
| curb_step | 10012 | false | fall | 4.68 (n=1) | 8ee8216e4dcd | [videos/curb_step_005.svg](videos/curb_step_005.svg) |
| curb_step | 10013 | true | — | 6.92 (n=1) | beb16de6dbc0 | [videos/curb_step_006.svg](videos/curb_step_006.svg) |
| curb_step | 10014 | false | fall | 4.20 (n=1) | 955fb7065822 | [videos/curb_step_007.svg](videos/curb_step_007.svg) |
| curb_step | 10011 | true | — | 6.94 (n=1) | 4653d2afa27d | [videos/curb_step_004.svg](videos/curb_step_004.svg) |
| curb_step | 10015 | true | — | 6.96 (n=1) | 52ccea8bd748 | [videos/curb_step_008.svg](videos/curb_step_008.svg) |
| curb_step | 10016 | false | fall | 4.20 (n=1) | b86743ad05de | [videos/curb_step_009.svg](videos/curb_step_009.svg) |
| curb_step | 10017 | false | fall | 4.22 (n=1) | d613673a3a03 | [videos/curb_step_010.svg](videos/curb_step_010.svg) |
| curb_step | 10018 | false | fall | 4.24 (n=1) | 6f5276ca775a | [videos/curb_step_011.svg](videos/curb_step_011.svg) |
| curb_step | 10019 | false | fall | 4.12 (n=1) | bf874af68b50 | [videos/curb_step_012.svg](videos/curb_step_012.svg) |
| curb_step | 10021 | false | fall | 4.64 (n=1) | f4cbf86ea185 | [videos/curb_step_014.svg](videos/curb_step_014.svg) |
| curb_step | 10020 | false | fall | 4.74 (n=1) | 85784991fc03 | [videos/curb_step_013.svg](videos/curb_step_013.svg) |
| curb_step | 10022 | false | fall | 4.12 (n=1) | 701c767d44c0 | [videos/curb_step_015.svg](videos/curb_step_015.svg) |
| curb_step | 10023 | false | fall | 3.86 (n=1) | 0dfc6157fc68 | [videos/curb_step_016.svg](videos/curb_step_016.svg) |
| curb_step | 10024 | true | — | 7.08 (n=1) | 47e8d21da8af | [videos/curb_step_017.svg](videos/curb_step_017.svg) |
| curb_step | 10025 | false | fall | 3.88 (n=1) | 960b8ed5c177 | [videos/curb_step_018.svg](videos/curb_step_018.svg) |
| curb_step | 10026 | false | fall | 4.58 (n=1) | 533f745a5563 | [videos/curb_step_019.svg](videos/curb_step_019.svg) |
| curb_step | 10027 | true | — | 7.14 (n=1) | 1ec56b35183c | [videos/curb_step_020.svg](videos/curb_step_020.svg) |
| curb_step | 10030 | false | fall | 3.90 (n=1) | f7e53662a58f | [videos/curb_step_023.svg](videos/curb_step_023.svg) |
| curb_step | 10029 | true | — | 6.90 (n=1) | a58752676a01 | [videos/curb_step_022.svg](videos/curb_step_022.svg) |
| curb_step | 10031 | false | fall | 4.82 (n=1) | 216bb3c9ae7b | [videos/curb_step_024.svg](videos/curb_step_024.svg) |
| curb_step | 10028 | true | — | 7.20 (n=1) | 981a567da959 | [videos/curb_step_021.svg](videos/curb_step_021.svg) |
| curb_step | 10033 | false | fall | 3.80 (n=1) | 033a26042e87 | [videos/curb_step_026.svg](videos/curb_step_026.svg) |
| curb_step | 10034 | false | fall | 4.62 (n=1) | 2032d13c0929 | [videos/curb_step_027.svg](videos/curb_step_027.svg) |
| curb_step | 10032 | true | — | 6.82 (n=1) | 8ed5d20f90f7 | [videos/curb_step_025.svg](videos/curb_step_025.svg) |
| curb_step | 10036 | true | — | 6.78 (n=1) | 0c5e581035b9 | [videos/curb_step_029.svg](videos/curb_step_029.svg) |
| curb_step | 10035 | false | fall | 4.22 (n=1) | 94768c9b20b2 | [videos/curb_step_028.svg](videos/curb_step_028.svg) |
| curb_step | 10037 | true | — | 6.92 (n=1) | dee4fe4a269b | [videos/curb_step_030.svg](videos/curb_step_030.svg) |
| curb_step | 10038 | true | — | 7.02 (n=1) | 40934f519b27 | [videos/curb_step_031.svg](videos/curb_step_031.svg) |
| curb_step | 10041 | false | fall | 3.92 (n=1) | 1eaa62c19a6b | [videos/curb_step_034.svg](videos/curb_step_034.svg) |
| curb_step | 10039 | true | — | 6.86 (n=1) | 6704665af32a | [videos/curb_step_032.svg](videos/curb_step_032.svg) |
| curb_step | 10042 | false | fall | 4.04 (n=1) | 3da1fcc86704 | [videos/curb_step_035.svg](videos/curb_step_035.svg) |
| curb_step | 10040 | false | fall | 4.00 (n=1) | 80a0ecab945c | [videos/curb_step_033.svg](videos/curb_step_033.svg) |
| curb_step | 10043 | true | — | 7.14 (n=1) | 2b6ac6e6047c | [videos/curb_step_036.svg](videos/curb_step_036.svg) |
| curb_step | 10046 | true | — | 6.78 (n=1) | f47934291f24 | [videos/curb_step_039.svg](videos/curb_step_039.svg) |
| curb_step | 10044 | true | — | 6.92 (n=1) | f97b2a6c61af | [videos/curb_step_037.svg](videos/curb_step_037.svg) |
| curb_step | 10045 | true | — | 6.92 (n=1) | 1dbfab9a1994 | [videos/curb_step_038.svg](videos/curb_step_038.svg) |
| ramp_traverse | 20014 | true | — | 13.68 (n=1) | 2d3ab3112929 | [videos/ramp_traverse_000.svg](videos/ramp_traverse_000.svg) |
| ramp_traverse | 20015 | true | — | 9.24 (n=1) | 505ef5caed98 | [videos/ramp_traverse_001.svg](videos/ramp_traverse_001.svg) |
| ramp_traverse | 20016 | true | — | 11.16 (n=1) | 906711072d92 | [videos/ramp_traverse_002.svg](videos/ramp_traverse_002.svg) |
| ramp_traverse | 20017 | true | — | 10.70 (n=1) | 2e8550f15759 | [videos/ramp_traverse_003.svg](videos/ramp_traverse_003.svg) |
| ramp_traverse | 20019 | true | — | 8.86 (n=1) | e54e1c789a57 | [videos/ramp_traverse_005.svg](videos/ramp_traverse_005.svg) |
| ramp_traverse | 20018 | false | timeout | 15.00 (n=1) | b44f17e23cd8 | [videos/ramp_traverse_004.svg](videos/ramp_traverse_004.svg) |
| ramp_traverse | 20020 | true | — | 10.02 (n=1) | 0a87a638ad9a | [videos/ramp_traverse_006.svg](videos/ramp_traverse_006.svg) |
| ramp_traverse | 20021 | true | — | 8.74 (n=1) | 158611ca3130 | [videos/ramp_traverse_007.svg](videos/ramp_traverse_007.svg) |
| ramp_traverse | 20023 | true | — | 7.70 (n=1) | 02c545f76e0a | [videos/ramp_traverse_009.svg](videos/ramp_traverse_009.svg) |
| ramp_traverse | 20022 | true | — | 8.62 (n=1) | 9ca2dd5ddae9 | [videos/ramp_traverse_008.svg](videos/ramp_traverse_008.svg) |
| ramp_traverse | 20025 | true | — | 8.80 (n=1) | 481c83022d13 | [videos/ramp_traverse_011.svg](videos/ramp_traverse_011.svg) |
| ramp_traverse | 20024 | true | — | 12.12 (n=1) | b368612103a3 | [videos/ramp_traverse_010.svg](videos/ramp_traverse_010.svg) |
| ramp_traverse | 20026 | true | — | 12.76 (n=1) | 73d7f19b3407 | [videos/ramp_traverse_012.svg](videos/ramp_traverse_012.svg) |
| ramp_traverse | 20027 | true | — | 13.62 (n=1) | ccc324b2c2f1 | [videos/ramp_traverse_013.svg](videos/ramp_traverse_013.svg) |
| ramp_traverse | 20029 | true | — | 8.04 (n=1) | bad273e8d016 | [videos/ramp_traverse_015.svg](videos/ramp_traverse_015.svg) |
| ramp_traverse | 20028 | true | — | 8.50 (n=1) | 9e6ee00aad5d | [videos/ramp_traverse_014.svg](videos/ramp_traverse_014.svg) |
| ramp_traverse | 20031 | true | — | 10.66 (n=1) | c31e25c1f947 | [videos/ramp_traverse_017.svg](videos/ramp_traverse_017.svg) |
| ramp_traverse | 20030 | true | — | 13.10 (n=1) | d36b78df6b94 | [videos/ramp_traverse_016.svg](videos/ramp_traverse_016.svg) |
| ramp_traverse | 20032 | true | — | 11.52 (n=1) | a1c9c79969f0 | [videos/ramp_traverse_018.svg](videos/ramp_traverse_018.svg) |
| ramp_traverse | 20033 | true | — | 12.04 (n=1) | 2cad39692f11 | [videos/ramp_traverse_019.svg](videos/ramp_traverse_019.svg) |
| ramp_traverse | 20034 | true | — | 8.78 (n=1) | 4e1c4e106828 | [videos/ramp_traverse_020.svg](videos/ramp_traverse_020.svg) |
| ramp_traverse | 20035 | true | — | 12.00 (n=1) | c4a46a2561be | [videos/ramp_traverse_021.svg](videos/ramp_traverse_021.svg) |
| ramp_traverse | 20036 | true | — | 10.28 (n=1) | cfee13eb133a | [videos/ramp_traverse_022.svg](videos/ramp_traverse_022.svg) |
| ramp_traverse | 20037 | false | out_of_bounds | 14.86 (n=1) | 4fbdf9122b06 | [videos/ramp_traverse_023.svg](videos/ramp_traverse_023.svg) |
| ramp_traverse | 20038 | true | — | 9.06 (n=1) | 5914f092a5d8 | [videos/ramp_traverse_024.svg](videos/ramp_traverse_024.svg) |
| ramp_traverse | 20039 | true | — | 9.68 (n=1) | 49c466241a31 | [videos/ramp_traverse_025.svg](videos/ramp_traverse_025.svg) |
| ramp_traverse | 20042 | true | — | 7.62 (n=1) | 42507e624390 | [videos/ramp_traverse_028.svg](videos/ramp_traverse_028.svg) |
| ramp_traverse | 20040 | false | out_of_bounds | 14.04 (n=1) | d7ec9a2c9650 | [videos/ramp_traverse_026.svg](videos/ramp_traverse_026.svg) |
| ramp_traverse | 20041 | true | — | 12.78 (n=1) | 47877befabc0 | [videos/ramp_traverse_027.svg](videos/ramp_traverse_027.svg) |
| ramp_traverse | 20043 | true | — | 7.84 (n=1) | 162548584c7e | [videos/ramp_traverse_029.svg](videos/ramp_traverse_029.svg) |
| ramp_traverse | 20045 | true | — | 7.72 (n=1) | f14ed255d95e | [videos/ramp_traverse_031.svg](videos/ramp_traverse_031.svg) |
| ramp_traverse | 20044 | true | — | 12.82 (n=1) | ab27b97c6d2f | [videos/ramp_traverse_030.svg](videos/ramp_traverse_030.svg) |
| ramp_traverse | 20046 | true | — | 7.74 (n=1) | f80028a86617 | [videos/ramp_traverse_032.svg](videos/ramp_traverse_032.svg) |
| ramp_traverse | 20047 | true | — | 13.34 (n=1) | 3af47dae9f8f | [videos/ramp_traverse_033.svg](videos/ramp_traverse_033.svg) |
| ramp_traverse | 20049 | true | — | 11.06 (n=1) | c791df934b8e | [videos/ramp_traverse_035.svg](videos/ramp_traverse_035.svg) |
| ramp_traverse | 20048 | false | out_of_bounds | 14.90 (n=1) | c86cc7497c85 | [videos/ramp_traverse_034.svg](videos/ramp_traverse_034.svg) |
| ramp_traverse | 20050 | true | — | 8.26 (n=1) | 39fa4816310e | [videos/ramp_traverse_036.svg](videos/ramp_traverse_036.svg) |
| ramp_traverse | 20052 | false | out_of_bounds | 14.46 (n=1) | 962f94b4184e | [videos/ramp_traverse_038.svg](videos/ramp_traverse_038.svg) |
| step_field | 30021 | false | fall | 11.90 (n=1) | bdb97049adef | [videos/step_field_000.svg](videos/step_field_000.svg) |
| step_field | 30022 | true | — | 7.02 (n=1) | a270bda2a4ef | [videos/step_field_001.svg](videos/step_field_001.svg) |
| step_field | 30024 | false | fall | 3.10 (n=1) | f089ccc16701 | [videos/step_field_003.svg](videos/step_field_003.svg) |
| step_field | 30025 | true | — | 7.44 (n=1) | 79303ba49ed9 | [videos/step_field_004.svg](videos/step_field_004.svg) |
| step_field | 30023 | true | — | 7.00 (n=1) | 94b05ab9462c | [videos/step_field_002.svg](videos/step_field_002.svg) |
| step_field | 30026 | true | — | 6.84 (n=1) | e567926b668b | [videos/step_field_005.svg](videos/step_field_005.svg) |
| step_field | 30027 | true | — | 7.36 (n=1) | 0daba2026818 | [videos/step_field_006.svg](videos/step_field_006.svg) |
| step_field | 30028 | true | — | 6.86 (n=1) | 33d2dc87238c | [videos/step_field_007.svg](videos/step_field_007.svg) |
| step_field | 30029 | false | fall | 3.08 (n=1) | 9432596dfc52 | [videos/step_field_008.svg](videos/step_field_008.svg) |
| step_field | 30030 | true | — | 6.90 (n=1) | 81d61df6c222 | [videos/step_field_009.svg](videos/step_field_009.svg) |
| step_field | 30032 | true | — | 6.44 (n=1) | 3c2a69a8774c | [videos/step_field_011.svg](videos/step_field_011.svg) |
| step_field | 30031 | true | — | 7.52 (n=1) | b9fbd439c998 | [videos/step_field_010.svg](videos/step_field_010.svg) |
| step_field | 30033 | true | — | 7.50 (n=1) | de67f0cdc7fb | [videos/step_field_012.svg](videos/step_field_012.svg) |
| ramp_traverse | 20051 | true | — | 9.02 (n=1) | 7cc89d1a8df0 | [videos/ramp_traverse_037.svg](videos/ramp_traverse_037.svg) |
| step_field | 30034 | true | — | 7.48 (n=1) | 8c414eb310c7 | [videos/step_field_013.svg](videos/step_field_013.svg) |
| step_field | 30035 | true | — | 6.30 (n=1) | c486aa6e5a66 | [videos/step_field_014.svg](videos/step_field_014.svg) |
| step_field | 30037 | true | — | 6.54 (n=1) | 7f095b978391 | [videos/step_field_016.svg](videos/step_field_016.svg) |
| step_field | 30038 | false | fall | 3.10 (n=1) | 277ebb1bb844 | [videos/step_field_017.svg](videos/step_field_017.svg) |
| step_field | 30039 | true | — | 7.06 (n=1) | 063bd02449de | [videos/step_field_018.svg](videos/step_field_018.svg) |
| step_field | 30040 | true | — | 7.38 (n=1) | e613b309c091 | [videos/step_field_019.svg](videos/step_field_019.svg) |
| step_field | 30041 | true | — | 7.90 (n=1) | 9c3f47db70bb | [videos/step_field_020.svg](videos/step_field_020.svg) |
| step_field | 30042 | true | — | 7.68 (n=1) | f1946a53a28b | [videos/step_field_021.svg](videos/step_field_021.svg) |
| step_field | 30043 | true | — | 7.68 (n=1) | e9e37a6556d8 | [videos/step_field_022.svg](videos/step_field_022.svg) |
| step_field | 30044 | true | — | 7.12 (n=1) | 8a9f5838a625 | [videos/step_field_023.svg](videos/step_field_023.svg) |
| ramp_traverse | 20053 | true | — | 11.44 (n=1) | d36aa51fedd4 | [videos/ramp_traverse_039.svg](videos/ramp_traverse_039.svg) |
| step_field | 30045 | true | — | 6.90 (n=1) | 0020a7da7716 | [videos/step_field_024.svg](videos/step_field_024.svg) |
| step_field | 30046 | true | — | 6.90 (n=1) | 6fe453105ccb | [videos/step_field_025.svg](videos/step_field_025.svg) |
| step_field | 30049 | true | — | 6.90 (n=1) | b8feebd428e3 | [videos/step_field_028.svg](videos/step_field_028.svg) |
| step_field | 30048 | true | — | 5.86 (n=1) | 20b784a38dc7 | [videos/step_field_027.svg](videos/step_field_027.svg) |
| step_field | 30047 | true | — | 7.36 (n=1) | 5e6b0107d920 | [videos/step_field_026.svg](videos/step_field_026.svg) |
| step_field | 30050 | true | — | 6.38 (n=1) | c89787c80488 | [videos/step_field_029.svg](videos/step_field_029.svg) |
| step_field | 30051 | true | — | 6.70 (n=1) | ec1ea31df6ba | [videos/step_field_030.svg](videos/step_field_030.svg) |
| step_field | 30052 | false | fall | 3.08 (n=1) | 196096a4d04c | [videos/step_field_031.svg](videos/step_field_031.svg) |
| step_field | 30053 | true | — | 6.92 (n=1) | 53ec64262408 | [videos/step_field_032.svg](videos/step_field_032.svg) |
| step_field | 30054 | true | — | 6.86 (n=1) | b362c536e0e5 | [videos/step_field_033.svg](videos/step_field_033.svg) |
| step_field | 30055 | true | — | 7.34 (n=1) | 64d670a2b6d0 | [videos/step_field_034.svg](videos/step_field_034.svg) |
| step_field | 30056 | false | fall | 4.00 (n=1) | 64487f485240 | [videos/step_field_035.svg](videos/step_field_035.svg) |
| step_field | 30057 | true | — | 7.48 (n=1) | 2e4506097c3a | [videos/step_field_036.svg](videos/step_field_036.svg) |
| step_field | 30058 | false | fall | 4.22 (n=1) | 2b6925d7b65d | [videos/step_field_037.svg](videos/step_field_037.svg) |
| step_field | 30059 | true | — | 7.04 (n=1) | aa0026718079 | [videos/step_field_038.svg](videos/step_field_038.svg) |
| step_field | 30060 | true | — | 7.06 (n=1) | c1be1a96b673 | [videos/step_field_039.svg](videos/step_field_039.svg) |
| walk_push | 40028 | true | — | 7.12 (n=1) | c453e15fcd47 | [videos/walk_push_000.svg](videos/walk_push_000.svg) |
| walk_push | 40029 | true | — | 7.12 (n=1) | 4074ec689bd2 | [videos/walk_push_001.svg](videos/walk_push_001.svg) |
| walk_push | 40030 | true | — | 6.88 (n=1) | cd978556e744 | [videos/walk_push_002.svg](videos/walk_push_002.svg) |
| walk_push | 40032 | true | — | 6.66 (n=1) | fa375afafc45 | [videos/walk_push_004.svg](videos/walk_push_004.svg) |
| step_field | 30036 | true | — | 6.92 (n=1) | e66e153afcb8 | [videos/step_field_015.svg](videos/step_field_015.svg) |
| walk_push | 40033 | true | — | 7.18 (n=1) | 7a65476692eb | [videos/walk_push_005.svg](videos/walk_push_005.svg) |
| walk_push | 40034 | true | — | 6.72 (n=1) | 022e511783c7 | [videos/walk_push_006.svg](videos/walk_push_006.svg) |
| walk_push | 40036 | false | out_of_bounds | 3.90 (n=1) | 6c8e956b5fb1 | [videos/walk_push_008.svg](videos/walk_push_008.svg) |
| walk_push | 40037 | true | — | 6.64 (n=1) | c2960efdcff8 | [videos/walk_push_009.svg](videos/walk_push_009.svg) |
| walk_push | 40038 | false | out_of_bounds | 6.24 (n=1) | a7011df8bca2 | [videos/walk_push_010.svg](videos/walk_push_010.svg) |
| walk_push | 40039 | false | fall | 3.50 (n=1) | 91ad50c21e9c | [videos/walk_push_011.svg](videos/walk_push_011.svg) |
| walk_push | 40040 | false | out_of_bounds | 4.18 (n=1) | 0548f13b5127 | [videos/walk_push_012.svg](videos/walk_push_012.svg) |
| walk_push | 40041 | false | out_of_bounds | 6.76 (n=1) | b625acecaa69 | [videos/walk_push_013.svg](videos/walk_push_013.svg) |
| walk_push | 40042 | true | — | 6.90 (n=1) | 2131fa961194 | [videos/walk_push_014.svg](videos/walk_push_014.svg) |
| walk_push | 40043 | true | — | 6.64 (n=1) | b8901346a0f4 | [videos/walk_push_015.svg](videos/walk_push_015.svg) |
| walk_push | 40044 | true | — | 6.78 (n=1) | 74711fad364d | [videos/walk_push_016.svg](videos/walk_push_016.svg) |
| walk_push | 40045 | true | — | 7.24 (n=1) | 4e0e303016a5 | [videos/walk_push_017.svg](videos/walk_push_017.svg) |
| walk_push | 40031 | true | — | 6.98 (n=1) | cf75329d12ea | [videos/walk_push_003.svg](videos/walk_push_003.svg) |
| walk_push | 40046 | true | — | 7.30 (n=1) | 4b121285a7de | [videos/walk_push_018.svg](videos/walk_push_018.svg) |
| walk_push | 40047 | true | — | 6.66 (n=1) | 77aeee6462aa | [videos/walk_push_019.svg](videos/walk_push_019.svg) |
| walk_push | 40049 | true | — | 6.80 (n=1) | 01049ef97879 | [videos/walk_push_021.svg](videos/walk_push_021.svg) |
| walk_push | 40050 | true | — | 7.02 (n=1) | 89856ec4f3d5 | [videos/walk_push_022.svg](videos/walk_push_022.svg) |
| walk_push | 40051 | false | out_of_bounds | 6.54 (n=1) | c98b2cd88ecd | [videos/walk_push_023.svg](videos/walk_push_023.svg) |
| walk_push | 40052 | true | — | 6.98 (n=1) | e245f9b8d622 | [videos/walk_push_024.svg](videos/walk_push_024.svg) |
| walk_push | 40048 | true | — | 6.90 (n=1) | 3c4409a021c4 | [videos/walk_push_020.svg](videos/walk_push_020.svg) |
| walk_push | 40053 | true | — | 6.80 (n=1) | 5f3cbf3c7ca2 | [videos/walk_push_025.svg](videos/walk_push_025.svg) |
| walk_push | 40054 | true | — | 6.86 (n=1) | a1e081c9d4f8 | [videos/walk_push_026.svg](videos/walk_push_026.svg) |
| walk_push | 40055 | false | out_of_bounds | 4.86 (n=1) | 1294a4f50b12 | [videos/walk_push_027.svg](videos/walk_push_027.svg) |
| walk_push | 40035 | true | — | 7.16 (n=1) | ae9e96669827 | [videos/walk_push_007.svg](videos/walk_push_007.svg) |
| walk_push | 40056 | true | — | 6.80 (n=1) | f5f60cbd0cf1 | [videos/walk_push_028.svg](videos/walk_push_028.svg) |
| walk_push | 40057 | true | — | 6.72 (n=1) | ea07215914b8 | [videos/walk_push_029.svg](videos/walk_push_029.svg) |
| walk_push | 40058 | true | — | 7.16 (n=1) | 8d064fbd4e71 | [videos/walk_push_030.svg](videos/walk_push_030.svg) |
| walk_push | 40060 | true | — | 6.98 (n=1) | d44a8eb049b2 | [videos/walk_push_032.svg](videos/walk_push_032.svg) |
| walk_push | 40061 | false | out_of_bounds | 4.88 (n=1) | 69c00f68d71a | [videos/walk_push_033.svg](videos/walk_push_033.svg) |
| walk_push | 40062 | false | out_of_bounds | 6.90 (n=1) | e7926324926f | [videos/walk_push_034.svg](videos/walk_push_034.svg) |
| walk_push | 40063 | true | — | 6.82 (n=1) | 03e87e2bc9db | [videos/walk_push_035.svg](videos/walk_push_035.svg) |
| walk_push | 40059 | true | — | 6.92 (n=1) | 000c17582e8d | [videos/walk_push_031.svg](videos/walk_push_031.svg) |
| walk_push | 40064 | true | — | 7.22 (n=1) | 9e2a3a02e6b2 | [videos/walk_push_036.svg](videos/walk_push_036.svg) |
| walk_push | 40065 | true | — | 6.82 (n=1) | aa640ee0863d | [videos/walk_push_037.svg](videos/walk_push_037.svg) |
| walk_push | 40066 | true | — | 6.86 (n=1) | 9ad6b84040c1 | [videos/walk_push_038.svg](videos/walk_push_038.svg) |
| walk_push | 40067 | true | — | 6.82 (n=1) | 1c2f7825fd0a | [videos/walk_push_039.svg](videos/walk_push_039.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --controller rl_walk_0.5 --trials 40 --workers 4 --out examples/g1_walk -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_walk-g1_walk-rl_walk_0.5-20261213-132734",
  "suite": {
    "name": "g1_walk",
    "path": "suites/g1_walk.yaml",
    "sha256": "fdd30ca5eee090e8f47268c1ece1d35f8293871be7a8db1ba16545adc275bc10",
    "n_tasks": 5,
    "trials_per_task": 40
  },
  "adapter": {
    "name": "g1_walk",
    "sim": "mujoco",
    "sim_version": "4.1.0",
    "robot": "unitree_g1 12-dof (unitree_rl_gym)",
    "model_sha256": "747ede40aa726b7352bae8353e95d0d0f908cec2257a27cbd78bc6e5a2d5a314",
    "fixed_dt": 0.02,
    "physics_dt": 0.002,
    "torch_version": "2.15.0",
    "torch_threads": 1,
    "enhanced_determinism": "MuJoCo + single-thread torch CPU, same machine",
    "controller": "rl_walk_0.5",
    "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
    "controller_note": "Unitree pretrained RL walking policy, commanded vx=0.5 m/s",
    "adapter_kwargs": {
      "controller": "rl_walk_0.5",
      "capture_video": false,
      "video_dir": null,
      "fps": 25,
      "width": 480,
      "height": 270
    }
  },
  "robot": "unitree_g1 12-dof (unitree_rl_gym)",
  "controller": "rl_walk_0.5",
  "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": "MuJoCo + single-thread torch CPU, same machine"
  },
  "seeds": {
    "base_seed": 0,
    "trials_per_task": 40,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "walk_flat": [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        26,
        27,
        28,
        29,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39
      ],
      "curb_step": [
        10007,
        10008,
        10009,
        10010,
        10011,
        10012,
        10013,
        10014,
        10015,
        10016,
        10017,
        10018,
        10019,
        10020,
        10021,
        10022,
        10023,
        10024,
        10025,
        10026,
        10027,
        10028,
        10029,
        10030,
        10031,
        10032,
        10033,
        10034,
        10035,
        10036,
        10037,
        10038,
        10039,
        10040,
        10041,
        10042,
        10043,
        10044,
        10045,
        10046
      ],
      "ramp_traverse": [
        20014,
        20015,
        20016,
        20017,
        20018,
        20019,
        20020,
        20021,
        20022,
        20023,
        20024,
        20025,
        20026,
        20027,
        20028,
        20029,
        20030,
        20031,
        20032,
        20033,
        20034,
        20035,
        20036,
        20037,
        20038,
        20039,
        20040,
        20041,
        20042,
        20043,
        20044,
        20045,
        20046,
        20047,
        20048,
        20049,
        20050,
        20051,
        20052,
        20053
      ],
      "step_field": [
        30021,
        30022,
        30023,
        30024,
        30025,
        30026,
        30027,
        30028,
        30029,
        30030,
        30031,
        30032,
        30033,
        30034,
        30035,
        30036,
        30037,
        30038,
        30039,
        30040,
        30041,
        30042,
        30043,
        30044,
        30045,
        30046,
        30047,
        30048,
        30049,
        30050,
        30051,
        30052,
        30053,
        30054,
        30055,
        30056,
        30057,
        30058,
        30059,
        30060
      ],
      "walk_push": [
        40028,
        40029,
        40030,
        40031,
        40032,
        40033,
        40034,
        40035,
        40036,
        40037,
        40038,
        40039,
        40040,
        40041,
        40042,
        40043,
        40044,
        40045,
        40046,
        40047,
        40048,
        40049,
        40050,
        40051,
        40052,
        40053,
        40054,
        40055,
        40056,
        40057,
        40058,
        40059,
        40060,
        40061,
        40062,
        40063,
        40064,
        40065,
        40066,
        40067
      ]
    }
  },
  "git": {
    "commit": "cff21f4b5454b3e676370e5d3ec6bea812d0b5dc",
    "dirty": true
  },
  "platform": {
    "os": "Darwin 27.0.0",
    "machine": "arm64",
    "cpu": "Apple M2",
    "gpu": "Apple arm64 integrated",
    "python": "3.12.13"
  },
  "packages": {
    "hbench": "0.1.0",
    "pyyaml": "6.0.4",
    "numpy": "2.5.5",
    "torch": "2.15.0"
  },
  "started_at": "2026-12-13T21:27:34+00:00",
  "ended_at": "2026-12-13T21:27:56+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_walk.yaml",
    "--adapter",
    "g1_walk",
    "--controller",
    "rl_walk_0.5",
    "--trials",
    "40",
    "--workers",
    "4",
    "--out",
    "examples/g1_walk",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 200,
    "wall_s": 21.238,
    "trials_per_s": 9.417
  }
}
```
</details>
