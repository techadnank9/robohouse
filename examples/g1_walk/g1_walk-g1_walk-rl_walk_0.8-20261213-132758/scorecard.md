# Humanoid benchmark — g1_walk

Robot: unitree_g1 12-dof (unitree_rl_gym) · Controller: rl_walk_0.8 · Suite: g1_walk · Run: g1_walk-g1_walk-rl_walk_0.8-20261213-132758 · Date: 2026-12-13T21:27:58+00:00

200/200 reproduced exactly (n=200)

## Overall score

86.5% [mean Wilson bounds 74.2%, 92.4%] (n=5 measured tasks; n=200 trials; n=5 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

86.5% [mean Wilson bounds 74.2%, 92.4%] (n=5 measured tasks; n=200 trials; n=5 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| walk_flat | n=40 | 100.0% [91.2%, 100.0%] (n=40) | 4.40 (4.40–4.40; n=40) | 0.00 (n=40) | hbench control task (not in NIST list) | provisional |
| curb_step | n=40 | 70.0% [54.6%, 81.9%] (n=40) | 4.56 (4.50–4.60; n=28) | 0.30 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| ramp_traverse | n=40 | 100.0% [91.2%, 100.0%] (n=40) | 5.96 (5.32–6.54; n=40) | 0.00 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| step_field | n=40 | 72.5% [57.2%, 83.9%] (n=40) | 4.70 (4.66–4.84; n=29) | 0.25 (n=40) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| walk_push | n=40 | 90.0% [76.9%, 96.0%] (n=40) | 4.49 (4.42–4.60; n=36) | 0.03 (n=40) | hbench (disturbance rejection while walking; not in NIST list) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 23 (n=200 trials) |
| out_of_bounds | 4 (n=200 trials) |


## Failure gallery

27 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| walk_flat | 0.076 (p99 max 0.785) | 0.252 | 3,126 vs 50.0 required | 62.5× | n=40 |
| curb_step | 0.080 (p99 max 2.274) | 0.262 | 2,979 vs 50.0 required | 59.6× | n=40 |
| ramp_traverse | 0.073 (p99 max 0.552) | 0.258 | 3,061 vs 50.0 required | 61.2× | n=40 |
| step_field | 0.100 (p99 max 1.331) | 0.353 | 2,300 vs 50.0 required | 46.0× | n=40 |
| walk_push | 0.076 (p99 max 0.855) | 0.257 | 3,087 vs 50.0 required | 61.7× | n=40 |

Run throughput: 11.326 trials/s with 4 worker(s), 200 trials in 17.659 s.


## Difficulty curves

### curb_step vs curb_height_m

| curb_height_m | success [95% CI] (n) |
|---|---|
| 0.0204–0.0379 | 100% [74%, 100%] (n=11) |
| 0.0379–0.0555 | 100% [74%, 100%] (n=11) |
| 0.0555–0.0731 | 46% [23%, 71%] (n=13) |
| 0.0731–0.0906 | 0% [0%, 43%] (n=5) |

### curb_step vs curb_x_m

| curb_x_m | success [95% CI] (n) |
|---|---|
| 1.21–1.36 | 64% [35%, 85%] (n=11) |
| 1.36–1.5 | 69% [44%, 86%] (n=16) |
| 1.5–1.65 | 89% [56%, 98%] (n=9) |
| 1.65–1.8 | 50% [15%, 85%] (n=4) |

### ramp_traverse vs ramp_deg

| ramp_deg | success [95% CI] (n) |
|---|---|
| 3–5.11 | 100% [70%, 100%] (n=9) |
| 5.11–7.21 | 100% [70%, 100%] (n=9) |
| 7.21–9.31 | 100% [77%, 100%] (n=13) |
| 9.31–11.4 | 100% [70%, 100%] (n=9) |

### step_field vs step_mean_h_m

| step_mean_h_m | success [95% CI] (n) |
|---|---|
| 0.0241–0.0272 | 57% [25%, 84%] (n=7) |
| 0.0272–0.0302 | 69% [42%, 87%] (n=13) |
| 0.0302–0.0333 | 92% [65%, 99%] (n=12) |
| 0.0333–0.0364 | 62% [31%, 86%] (n=8) |

### walk_push vs push force, N (abs)

| push force, N (abs) | success [95% CI] (n) |
|---|---|
| 105–148 | 100% [74%, 100%] (n=11) |
| 148–192 | 100% [70%, 100%] (n=9) |
| 192–236 | 78% [45%, 94%] (n=9) |
| 236–280 | 82% [52%, 95%] (n=11) |

## Analysis (LLM-written, not a measurement)

**Summary**  
The RL controller `rl_walk_0.8` achieved an overall success rate of 86.5% across 5 mobility tasks, with 200 trials. It succeeded on flat walking and ramp traversal (100% success), but struggled with curb stepping (70%) and step field navigation (72.5%), primarily due to falls. Walk push showed strong performance (90%) with minimal failures.

**Failure modes**  
- *Curb step*: 12 falls occurred, mostly between 2.6–3.3 seconds into the task.  
- *Step field*: 10 falls and 1 out-of-bounds failure; falls occurred between 2.96–6.42 seconds, with one late failure at 6.42 s.  
- *Walk push*: 1 fall and 3 out-of-bounds failures, all within 3.46–4.36 seconds.  

**Statistical caveats**  
All success rates are based on *n* = 40 trials per task, with wide 95% CIs (e.g., curb step: 54.6%–81.9%). Overlapping intervals prevent confident ranking between tasks. The adapter is "mock" (g1_walk), so results are synthetic and do not reflect real-robot performance.

**Recommended next tests**  
- Test with a real robot using the same controller to validate transferability.  
- Run additional trials (e.g., *n* ≥ 100) to narrow confidence intervals and detect subtle differences.  
- Evaluate controller robustness under perturbations (e.g., variable step heights, uneven terrain) to improve generalization.

<details><summary>Per-trial observations (n=200)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| walk_flat | 0 | true | — | 4.40 (n=1) | c10690927673 | [videos/walk_flat_000.svg](videos/walk_flat_000.svg) |
| walk_flat | 1 | true | — | 4.40 (n=1) | 2c8bdad6f25a | [videos/walk_flat_001.svg](videos/walk_flat_001.svg) |
| walk_flat | 2 | true | — | 4.40 (n=1) | 1ebbcf0f9a43 | [videos/walk_flat_002.svg](videos/walk_flat_002.svg) |
| walk_flat | 3 | true | — | 4.42 (n=1) | 5fb8a179f912 | [videos/walk_flat_003.svg](videos/walk_flat_003.svg) |
| walk_flat | 6 | true | — | 4.40 (n=1) | 8652d91848cd | [videos/walk_flat_006.svg](videos/walk_flat_006.svg) |
| walk_flat | 7 | true | — | 4.44 (n=1) | ede355f5526d | [videos/walk_flat_007.svg](videos/walk_flat_007.svg) |
| walk_flat | 5 | true | — | 4.40 (n=1) | 7475cf0e1867 | [videos/walk_flat_005.svg](videos/walk_flat_005.svg) |
| walk_flat | 4 | true | — | 4.40 (n=1) | f753687a3fec | [videos/walk_flat_004.svg](videos/walk_flat_004.svg) |
| walk_flat | 10 | true | — | 4.40 (n=1) | 02f99b40d904 | [videos/walk_flat_010.svg](videos/walk_flat_010.svg) |
| walk_flat | 11 | true | — | 4.40 (n=1) | ec6735025f8e | [videos/walk_flat_011.svg](videos/walk_flat_011.svg) |
| walk_flat | 8 | true | — | 4.40 (n=1) | da9a40a89046 | [videos/walk_flat_008.svg](videos/walk_flat_008.svg) |
| walk_flat | 9 | true | — | 4.40 (n=1) | c455297a5f8e | [videos/walk_flat_009.svg](videos/walk_flat_009.svg) |
| walk_flat | 12 | true | — | 4.40 (n=1) | 90776d601e7b | [videos/walk_flat_012.svg](videos/walk_flat_012.svg) |
| walk_flat | 14 | true | — | 4.40 (n=1) | dfd48a7d2cbd | [videos/walk_flat_014.svg](videos/walk_flat_014.svg) |
| walk_flat | 15 | true | — | 4.40 (n=1) | 0f7244b9bdbc | [videos/walk_flat_015.svg](videos/walk_flat_015.svg) |
| walk_flat | 13 | true | — | 4.42 (n=1) | 89b23a8709cb | [videos/walk_flat_013.svg](videos/walk_flat_013.svg) |
| walk_flat | 16 | true | — | 4.42 (n=1) | 38e9e1e5c53b | [videos/walk_flat_016.svg](videos/walk_flat_016.svg) |
| walk_flat | 18 | true | — | 4.40 (n=1) | a707dca18fa9 | [videos/walk_flat_018.svg](videos/walk_flat_018.svg) |
| walk_flat | 19 | true | — | 4.42 (n=1) | bbb738e42ecb | [videos/walk_flat_019.svg](videos/walk_flat_019.svg) |
| walk_flat | 17 | true | — | 4.40 (n=1) | a73417a17b15 | [videos/walk_flat_017.svg](videos/walk_flat_017.svg) |
| walk_flat | 20 | true | — | 4.40 (n=1) | d39153ba9bde | [videos/walk_flat_020.svg](videos/walk_flat_020.svg) |
| walk_flat | 23 | true | — | 4.40 (n=1) | e73b84ecb957 | [videos/walk_flat_023.svg](videos/walk_flat_023.svg) |
| walk_flat | 21 | true | — | 4.40 (n=1) | 9b22dce47737 | [videos/walk_flat_021.svg](videos/walk_flat_021.svg) |
| walk_flat | 22 | true | — | 4.40 (n=1) | 0bcf3571881a | [videos/walk_flat_022.svg](videos/walk_flat_022.svg) |
| walk_flat | 24 | true | — | 4.40 (n=1) | 3d2c2fc7c76b | [videos/walk_flat_024.svg](videos/walk_flat_024.svg) |
| walk_flat | 26 | true | — | 4.40 (n=1) | 674ba90c45bc | [videos/walk_flat_026.svg](videos/walk_flat_026.svg) |
| walk_flat | 27 | true | — | 4.40 (n=1) | f8203fd657fa | [videos/walk_flat_027.svg](videos/walk_flat_027.svg) |
| walk_flat | 25 | true | — | 4.42 (n=1) | 94d8663f713c | [videos/walk_flat_025.svg](videos/walk_flat_025.svg) |
| walk_flat | 28 | true | — | 4.40 (n=1) | 70eba024cd7c | [videos/walk_flat_028.svg](videos/walk_flat_028.svg) |
| walk_flat | 30 | true | — | 4.40 (n=1) | 59c16cf1c472 | [videos/walk_flat_030.svg](videos/walk_flat_030.svg) |
| walk_flat | 32 | true | — | 4.40 (n=1) | bdd438c66a8f | [videos/walk_flat_032.svg](videos/walk_flat_032.svg) |
| walk_flat | 29 | true | — | 4.40 (n=1) | 1071ab28cfb3 | [videos/walk_flat_029.svg](videos/walk_flat_029.svg) |
| walk_flat | 31 | true | — | 4.40 (n=1) | dbbb5d44dfa9 | [videos/walk_flat_031.svg](videos/walk_flat_031.svg) |
| walk_flat | 33 | true | — | 4.40 (n=1) | f23f0b77055d | [videos/walk_flat_033.svg](videos/walk_flat_033.svg) |
| walk_flat | 34 | true | — | 4.40 (n=1) | 9c294dc74c40 | [videos/walk_flat_034.svg](videos/walk_flat_034.svg) |
| walk_flat | 35 | true | — | 4.40 (n=1) | 9fda230b34b5 | [videos/walk_flat_035.svg](videos/walk_flat_035.svg) |
| walk_flat | 36 | true | — | 4.42 (n=1) | 95aef5d22832 | [videos/walk_flat_036.svg](videos/walk_flat_036.svg) |
| walk_flat | 37 | true | — | 4.40 (n=1) | 99071dbd5a85 | [videos/walk_flat_037.svg](videos/walk_flat_037.svg) |
| walk_flat | 39 | true | — | 4.40 (n=1) | f7e4fac11462 | [videos/walk_flat_039.svg](videos/walk_flat_039.svg) |
| walk_flat | 38 | true | — | 4.40 (n=1) | be14ca901b92 | [videos/walk_flat_038.svg](videos/walk_flat_038.svg) |
| curb_step | 10007 | true | — | 4.74 (n=1) | dfc96fd1fbf5 | [videos/curb_step_000.svg](videos/curb_step_000.svg) |
| curb_step | 10008 | true | — | 4.50 (n=1) | 936eda590118 | [videos/curb_step_001.svg](videos/curb_step_001.svg) |
| curb_step | 10010 | false | fall | 2.84 (n=1) | 1e5797c6cfac | [videos/curb_step_003.svg](videos/curb_step_003.svg) |
| curb_step | 10011 | true | — | 4.50 (n=1) | e2717320d3a1 | [videos/curb_step_004.svg](videos/curb_step_004.svg) |
| curb_step | 10009 | true | — | 4.50 (n=1) | 62395384fcca | [videos/curb_step_002.svg](videos/curb_step_002.svg) |
| curb_step | 10012 | true | — | 4.38 (n=1) | ad2840804158 | [videos/curb_step_005.svg](videos/curb_step_005.svg) |
| curb_step | 10013 | true | — | 4.60 (n=1) | dda1a0b469a4 | [videos/curb_step_006.svg](videos/curb_step_006.svg) |
| curb_step | 10014 | true | — | 4.60 (n=1) | 6814de095b43 | [videos/curb_step_007.svg](videos/curb_step_007.svg) |
| curb_step | 10015 | true | — | 4.62 (n=1) | cd74cc854e5a | [videos/curb_step_008.svg](videos/curb_step_008.svg) |
| curb_step | 10016 | true | — | 4.58 (n=1) | 3a36b62c393d | [videos/curb_step_009.svg](videos/curb_step_009.svg) |
| curb_step | 10017 | true | — | 4.08 (n=1) | 6bf6062bce15 | [videos/curb_step_010.svg](videos/curb_step_010.svg) |
| curb_step | 10018 | false | fall | 2.98 (n=1) | e0f4bde37808 | [videos/curb_step_011.svg](videos/curb_step_011.svg) |
| curb_step | 10019 | true | — | 4.58 (n=1) | 9ae752a18e15 | [videos/curb_step_012.svg](videos/curb_step_012.svg) |
| curb_step | 10020 | false | fall | 2.60 (n=1) | bf401568b86d | [videos/curb_step_013.svg](videos/curb_step_013.svg) |
| curb_step | 10021 | false | fall | 3.24 (n=1) | d2f01a5b260b | [videos/curb_step_014.svg](videos/curb_step_014.svg) |
| curb_step | 10022 | false | fall | 2.94 (n=1) | 94839d6fa957 | [videos/curb_step_015.svg](videos/curb_step_015.svg) |
| curb_step | 10023 | false | fall | 2.72 (n=1) | fdb5119bbab3 | [videos/curb_step_016.svg](videos/curb_step_016.svg) |
| curb_step | 10024 | true | — | 4.48 (n=1) | ff00412b1964 | [videos/curb_step_017.svg](videos/curb_step_017.svg) |
| curb_step | 10026 | false | fall | 3.30 (n=1) | 176bcf7ffd21 | [videos/curb_step_019.svg](videos/curb_step_019.svg) |
| curb_step | 10025 | true | — | 4.56 (n=1) | 1b4cfbd8d6af | [videos/curb_step_018.svg](videos/curb_step_018.svg) |
| curb_step | 10027 | true | — | 4.68 (n=1) | 91f340505e64 | [videos/curb_step_020.svg](videos/curb_step_020.svg) |
| curb_step | 10028 | true | — | 4.72 (n=1) | a40a3e7ac7f7 | [videos/curb_step_021.svg](videos/curb_step_021.svg) |
| curb_step | 10030 | false | fall | 2.84 (n=1) | a26e9a0b6442 | [videos/curb_step_023.svg](videos/curb_step_023.svg) |
| curb_step | 10029 | true | — | 4.54 (n=1) | 0a9a76a745b4 | [videos/curb_step_022.svg](videos/curb_step_022.svg) |
| curb_step | 10031 | true | — | 4.48 (n=1) | e08665044687 | [videos/curb_step_024.svg](videos/curb_step_024.svg) |
| curb_step | 10032 | true | — | 4.54 (n=1) | 66256d3e427a | [videos/curb_step_025.svg](videos/curb_step_025.svg) |
| curb_step | 10034 | true | — | 4.34 (n=1) | 8f60e2eb3b87 | [videos/curb_step_027.svg](videos/curb_step_027.svg) |
| curb_step | 10033 | false | fall | 2.80 (n=1) | cc0498a2ff94 | [videos/curb_step_026.svg](videos/curb_step_026.svg) |
| curb_step | 10035 | false | fall | 3.10 (n=1) | 62239f9f7c5a | [videos/curb_step_028.svg](videos/curb_step_028.svg) |
| curb_step | 10036 | true | — | 4.54 (n=1) | 28c24c59ea7d | [videos/curb_step_029.svg](videos/curb_step_029.svg) |
| curb_step | 10037 | true | — | 4.64 (n=1) | f11a6104a07a | [videos/curb_step_030.svg](videos/curb_step_030.svg) |
| curb_step | 10038 | true | — | 4.62 (n=1) | f181319f925a | [videos/curb_step_031.svg](videos/curb_step_031.svg) |
| curb_step | 10039 | true | — | 4.50 (n=1) | 0146ea1f34fa | [videos/curb_step_032.svg](videos/curb_step_032.svg) |
| curb_step | 10040 | false | fall | 2.86 (n=1) | 576faa14d4f7 | [videos/curb_step_033.svg](videos/curb_step_033.svg) |
| curb_step | 10041 | false | fall | 2.86 (n=1) | 916fe098de45 | [videos/curb_step_034.svg](videos/curb_step_034.svg) |
| curb_step | 10043 | true | — | 4.62 (n=1) | 4f95f9306341 | [videos/curb_step_036.svg](videos/curb_step_036.svg) |
| curb_step | 10042 | true | — | 4.58 (n=1) | 08171aae000f | [videos/curb_step_035.svg](videos/curb_step_035.svg) |
| curb_step | 10044 | true | — | 4.50 (n=1) | 6151104cebfc | [videos/curb_step_037.svg](videos/curb_step_037.svg) |
| curb_step | 10045 | true | — | 4.60 (n=1) | 935f95e90fbf | [videos/curb_step_038.svg](videos/curb_step_038.svg) |
| curb_step | 10046 | true | — | 4.56 (n=1) | b6d0fe8ae1e1 | [videos/curb_step_039.svg](videos/curb_step_039.svg) |
| ramp_traverse | 20014 | true | — | 6.76 (n=1) | ec3936cc9a4c | [videos/ramp_traverse_000.svg](videos/ramp_traverse_000.svg) |
| ramp_traverse | 20015 | true | — | 5.48 (n=1) | 660eca87183b | [videos/ramp_traverse_001.svg](videos/ramp_traverse_001.svg) |
| ramp_traverse | 20016 | true | — | 6.10 (n=1) | 9aee878c5fa2 | [videos/ramp_traverse_002.svg](videos/ramp_traverse_002.svg) |
| ramp_traverse | 20017 | true | — | 5.96 (n=1) | 8615a4609f0d | [videos/ramp_traverse_003.svg](videos/ramp_traverse_003.svg) |
| ramp_traverse | 20019 | true | — | 5.34 (n=1) | bc3c075093ed | [videos/ramp_traverse_005.svg](videos/ramp_traverse_005.svg) |
| ramp_traverse | 20018 | true | — | 7.14 (n=1) | b47897bce273 | [videos/ramp_traverse_004.svg](videos/ramp_traverse_004.svg) |
| ramp_traverse | 20020 | true | — | 5.76 (n=1) | 0302fa467974 | [videos/ramp_traverse_006.svg](videos/ramp_traverse_006.svg) |
| ramp_traverse | 20021 | true | — | 5.30 (n=1) | 4e200b6ddbb3 | [videos/ramp_traverse_007.svg](videos/ramp_traverse_007.svg) |
| ramp_traverse | 20022 | true | — | 5.26 (n=1) | d6f83f1c9235 | [videos/ramp_traverse_008.svg](videos/ramp_traverse_008.svg) |
| ramp_traverse | 20023 | true | — | 4.86 (n=1) | b8cbd58b7327 | [videos/ramp_traverse_009.svg](videos/ramp_traverse_009.svg) |
| ramp_traverse | 20025 | true | — | 5.32 (n=1) | f1f592c371c1 | [videos/ramp_traverse_011.svg](videos/ramp_traverse_011.svg) |
| ramp_traverse | 20024 | true | — | 6.38 (n=1) | 3db3e8701b6c | [videos/ramp_traverse_010.svg](videos/ramp_traverse_010.svg) |
| ramp_traverse | 20026 | true | — | 6.54 (n=1) | 8a41f6f86840 | [videos/ramp_traverse_012.svg](videos/ramp_traverse_012.svg) |
| ramp_traverse | 20027 | true | — | 6.76 (n=1) | ac3c5d88ba22 | [videos/ramp_traverse_013.svg](videos/ramp_traverse_013.svg) |
| ramp_traverse | 20028 | true | — | 5.20 (n=1) | da496550d3e4 | [videos/ramp_traverse_014.svg](videos/ramp_traverse_014.svg) |
| ramp_traverse | 20029 | true | — | 5.02 (n=1) | 353d00c4ff23 | [videos/ramp_traverse_015.svg](videos/ramp_traverse_015.svg) |
| ramp_traverse | 20030 | true | — | 6.64 (n=1) | a240a48eefc8 | [videos/ramp_traverse_016.svg](videos/ramp_traverse_016.svg) |
| ramp_traverse | 20031 | true | — | 5.96 (n=1) | 97f85151e63d | [videos/ramp_traverse_017.svg](videos/ramp_traverse_017.svg) |
| ramp_traverse | 20032 | true | — | 6.22 (n=1) | 8b5b44dc61fd | [videos/ramp_traverse_018.svg](videos/ramp_traverse_018.svg) |
| ramp_traverse | 20033 | true | — | 6.36 (n=1) | 4362a37797cd | [videos/ramp_traverse_019.svg](videos/ramp_traverse_019.svg) |
| ramp_traverse | 20034 | true | — | 5.32 (n=1) | 61225015872d | [videos/ramp_traverse_020.svg](videos/ramp_traverse_020.svg) |
| ramp_traverse | 20035 | true | — | 6.34 (n=1) | befac486b900 | [videos/ramp_traverse_021.svg](videos/ramp_traverse_021.svg) |
| ramp_traverse | 20036 | true | — | 5.84 (n=1) | d8f053024674 | [videos/ramp_traverse_022.svg](videos/ramp_traverse_022.svg) |
| ramp_traverse | 20038 | true | — | 5.42 (n=1) | 31722f715ea2 | [videos/ramp_traverse_024.svg](videos/ramp_traverse_024.svg) |
| ramp_traverse | 20037 | true | — | 7.22 (n=1) | ee1141bf2103 | [videos/ramp_traverse_023.svg](videos/ramp_traverse_023.svg) |
| ramp_traverse | 20040 | true | — | 7.66 (n=1) | a472f69f8518 | [videos/ramp_traverse_026.svg](videos/ramp_traverse_026.svg) |
| ramp_traverse | 20039 | true | — | 5.62 (n=1) | faf5121b23d3 | [videos/ramp_traverse_025.svg](videos/ramp_traverse_025.svg) |
| ramp_traverse | 20042 | true | — | 4.82 (n=1) | a6b2ff8e3938 | [videos/ramp_traverse_028.svg](videos/ramp_traverse_028.svg) |
| ramp_traverse | 20041 | true | — | 6.54 (n=1) | e4d873ab14c8 | [videos/ramp_traverse_027.svg](videos/ramp_traverse_027.svg) |
| ramp_traverse | 20043 | true | — | 4.90 (n=1) | b1e6fec8c14d | [videos/ramp_traverse_029.svg](videos/ramp_traverse_029.svg) |
| ramp_traverse | 20044 | true | — | 6.56 (n=1) | 5d1d1881ec2b | [videos/ramp_traverse_030.svg](videos/ramp_traverse_030.svg) |
| ramp_traverse | 20045 | true | — | 4.86 (n=1) | 640dde8c3edf | [videos/ramp_traverse_031.svg](videos/ramp_traverse_031.svg) |
| ramp_traverse | 20046 | true | — | 4.86 (n=1) | 1b80152e71ef | [videos/ramp_traverse_032.svg](videos/ramp_traverse_032.svg) |
| ramp_traverse | 20047 | true | — | 6.68 (n=1) | d2cb7047869a | [videos/ramp_traverse_033.svg](videos/ramp_traverse_033.svg) |
| ramp_traverse | 20049 | true | — | 6.06 (n=1) | 8a88e0eaacfb | [videos/ramp_traverse_035.svg](videos/ramp_traverse_035.svg) |
| ramp_traverse | 20050 | true | — | 5.12 (n=1) | 7fcaf7f10855 | [videos/ramp_traverse_036.svg](videos/ramp_traverse_036.svg) |
| ramp_traverse | 20051 | true | — | 5.40 (n=1) | c9fb47281dc2 | [videos/ramp_traverse_037.svg](videos/ramp_traverse_037.svg) |
| ramp_traverse | 20048 | true | — | 7.34 (n=1) | fb5e3ff9920d | [videos/ramp_traverse_034.svg](videos/ramp_traverse_034.svg) |
| ramp_traverse | 20053 | true | — | 6.20 (n=1) | 1db705c17332 | [videos/ramp_traverse_039.svg](videos/ramp_traverse_039.svg) |
| ramp_traverse | 20052 | true | — | 7.70 (n=1) | b9af1524c7f1 | [videos/ramp_traverse_038.svg](videos/ramp_traverse_038.svg) |
| step_field | 30021 | true | — | 4.80 (n=1) | 96eb00012136 | [videos/step_field_000.svg](videos/step_field_000.svg) |
| step_field | 30022 | false | fall | 3.88 (n=1) | bdf1f2ec6439 | [videos/step_field_001.svg](videos/step_field_001.svg) |
| step_field | 30024 | false | fall | 3.28 (n=1) | 6aaa78917cf1 | [videos/step_field_003.svg](videos/step_field_003.svg) |
| step_field | 30023 | true | — | 4.80 (n=1) | 5496299f1549 | [videos/step_field_002.svg](videos/step_field_002.svg) |
| step_field | 30025 | true | — | 4.90 (n=1) | 77e9bd1ad333 | [videos/step_field_004.svg](videos/step_field_004.svg) |
| step_field | 30026 | true | — | 4.66 (n=1) | bb263d815ebf | [videos/step_field_005.svg](videos/step_field_005.svg) |
| step_field | 30027 | true | — | 4.78 (n=1) | 7cc53f00ceef | [videos/step_field_006.svg](videos/step_field_006.svg) |
| step_field | 30028 | false | out_of_bounds | 3.82 (n=1) | ade365620327 | [videos/step_field_007.svg](videos/step_field_007.svg) |
| step_field | 30029 | false | fall | 3.18 (n=1) | db3d6e5ecafe | [videos/step_field_008.svg](videos/step_field_008.svg) |
| step_field | 30031 | true | — | 4.80 (n=1) | 39ec9f488e54 | [videos/step_field_010.svg](videos/step_field_010.svg) |
| step_field | 30032 | true | — | 4.98 (n=1) | 69630b4da657 | [videos/step_field_011.svg](videos/step_field_011.svg) |
| step_field | 30030 | true | — | 4.84 (n=1) | 834ca814459b | [videos/step_field_009.svg](videos/step_field_009.svg) |
| step_field | 30033 | true | — | 4.84 (n=1) | bd1cbcca8cf4 | [videos/step_field_012.svg](videos/step_field_012.svg) |
| step_field | 30034 | false | fall | 3.94 (n=1) | 24c80900012d | [videos/step_field_013.svg](videos/step_field_013.svg) |
| step_field | 30035 | true | — | 4.28 (n=1) | 213e3b0280c4 | [videos/step_field_014.svg](videos/step_field_014.svg) |
| step_field | 30037 | true | — | 4.68 (n=1) | f2e96be60131 | [videos/step_field_016.svg](videos/step_field_016.svg) |
| step_field | 30036 | true | — | 4.56 (n=1) | cbdef404f576 | [videos/step_field_015.svg](videos/step_field_015.svg) |
| step_field | 30038 | true | — | 4.70 (n=1) | 4a3c9a497edf | [videos/step_field_017.svg](videos/step_field_017.svg) |
| step_field | 30039 | true | — | 4.68 (n=1) | 95bcecbfb27a | [videos/step_field_018.svg](videos/step_field_018.svg) |
| step_field | 30041 | false | fall | 4.06 (n=1) | 6f4e2b1b8791 | [videos/step_field_020.svg](videos/step_field_020.svg) |
| step_field | 30040 | true | — | 5.04 (n=1) | f8ac431697d9 | [videos/step_field_019.svg](videos/step_field_019.svg) |
| step_field | 30042 | true | — | 4.68 (n=1) | 7af7673912a1 | [videos/step_field_021.svg](videos/step_field_021.svg) |
| step_field | 30043 | true | — | 4.86 (n=1) | 481b215d4593 | [videos/step_field_022.svg](videos/step_field_022.svg) |
| step_field | 30045 | true | — | 4.98 (n=1) | 7ed7954f378c | [videos/step_field_024.svg](videos/step_field_024.svg) |
| step_field | 30044 | false | fall | 3.88 (n=1) | df4954caddab | [videos/step_field_023.svg](videos/step_field_023.svg) |
| step_field | 30046 | true | — | 4.64 (n=1) | 988b0b4d01c5 | [videos/step_field_025.svg](videos/step_field_025.svg) |
| step_field | 30047 | true | — | 4.84 (n=1) | d9012054adc0 | [videos/step_field_026.svg](videos/step_field_026.svg) |
| step_field | 30049 | true | — | 4.58 (n=1) | a1b736b7177b | [videos/step_field_028.svg](videos/step_field_028.svg) |
| step_field | 30048 | false | fall | 4.42 (n=1) | 35f6bcf7bb23 | [videos/step_field_027.svg](videos/step_field_027.svg) |
| step_field | 30050 | true | — | 4.90 (n=1) | c26179d50f07 | [videos/step_field_029.svg](videos/step_field_029.svg) |
| step_field | 30051 | true | — | 4.68 (n=1) | 396e00d32f83 | [videos/step_field_030.svg](videos/step_field_030.svg) |
| step_field | 30053 | true | — | 4.62 (n=1) | e7a270b42fe9 | [videos/step_field_032.svg](videos/step_field_032.svg) |
| step_field | 30052 | true | — | 4.66 (n=1) | f15263cd43d3 | [videos/step_field_031.svg](videos/step_field_031.svg) |
| step_field | 30054 | true | — | 4.64 (n=1) | f6b232b56829 | [videos/step_field_033.svg](videos/step_field_033.svg) |
| step_field | 30055 | false | fall | 6.42 (n=1) | f48cf4242262 | [videos/step_field_034.svg](videos/step_field_034.svg) |
| step_field | 30056 | false | fall | 2.96 (n=1) | 68e6ac8d7222 | [videos/step_field_035.svg](videos/step_field_035.svg) |
| step_field | 30057 | false | fall | 3.76 (n=1) | 08c1493dc4ec | [videos/step_field_036.svg](videos/step_field_036.svg) |
| step_field | 30058 | true | — | 4.50 (n=1) | b76153f7e50d | [videos/step_field_037.svg](videos/step_field_037.svg) |
| step_field | 30059 | true | — | 4.68 (n=1) | 336bff475076 | [videos/step_field_038.svg](videos/step_field_038.svg) |
| step_field | 30060 | true | — | 4.80 (n=1) | 0b62b7063e3e | [videos/step_field_039.svg](videos/step_field_039.svg) |
| walk_push | 40029 | true | — | 4.66 (n=1) | b205bae39cd3 | [videos/walk_push_001.svg](videos/walk_push_001.svg) |
| walk_push | 40028 | true | — | 4.48 (n=1) | fd85846e1f60 | [videos/walk_push_000.svg](videos/walk_push_000.svg) |
| walk_push | 40030 | true | — | 4.64 (n=1) | 3bc77eabc8e8 | [videos/walk_push_002.svg](videos/walk_push_002.svg) |
| walk_push | 40031 | true | — | 4.60 (n=1) | 78840c36e55e | [videos/walk_push_003.svg](videos/walk_push_003.svg) |
| walk_push | 40032 | true | — | 4.42 (n=1) | c4d2001944e4 | [videos/walk_push_004.svg](videos/walk_push_004.svg) |
| walk_push | 40033 | true | — | 4.42 (n=1) | 6c67d6aba1ad | [videos/walk_push_005.svg](videos/walk_push_005.svg) |
| walk_push | 40034 | true | — | 4.38 (n=1) | d25b19b00539 | [videos/walk_push_006.svg](videos/walk_push_006.svg) |
| walk_push | 40035 | true | — | 4.64 (n=1) | 1f477d886941 | [videos/walk_push_007.svg](videos/walk_push_007.svg) |
| walk_push | 40036 | false | out_of_bounds | 3.96 (n=1) | 96f5211ae579 | [videos/walk_push_008.svg](videos/walk_push_008.svg) |
| walk_push | 40038 | true | — | 4.42 (n=1) | 615bbdc88e37 | [videos/walk_push_010.svg](videos/walk_push_010.svg) |
| walk_push | 40037 | true | — | 4.42 (n=1) | 66b41dc03b3a | [videos/walk_push_009.svg](videos/walk_push_009.svg) |
| walk_push | 40039 | false | fall | 3.46 (n=1) | 542a7a99ff4b | [videos/walk_push_011.svg](videos/walk_push_011.svg) |
| walk_push | 40040 | false | out_of_bounds | 4.22 (n=1) | 3e4998a5da62 | [videos/walk_push_012.svg](videos/walk_push_012.svg) |
| walk_push | 40041 | true | — | 4.36 (n=1) | eea24d340e16 | [videos/walk_push_013.svg](videos/walk_push_013.svg) |
| walk_push | 40043 | true | — | 4.42 (n=1) | 6a77584b4581 | [videos/walk_push_015.svg](videos/walk_push_015.svg) |
| walk_push | 40042 | true | — | 4.64 (n=1) | ff47b44138af | [videos/walk_push_014.svg](videos/walk_push_014.svg) |
| walk_push | 40044 | true | — | 4.40 (n=1) | e8c53f5f94ee | [videos/walk_push_016.svg](videos/walk_push_016.svg) |
| walk_push | 40045 | true | — | 4.42 (n=1) | 902a27b009d8 | [videos/walk_push_017.svg](videos/walk_push_017.svg) |
| walk_push | 40046 | true | — | 4.64 (n=1) | 476cd732b308 | [videos/walk_push_018.svg](videos/walk_push_018.svg) |
| walk_push | 40048 | true | — | 4.44 (n=1) | 29469a09b444 | [videos/walk_push_020.svg](videos/walk_push_020.svg) |
| walk_push | 40047 | true | — | 4.42 (n=1) | b36c76b59a98 | [videos/walk_push_019.svg](videos/walk_push_019.svg) |
| walk_push | 40049 | true | — | 4.54 (n=1) | fe3db8e2898f | [videos/walk_push_021.svg](videos/walk_push_021.svg) |
| walk_push | 40050 | true | — | 4.60 (n=1) | e64a67f0c170 | [videos/walk_push_022.svg](videos/walk_push_022.svg) |
| walk_push | 40051 | true | — | 4.72 (n=1) | 0feeee5a98e9 | [videos/walk_push_023.svg](videos/walk_push_023.svg) |
| walk_push | 40052 | true | — | 4.64 (n=1) | 43f4bb0aadbd | [videos/walk_push_024.svg](videos/walk_push_024.svg) |
| walk_push | 40053 | true | — | 4.54 (n=1) | 8481167f6b36 | [videos/walk_push_025.svg](videos/walk_push_025.svg) |
| walk_push | 40054 | true | — | 4.54 (n=1) | 7719bcb6cbb9 | [videos/walk_push_026.svg](videos/walk_push_026.svg) |
| walk_push | 40055 | false | out_of_bounds | 4.36 (n=1) | b0b98a934c8d | [videos/walk_push_027.svg](videos/walk_push_027.svg) |
| walk_push | 40056 | true | — | 4.40 (n=1) | 2645cebc996d | [videos/walk_push_028.svg](videos/walk_push_028.svg) |
| walk_push | 40057 | true | — | 4.44 (n=1) | fe971b102340 | [videos/walk_push_029.svg](videos/walk_push_029.svg) |
| walk_push | 40059 | true | — | 4.46 (n=1) | 2910ba6f3988 | [videos/walk_push_031.svg](videos/walk_push_031.svg) |
| walk_push | 40058 | true | — | 4.62 (n=1) | 3acfc8f191cd | [videos/walk_push_030.svg](videos/walk_push_030.svg) |
| walk_push | 40060 | true | — | 4.68 (n=1) | 3f607f3d26a1 | [videos/walk_push_032.svg](videos/walk_push_032.svg) |
| walk_push | 40061 | true | — | 4.08 (n=1) | 2af0c2f55fc3 | [videos/walk_push_033.svg](videos/walk_push_033.svg) |
| walk_push | 40062 | true | — | 4.50 (n=1) | 77cc83450cfc | [videos/walk_push_034.svg](videos/walk_push_034.svg) |
| walk_push | 40063 | true | — | 4.54 (n=1) | b789efe27933 | [videos/walk_push_035.svg](videos/walk_push_035.svg) |
| walk_push | 40065 | true | — | 4.56 (n=1) | d3b7c2d8dd66 | [videos/walk_push_037.svg](videos/walk_push_037.svg) |
| walk_push | 40064 | true | — | 4.56 (n=1) | 49387383259a | [videos/walk_push_036.svg](videos/walk_push_036.svg) |
| walk_push | 40066 | true | — | 4.34 (n=1) | 059862d6047e | [videos/walk_push_038.svg](videos/walk_push_038.svg) |
| walk_push | 40067 | true | — | 4.16 (n=1) | 6ffb12e60e9c | [videos/walk_push_039.svg](videos/walk_push_039.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --controller rl_walk_0.8 --trials 40 --workers 4 --out examples/g1_walk -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_walk-g1_walk-rl_walk_0.8-20261213-132758",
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
    "controller": "rl_walk_0.8",
    "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
    "controller_note": "Unitree pretrained RL walking policy, commanded vx=0.8 m/s",
    "adapter_kwargs": {
      "controller": "rl_walk_0.8",
      "capture_video": false,
      "video_dir": null,
      "fps": 25,
      "width": 480,
      "height": 270
    }
  },
  "robot": "unitree_g1 12-dof (unitree_rl_gym)",
  "controller": "rl_walk_0.8",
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
  "started_at": "2026-12-13T21:27:58+00:00",
  "ended_at": "2026-12-13T21:28:16+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_walk.yaml",
    "--adapter",
    "g1_walk",
    "--controller",
    "rl_walk_0.8",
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
    "wall_s": 17.659,
    "trials_per_s": 11.326
  }
}
```
</details>
