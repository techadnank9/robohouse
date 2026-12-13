# Humanoid benchmark — kinema_nist_g1_standin

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_g1_standin · Run: kinema_nist_g1_standin-kinema-rlkit_policy-20261213-153014 · Date: 2026-12-13T23:30:14+00:00

400/400 reproduced exactly (n=400)

## Overall score

34.8% [mean Wilson bounds 31.3%, 40.4%] (n=8 measured tasks; n=400 trials; n=8 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

34.8% [mean Wilson bounds 31.3%, 40.4%] (n=8 measured tasks; n=400 trials; n=8 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer_g1_strong | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.44 (0.38–0.44; n=50) | 0.00 (n=50) | workshop scene | provisional |
| drawer_g1_it100 | n=50 | 78.0% [64.8%, 87.2%] (n=50) | 1.00 (0.81–1.38; n=39) | 0.00 (n=50) | workshop scene | provisional |
| drawer_g1_it25 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | workshop scene | provisional |
| drawer_g1_zero | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | workshop scene | provisional |
| lever_latch_g1_strong | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.42 (0.42–0.44; n=50) | 0.00 (n=50) | workshop scene | provisional |
| lever_latch_g1_it100 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | workshop scene | provisional |
| lever_latch_g1_it25 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | workshop scene | provisional |
| lever_latch_g1_zero | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | workshop scene | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 261 (n=400 trials) |


## Failure gallery

261 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer_g1_strong | 0.273 (p99 max 3.282) | 6.363 | 164 vs 50.0 required | 3.3× | n=50 |
| drawer_g1_it100 | 0.166 (p99 max 1.318) | 5.867 | 173 vs 50.0 required | 3.5× | n=50 |
| drawer_g1_it25 | 0.137 (p99 max 0.525) | 5.346 | 187 vs 50.0 required | 3.7× | n=50 |
| drawer_g1_zero | 0.005 (p99 max 0.019) | 4.935 | 205 vs 50.0 required | 4.1× | n=50 |
| lever_latch_g1_strong | 0.350 (p99 max 4.814) | 7.194 | 139 vs 50.0 required | 2.8× | n=50 |
| lever_latch_g1_it100 | 0.163 (p99 max 0.685) | 5.732 | 176 vs 50.0 required | 3.5× | n=50 |
| lever_latch_g1_it25 | 0.149 (p99 max 0.572) | 5.374 | 184 vs 50.0 required | 3.7× | n=50 |
| lever_latch_g1_zero | 0.004 (p99 max 0.013) | 4.634 | 217 vs 50.0 required | 4.3× | n=50 |

Run throughput: 1.501 trials/s with 4 worker(s), 400 trials in 266.422 s.


<details><summary>Per-trial observations (n=400)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer_g1_strong | 42000127 | true | — | 0.38 (n=1) | 0e000b352ea4 | [videos/drawer_g1_strong_001.svg](videos/drawer_g1_strong_001.svg) |
| drawer_g1_strong | 42000126 | true | — | 0.38 (n=1) | 5623766f14f6 | [videos/drawer_g1_strong_000.svg](videos/drawer_g1_strong_000.svg) |
| drawer_g1_strong | 42000129 | true | — | 0.46 (n=1) | ce2c4b4c8e71 | [videos/drawer_g1_strong_003.svg](videos/drawer_g1_strong_003.svg) |
| drawer_g1_strong | 42000128 | true | — | 0.44 (n=1) | ed7add4988ba | [videos/drawer_g1_strong_002.svg](videos/drawer_g1_strong_002.svg) |
| drawer_g1_strong | 42000130 | true | — | 0.38 (n=1) | 86d9ba134ce2 | [videos/drawer_g1_strong_004.svg](videos/drawer_g1_strong_004.svg) |
| drawer_g1_strong | 42000131 | true | — | 0.56 (n=1) | 0ffa72660393 | [videos/drawer_g1_strong_005.svg](videos/drawer_g1_strong_005.svg) |
| drawer_g1_strong | 42000133 | true | — | 0.44 (n=1) | 8ff29291498e | [videos/drawer_g1_strong_007.svg](videos/drawer_g1_strong_007.svg) |
| drawer_g1_strong | 42000132 | true | — | 0.44 (n=1) | 252274db5780 | [videos/drawer_g1_strong_006.svg](videos/drawer_g1_strong_006.svg) |
| drawer_g1_strong | 42000134 | true | — | 0.44 (n=1) | 76e0ff5667f6 | [videos/drawer_g1_strong_008.svg](videos/drawer_g1_strong_008.svg) |
| drawer_g1_strong | 42000135 | true | — | 0.44 (n=1) | e38db124eb05 | [videos/drawer_g1_strong_009.svg](videos/drawer_g1_strong_009.svg) |
| drawer_g1_strong | 42000136 | true | — | 0.40 (n=1) | 47ded6e59320 | [videos/drawer_g1_strong_010.svg](videos/drawer_g1_strong_010.svg) |
| drawer_g1_strong | 42000138 | true | — | 0.46 (n=1) | 31932d8ca014 | [videos/drawer_g1_strong_012.svg](videos/drawer_g1_strong_012.svg) |
| drawer_g1_strong | 42000140 | true | — | 0.38 (n=1) | 2f106820d44e | [videos/drawer_g1_strong_014.svg](videos/drawer_g1_strong_014.svg) |
| drawer_g1_strong | 42000139 | true | — | 0.40 (n=1) | a61479fb32db | [videos/drawer_g1_strong_013.svg](videos/drawer_g1_strong_013.svg) |
| drawer_g1_strong | 42000142 | true | — | 0.44 (n=1) | ecaf6f3fa7ff | [videos/drawer_g1_strong_016.svg](videos/drawer_g1_strong_016.svg) |
| drawer_g1_strong | 42000141 | true | — | 0.40 (n=1) | f3c084ad5199 | [videos/drawer_g1_strong_015.svg](videos/drawer_g1_strong_015.svg) |
| drawer_g1_strong | 42000144 | true | — | 0.38 (n=1) | 10d7ff893a6e | [videos/drawer_g1_strong_018.svg](videos/drawer_g1_strong_018.svg) |
| drawer_g1_strong | 42000146 | true | — | 0.40 (n=1) | 3bed4ef801d2 | [videos/drawer_g1_strong_020.svg](videos/drawer_g1_strong_020.svg) |
| drawer_g1_strong | 42000147 | true | — | 0.36 (n=1) | abd3b1696aa7 | [videos/drawer_g1_strong_021.svg](videos/drawer_g1_strong_021.svg) |
| drawer_g1_strong | 42000143 | true | — | 0.38 (n=1) | 63aafbd09814 | [videos/drawer_g1_strong_017.svg](videos/drawer_g1_strong_017.svg) |
| drawer_g1_strong | 42000145 | true | — | 0.44 (n=1) | 8a3354416ab7 | [videos/drawer_g1_strong_019.svg](videos/drawer_g1_strong_019.svg) |
| drawer_g1_strong | 42000148 | true | — | 0.42 (n=1) | 40a8f8f5b69d | [videos/drawer_g1_strong_022.svg](videos/drawer_g1_strong_022.svg) |
| drawer_g1_strong | 42000151 | true | — | 0.42 (n=1) | 1b5f4a3eb102 | [videos/drawer_g1_strong_025.svg](videos/drawer_g1_strong_025.svg) |
| drawer_g1_strong | 42000152 | true | — | 0.46 (n=1) | 6de9b7e8c769 | [videos/drawer_g1_strong_026.svg](videos/drawer_g1_strong_026.svg) |
| drawer_g1_strong | 42000153 | true | — | 0.44 (n=1) | 8e8a82f78d37 | [videos/drawer_g1_strong_027.svg](videos/drawer_g1_strong_027.svg) |
| drawer_g1_strong | 42000154 | true | — | 0.38 (n=1) | 43b488b7ed13 | [videos/drawer_g1_strong_028.svg](videos/drawer_g1_strong_028.svg) |
| drawer_g1_strong | 42000155 | true | — | 0.36 (n=1) | d6b82e052e6d | [videos/drawer_g1_strong_029.svg](videos/drawer_g1_strong_029.svg) |
| drawer_g1_strong | 42000156 | true | — | 0.44 (n=1) | 25c83c467a80 | [videos/drawer_g1_strong_030.svg](videos/drawer_g1_strong_030.svg) |
| drawer_g1_strong | 42000137 | true | — | 0.44 (n=1) | e95e8f90a38c | [videos/drawer_g1_strong_011.svg](videos/drawer_g1_strong_011.svg) |
| drawer_g1_strong | 42000157 | true | — | 0.44 (n=1) | aea2bc8e37d0 | [videos/drawer_g1_strong_031.svg](videos/drawer_g1_strong_031.svg) |
| drawer_g1_strong | 42000159 | true | — | 0.40 (n=1) | a66d2faa0cb1 | [videos/drawer_g1_strong_033.svg](videos/drawer_g1_strong_033.svg) |
| drawer_g1_strong | 42000160 | true | — | 0.44 (n=1) | 711d28486019 | [videos/drawer_g1_strong_034.svg](videos/drawer_g1_strong_034.svg) |
| drawer_g1_strong | 42000161 | true | — | 0.44 (n=1) | 5acf4b9086ab | [videos/drawer_g1_strong_035.svg](videos/drawer_g1_strong_035.svg) |
| drawer_g1_strong | 42000162 | true | — | 0.42 (n=1) | abaf2a5da324 | [videos/drawer_g1_strong_036.svg](videos/drawer_g1_strong_036.svg) |
| drawer_g1_strong | 42000163 | true | — | 0.36 (n=1) | 0f89c774b0bd | [videos/drawer_g1_strong_037.svg](videos/drawer_g1_strong_037.svg) |
| drawer_g1_strong | 42000149 | true | — | 0.42 (n=1) | 8a5e675a3f15 | [videos/drawer_g1_strong_023.svg](videos/drawer_g1_strong_023.svg) |
| drawer_g1_strong | 42000150 | true | — | 0.46 (n=1) | 8621f593844f | [videos/drawer_g1_strong_024.svg](videos/drawer_g1_strong_024.svg) |
| drawer_g1_strong | 42000164 | true | — | 0.48 (n=1) | d05fcb662f08 | [videos/drawer_g1_strong_038.svg](videos/drawer_g1_strong_038.svg) |
| drawer_g1_strong | 42000158 | true | — | 0.38 (n=1) | eea009d0d3ac | [videos/drawer_g1_strong_032.svg](videos/drawer_g1_strong_032.svg) |
| drawer_g1_strong | 42000165 | true | — | 0.44 (n=1) | 96011d34d61e | [videos/drawer_g1_strong_039.svg](videos/drawer_g1_strong_039.svg) |
| drawer_g1_strong | 42000167 | true | — | 0.38 (n=1) | 1dad70e5af92 | [videos/drawer_g1_strong_041.svg](videos/drawer_g1_strong_041.svg) |
| drawer_g1_strong | 42000166 | true | — | 0.38 (n=1) | 61d1d05e2b29 | [videos/drawer_g1_strong_040.svg](videos/drawer_g1_strong_040.svg) |
| drawer_g1_strong | 42000168 | true | — | 0.38 (n=1) | dc6b8ec84127 | [videos/drawer_g1_strong_042.svg](videos/drawer_g1_strong_042.svg) |
| drawer_g1_strong | 42000169 | true | — | 0.38 (n=1) | 9887302de71a | [videos/drawer_g1_strong_043.svg](videos/drawer_g1_strong_043.svg) |
| drawer_g1_strong | 42000170 | true | — | 0.44 (n=1) | 7b224f80eb41 | [videos/drawer_g1_strong_044.svg](videos/drawer_g1_strong_044.svg) |
| drawer_g1_strong | 42000174 | true | — | 0.44 (n=1) | cd9b5a63196f | [videos/drawer_g1_strong_048.svg](videos/drawer_g1_strong_048.svg) |
| drawer_g1_strong | 42000173 | true | — | 0.46 (n=1) | 14bd7221e714 | [videos/drawer_g1_strong_047.svg](videos/drawer_g1_strong_047.svg) |
| drawer_g1_strong | 42000171 | true | — | 0.44 (n=1) | f6788806accb | [videos/drawer_g1_strong_045.svg](videos/drawer_g1_strong_045.svg) |
| drawer_g1_strong | 42000175 | true | — | 0.44 (n=1) | 998b9505ed68 | [videos/drawer_g1_strong_049.svg](videos/drawer_g1_strong_049.svg) |
| drawer_g1_it100 | 42010133 | true | — | 0.58 (n=1) | 0f69694ef86e | [videos/drawer_g1_it100_000.svg](videos/drawer_g1_it100_000.svg) |
| drawer_g1_it100 | 42010134 | true | — | 0.86 (n=1) | 78d183618fbb | [videos/drawer_g1_it100_001.svg](videos/drawer_g1_it100_001.svg) |
| drawer_g1_strong | 42000172 | true | — | 0.44 (n=1) | e80e40904b8f | [videos/drawer_g1_strong_046.svg](videos/drawer_g1_strong_046.svg) |
| drawer_g1_it100 | 42010137 | true | — | 0.66 (n=1) | 717f4b74e416 | [videos/drawer_g1_it100_004.svg](videos/drawer_g1_it100_004.svg) |
| drawer_g1_it100 | 42010135 | true | — | 0.82 (n=1) | 058df58639e4 | [videos/drawer_g1_it100_002.svg](videos/drawer_g1_it100_002.svg) |
| drawer_g1_it100 | 42010139 | true | — | 0.92 (n=1) | 7977b0d3c67b | [videos/drawer_g1_it100_006.svg](videos/drawer_g1_it100_006.svg) |
| drawer_g1_it100 | 42010140 | true | — | 0.86 (n=1) | bae66c78d542 | [videos/drawer_g1_it100_007.svg](videos/drawer_g1_it100_007.svg) |
| drawer_g1_it100 | 42010142 | true | — | 0.62 (n=1) | 2a101e4fd6a9 | [videos/drawer_g1_it100_009.svg](videos/drawer_g1_it100_009.svg) |
| drawer_g1_it100 | 42010136 | false | timeout | 6.00 (n=1) | 6e8b584aa6aa | [videos/drawer_g1_it100_003.svg](videos/drawer_g1_it100_003.svg) |
| drawer_g1_it100 | 42010138 | true | — | 1.66 (n=1) | e0ab594c9d7f | [videos/drawer_g1_it100_005.svg](videos/drawer_g1_it100_005.svg) |
| drawer_g1_it100 | 42010141 | false | timeout | 6.00 (n=1) | 874c6dffada9 | [videos/drawer_g1_it100_008.svg](videos/drawer_g1_it100_008.svg) |
| drawer_g1_it100 | 42010145 | true | — | 1.18 (n=1) | 2365fc361108 | [videos/drawer_g1_it100_012.svg](videos/drawer_g1_it100_012.svg) |
| drawer_g1_it100 | 42010143 | false | timeout | 6.00 (n=1) | b48e1e14b301 | [videos/drawer_g1_it100_010.svg](videos/drawer_g1_it100_010.svg) |
| drawer_g1_it100 | 42010147 | true | — | 1.62 (n=1) | e0d2d8927dd0 | [videos/drawer_g1_it100_014.svg](videos/drawer_g1_it100_014.svg) |
| drawer_g1_it100 | 42010144 | true | — | 1.58 (n=1) | ba2017c15873 | [videos/drawer_g1_it100_011.svg](videos/drawer_g1_it100_011.svg) |
| drawer_g1_it100 | 42010146 | true | — | 1.88 (n=1) | bea856cacd46 | [videos/drawer_g1_it100_013.svg](videos/drawer_g1_it100_013.svg) |
| drawer_g1_it100 | 42010149 | true | — | 0.72 (n=1) | 40afdc63de13 | [videos/drawer_g1_it100_016.svg](videos/drawer_g1_it100_016.svg) |
| drawer_g1_it100 | 42010148 | true | — | 3.34 (n=1) | 18e589971474 | [videos/drawer_g1_it100_015.svg](videos/drawer_g1_it100_015.svg) |
| drawer_g1_it100 | 42010152 | true | — | 0.68 (n=1) | a8856b146331 | [videos/drawer_g1_it100_019.svg](videos/drawer_g1_it100_019.svg) |
| drawer_g1_it100 | 42010153 | true | — | 0.98 (n=1) | 955235b475c4 | [videos/drawer_g1_it100_020.svg](videos/drawer_g1_it100_020.svg) |
| drawer_g1_it100 | 42010154 | true | — | 2.48 (n=1) | 81511c7712e1 | [videos/drawer_g1_it100_021.svg](videos/drawer_g1_it100_021.svg) |
| drawer_g1_it100 | 42010155 | true | — | 0.70 (n=1) | c77effb09c67 | [videos/drawer_g1_it100_022.svg](videos/drawer_g1_it100_022.svg) |
| drawer_g1_it100 | 42010150 | false | timeout | 6.00 (n=1) | 1eaaa950ca54 | [videos/drawer_g1_it100_017.svg](videos/drawer_g1_it100_017.svg) |
| drawer_g1_it100 | 42010151 | false | timeout | 6.00 (n=1) | 3e5e5966085f | [videos/drawer_g1_it100_018.svg](videos/drawer_g1_it100_018.svg) |
| drawer_g1_it100 | 42010156 | true | — | 0.80 (n=1) | be2e9add178b | [videos/drawer_g1_it100_023.svg](videos/drawer_g1_it100_023.svg) |
| drawer_g1_it100 | 42010157 | true | — | 0.94 (n=1) | 7413b9fb19af | [videos/drawer_g1_it100_024.svg](videos/drawer_g1_it100_024.svg) |
| drawer_g1_it100 | 42010161 | true | — | 0.86 (n=1) | 3db0b23cdf24 | [videos/drawer_g1_it100_028.svg](videos/drawer_g1_it100_028.svg) |
| drawer_g1_it100 | 42010159 | true | — | 1.00 (n=1) | 10f813c7fc98 | [videos/drawer_g1_it100_026.svg](videos/drawer_g1_it100_026.svg) |
| drawer_g1_it100 | 42010162 | true | — | 1.32 (n=1) | 080fffce3758 | [videos/drawer_g1_it100_029.svg](videos/drawer_g1_it100_029.svg) |
| drawer_g1_it100 | 42010158 | true | — | 2.80 (n=1) | 358287ff49e2 | [videos/drawer_g1_it100_025.svg](videos/drawer_g1_it100_025.svg) |
| drawer_g1_it100 | 42010163 | true | — | 0.66 (n=1) | 3ac2fd771715 | [videos/drawer_g1_it100_030.svg](videos/drawer_g1_it100_030.svg) |
| drawer_g1_it100 | 42010160 | false | timeout | 6.00 (n=1) | a7aa2a9e4a6c | [videos/drawer_g1_it100_027.svg](videos/drawer_g1_it100_027.svg) |
| drawer_g1_it100 | 42010166 | true | — | 1.16 (n=1) | cfbdeaa4166a | [videos/drawer_g1_it100_033.svg](videos/drawer_g1_it100_033.svg) |
| drawer_g1_it100 | 42010164 | false | timeout | 6.00 (n=1) | d940ef5edd24 | [videos/drawer_g1_it100_031.svg](videos/drawer_g1_it100_031.svg) |
| drawer_g1_it100 | 42010168 | true | — | 2.40 (n=1) | ef93e8d955d4 | [videos/drawer_g1_it100_035.svg](videos/drawer_g1_it100_035.svg) |
| drawer_g1_it100 | 42010167 | true | — | 0.64 (n=1) | deeba37858c5 | [videos/drawer_g1_it100_034.svg](videos/drawer_g1_it100_034.svg) |
| drawer_g1_it100 | 42010165 | false | timeout | 6.00 (n=1) | 9cd5c70bcfee | [videos/drawer_g1_it100_032.svg](videos/drawer_g1_it100_032.svg) |
| drawer_g1_it100 | 42010170 | true | — | 1.24 (n=1) | 9cef9f38b599 | [videos/drawer_g1_it100_037.svg](videos/drawer_g1_it100_037.svg) |
| drawer_g1_it100 | 42010172 | true | — | 0.98 (n=1) | c5af31e50eb5 | [videos/drawer_g1_it100_039.svg](videos/drawer_g1_it100_039.svg) |
| drawer_g1_it100 | 42010169 | true | — | 1.08 (n=1) | f5ada45c3f3d | [videos/drawer_g1_it100_036.svg](videos/drawer_g1_it100_036.svg) |
| drawer_g1_it100 | 42010171 | false | timeout | 6.00 (n=1) | 0b51ea2893be | [videos/drawer_g1_it100_038.svg](videos/drawer_g1_it100_038.svg) |
| drawer_g1_it100 | 42010174 | true | — | 0.72 (n=1) | 49d416691388 | [videos/drawer_g1_it100_041.svg](videos/drawer_g1_it100_041.svg) |
| drawer_g1_it100 | 42010173 | false | timeout | 6.00 (n=1) | 26b567a88188 | [videos/drawer_g1_it100_040.svg](videos/drawer_g1_it100_040.svg) |
| drawer_g1_it100 | 42010176 | true | — | 1.30 (n=1) | ab17dc2d1887 | [videos/drawer_g1_it100_043.svg](videos/drawer_g1_it100_043.svg) |
| drawer_g1_it100 | 42010175 | true | — | 1.20 (n=1) | 88708f0a6353 | [videos/drawer_g1_it100_042.svg](videos/drawer_g1_it100_042.svg) |
| drawer_g1_it100 | 42010177 | false | timeout | 6.00 (n=1) | 5637eba6d216 | [videos/drawer_g1_it100_044.svg](videos/drawer_g1_it100_044.svg) |
| drawer_g1_it100 | 42010179 | true | — | 1.06 (n=1) | 78d0de842a28 | [videos/drawer_g1_it100_046.svg](videos/drawer_g1_it100_046.svg) |
| drawer_g1_it100 | 42010180 | true | — | 1.32 (n=1) | 990bb33553a4 | [videos/drawer_g1_it100_047.svg](videos/drawer_g1_it100_047.svg) |
| drawer_g1_it100 | 42010178 | true | — | 2.64 (n=1) | 0894fa1c849b | [videos/drawer_g1_it100_045.svg](videos/drawer_g1_it100_045.svg) |
| drawer_g1_it100 | 42010181 | true | — | 1.44 (n=1) | c329332a2cbe | [videos/drawer_g1_it100_048.svg](videos/drawer_g1_it100_048.svg) |
| drawer_g1_it100 | 42010182 | true | — | 0.98 (n=1) | ef422c3a8d42 | [videos/drawer_g1_it100_049.svg](videos/drawer_g1_it100_049.svg) |
| drawer_g1_it25 | 42020140 | false | timeout | 6.00 (n=1) | c4bcf5c87e07 | [videos/drawer_g1_it25_000.svg](videos/drawer_g1_it25_000.svg) |
| drawer_g1_it25 | 42020142 | false | timeout | 6.00 (n=1) | 0034502b7d9d | [videos/drawer_g1_it25_002.svg](videos/drawer_g1_it25_002.svg) |
| drawer_g1_it25 | 42020141 | false | timeout | 6.00 (n=1) | 5904f00f6956 | [videos/drawer_g1_it25_001.svg](videos/drawer_g1_it25_001.svg) |
| drawer_g1_it25 | 42020143 | false | timeout | 6.00 (n=1) | 38dc49151d27 | [videos/drawer_g1_it25_003.svg](videos/drawer_g1_it25_003.svg) |
| drawer_g1_it25 | 42020144 | false | timeout | 6.00 (n=1) | d0f636479ccb | [videos/drawer_g1_it25_004.svg](videos/drawer_g1_it25_004.svg) |
| drawer_g1_it25 | 42020145 | false | timeout | 6.00 (n=1) | 45191a49dc5c | [videos/drawer_g1_it25_005.svg](videos/drawer_g1_it25_005.svg) |
| drawer_g1_it25 | 42020146 | false | timeout | 6.00 (n=1) | 7af8bbf1769a | [videos/drawer_g1_it25_006.svg](videos/drawer_g1_it25_006.svg) |
| drawer_g1_it25 | 42020147 | false | timeout | 6.00 (n=1) | 90c22f1ab651 | [videos/drawer_g1_it25_007.svg](videos/drawer_g1_it25_007.svg) |
| drawer_g1_it25 | 42020148 | false | timeout | 6.00 (n=1) | 3f079360a463 | [videos/drawer_g1_it25_008.svg](videos/drawer_g1_it25_008.svg) |
| drawer_g1_it25 | 42020149 | false | timeout | 6.00 (n=1) | 22bf892d654c | [videos/drawer_g1_it25_009.svg](videos/drawer_g1_it25_009.svg) |
| drawer_g1_it25 | 42020150 | false | timeout | 6.00 (n=1) | 095cfbbc0104 | [videos/drawer_g1_it25_010.svg](videos/drawer_g1_it25_010.svg) |
| drawer_g1_it25 | 42020151 | false | timeout | 6.00 (n=1) | 41867a1f7799 | [videos/drawer_g1_it25_011.svg](videos/drawer_g1_it25_011.svg) |
| drawer_g1_it25 | 42020152 | false | timeout | 6.00 (n=1) | 744dcf7e0b35 | [videos/drawer_g1_it25_012.svg](videos/drawer_g1_it25_012.svg) |
| drawer_g1_it25 | 42020154 | false | timeout | 6.00 (n=1) | 8bab207cdd61 | [videos/drawer_g1_it25_014.svg](videos/drawer_g1_it25_014.svg) |
| drawer_g1_it25 | 42020153 | false | timeout | 6.00 (n=1) | 3900c73841f4 | [videos/drawer_g1_it25_013.svg](videos/drawer_g1_it25_013.svg) |
| drawer_g1_it25 | 42020155 | false | timeout | 6.00 (n=1) | 33925c228047 | [videos/drawer_g1_it25_015.svg](videos/drawer_g1_it25_015.svg) |
| drawer_g1_it25 | 42020156 | false | timeout | 6.00 (n=1) | 59441b253f65 | [videos/drawer_g1_it25_016.svg](videos/drawer_g1_it25_016.svg) |
| drawer_g1_it25 | 42020157 | false | timeout | 6.00 (n=1) | 3f59ead4e5b3 | [videos/drawer_g1_it25_017.svg](videos/drawer_g1_it25_017.svg) |
| drawer_g1_it25 | 42020158 | false | timeout | 6.00 (n=1) | 00a074bcd046 | [videos/drawer_g1_it25_018.svg](videos/drawer_g1_it25_018.svg) |
| drawer_g1_it25 | 42020160 | false | timeout | 6.00 (n=1) | 9a91da95d6c2 | [videos/drawer_g1_it25_020.svg](videos/drawer_g1_it25_020.svg) |
| drawer_g1_it25 | 42020159 | false | timeout | 6.00 (n=1) | 40daa92cb05c | [videos/drawer_g1_it25_019.svg](videos/drawer_g1_it25_019.svg) |
| drawer_g1_it25 | 42020161 | false | timeout | 6.00 (n=1) | 2f7071fb5a4b | [videos/drawer_g1_it25_021.svg](videos/drawer_g1_it25_021.svg) |
| drawer_g1_it25 | 42020162 | false | timeout | 6.00 (n=1) | d51eba98e3b6 | [videos/drawer_g1_it25_022.svg](videos/drawer_g1_it25_022.svg) |
| drawer_g1_it25 | 42020163 | false | timeout | 6.00 (n=1) | 5287b41bc03f | [videos/drawer_g1_it25_023.svg](videos/drawer_g1_it25_023.svg) |
| drawer_g1_it25 | 42020164 | false | timeout | 6.00 (n=1) | 7da23a29d208 | [videos/drawer_g1_it25_024.svg](videos/drawer_g1_it25_024.svg) |
| drawer_g1_it25 | 42020166 | false | timeout | 6.00 (n=1) | 5305b01dbaf6 | [videos/drawer_g1_it25_026.svg](videos/drawer_g1_it25_026.svg) |
| drawer_g1_it25 | 42020165 | false | timeout | 6.00 (n=1) | d52ec21df7aa | [videos/drawer_g1_it25_025.svg](videos/drawer_g1_it25_025.svg) |
| drawer_g1_it25 | 42020167 | false | timeout | 6.00 (n=1) | b49e41193765 | [videos/drawer_g1_it25_027.svg](videos/drawer_g1_it25_027.svg) |
| drawer_g1_it25 | 42020168 | false | timeout | 6.00 (n=1) | acf720a77c97 | [videos/drawer_g1_it25_028.svg](videos/drawer_g1_it25_028.svg) |
| drawer_g1_it25 | 42020169 | false | timeout | 6.00 (n=1) | dfe2dd624b58 | [videos/drawer_g1_it25_029.svg](videos/drawer_g1_it25_029.svg) |
| drawer_g1_it25 | 42020170 | false | timeout | 6.00 (n=1) | cfb2698ac2f2 | [videos/drawer_g1_it25_030.svg](videos/drawer_g1_it25_030.svg) |
| drawer_g1_it25 | 42020171 | false | timeout | 6.00 (n=1) | 4cd4cb16df16 | [videos/drawer_g1_it25_031.svg](videos/drawer_g1_it25_031.svg) |
| drawer_g1_it25 | 42020172 | false | timeout | 6.00 (n=1) | 9e9abd2207d4 | [videos/drawer_g1_it25_032.svg](videos/drawer_g1_it25_032.svg) |
| drawer_g1_it25 | 42020173 | false | timeout | 6.00 (n=1) | 4d3701b8945d | [videos/drawer_g1_it25_033.svg](videos/drawer_g1_it25_033.svg) |
| drawer_g1_it25 | 42020174 | false | timeout | 6.00 (n=1) | b012ea3a949a | [videos/drawer_g1_it25_034.svg](videos/drawer_g1_it25_034.svg) |
| drawer_g1_it25 | 42020175 | false | timeout | 6.00 (n=1) | 3f9dde496e96 | [videos/drawer_g1_it25_035.svg](videos/drawer_g1_it25_035.svg) |
| drawer_g1_it25 | 42020176 | false | timeout | 6.00 (n=1) | 2b6147333c8a | [videos/drawer_g1_it25_036.svg](videos/drawer_g1_it25_036.svg) |
| drawer_g1_it25 | 42020177 | false | timeout | 6.00 (n=1) | b7e642e5c18b | [videos/drawer_g1_it25_037.svg](videos/drawer_g1_it25_037.svg) |
| drawer_g1_it25 | 42020178 | false | timeout | 6.00 (n=1) | 1dc0ed10857d | [videos/drawer_g1_it25_038.svg](videos/drawer_g1_it25_038.svg) |
| drawer_g1_it25 | 42020179 | false | timeout | 6.00 (n=1) | ad008c804d82 | [videos/drawer_g1_it25_039.svg](videos/drawer_g1_it25_039.svg) |
| drawer_g1_it25 | 42020180 | false | timeout | 6.00 (n=1) | 7eb864c33f0c | [videos/drawer_g1_it25_040.svg](videos/drawer_g1_it25_040.svg) |
| drawer_g1_it25 | 42020183 | false | timeout | 6.00 (n=1) | 9f436f16eb8d | [videos/drawer_g1_it25_043.svg](videos/drawer_g1_it25_043.svg) |
| drawer_g1_it25 | 42020184 | false | timeout | 6.00 (n=1) | 706d8ecb9ff8 | [videos/drawer_g1_it25_044.svg](videos/drawer_g1_it25_044.svg) |
| drawer_g1_it25 | 42020182 | false | timeout | 6.00 (n=1) | 23ee16ec13f5 | [videos/drawer_g1_it25_042.svg](videos/drawer_g1_it25_042.svg) |
| drawer_g1_it25 | 42020181 | false | timeout | 6.00 (n=1) | e419dd99f30f | [videos/drawer_g1_it25_041.svg](videos/drawer_g1_it25_041.svg) |
| drawer_g1_it25 | 42020185 | false | timeout | 6.00 (n=1) | ee1929c1eb26 | [videos/drawer_g1_it25_045.svg](videos/drawer_g1_it25_045.svg) |
| drawer_g1_it25 | 42020186 | false | timeout | 6.00 (n=1) | c525b3a35524 | [videos/drawer_g1_it25_046.svg](videos/drawer_g1_it25_046.svg) |
| drawer_g1_it25 | 42020187 | false | timeout | 6.00 (n=1) | da8e84d00a79 | [videos/drawer_g1_it25_047.svg](videos/drawer_g1_it25_047.svg) |
| drawer_g1_it25 | 42020188 | false | timeout | 6.00 (n=1) | 095ffd001bc6 | [videos/drawer_g1_it25_048.svg](videos/drawer_g1_it25_048.svg) |
| drawer_g1_it25 | 42020189 | false | timeout | 6.00 (n=1) | 90fc23ee4630 | [videos/drawer_g1_it25_049.svg](videos/drawer_g1_it25_049.svg) |
| drawer_g1_zero | 42030147 | false | timeout | 6.00 (n=1) | f7febb0bea06 | [videos/drawer_g1_zero_000.svg](videos/drawer_g1_zero_000.svg) |
| drawer_g1_zero | 42030148 | false | timeout | 6.00 (n=1) | bd0654a95e43 | [videos/drawer_g1_zero_001.svg](videos/drawer_g1_zero_001.svg) |
| drawer_g1_zero | 42030149 | false | timeout | 6.00 (n=1) | 974af4e2bc9f | [videos/drawer_g1_zero_002.svg](videos/drawer_g1_zero_002.svg) |
| drawer_g1_zero | 42030150 | false | timeout | 6.00 (n=1) | 4c719f79526c | [videos/drawer_g1_zero_003.svg](videos/drawer_g1_zero_003.svg) |
| drawer_g1_zero | 42030151 | false | timeout | 6.00 (n=1) | 13085b429584 | [videos/drawer_g1_zero_004.svg](videos/drawer_g1_zero_004.svg) |
| drawer_g1_zero | 42030152 | false | timeout | 6.00 (n=1) | fb41ed054c9f | [videos/drawer_g1_zero_005.svg](videos/drawer_g1_zero_005.svg) |
| drawer_g1_zero | 42030153 | false | timeout | 6.00 (n=1) | 91527666a0dd | [videos/drawer_g1_zero_006.svg](videos/drawer_g1_zero_006.svg) |
| drawer_g1_zero | 42030154 | false | timeout | 6.00 (n=1) | 3f6f46f27bc1 | [videos/drawer_g1_zero_007.svg](videos/drawer_g1_zero_007.svg) |
| drawer_g1_zero | 42030155 | false | timeout | 6.00 (n=1) | c5dfad025d9c | [videos/drawer_g1_zero_008.svg](videos/drawer_g1_zero_008.svg) |
| drawer_g1_zero | 42030156 | false | timeout | 6.00 (n=1) | d92ece1db8bc | [videos/drawer_g1_zero_009.svg](videos/drawer_g1_zero_009.svg) |
| drawer_g1_zero | 42030157 | false | timeout | 6.00 (n=1) | 8cbd0c0f7ec7 | [videos/drawer_g1_zero_010.svg](videos/drawer_g1_zero_010.svg) |
| drawer_g1_zero | 42030158 | false | timeout | 6.00 (n=1) | d0d850023977 | [videos/drawer_g1_zero_011.svg](videos/drawer_g1_zero_011.svg) |
| drawer_g1_zero | 42030159 | false | timeout | 6.00 (n=1) | fc4ab09a4092 | [videos/drawer_g1_zero_012.svg](videos/drawer_g1_zero_012.svg) |
| drawer_g1_zero | 42030160 | false | timeout | 6.00 (n=1) | 40920fbb045f | [videos/drawer_g1_zero_013.svg](videos/drawer_g1_zero_013.svg) |
| drawer_g1_zero | 42030161 | false | timeout | 6.00 (n=1) | 75a294b4aed2 | [videos/drawer_g1_zero_014.svg](videos/drawer_g1_zero_014.svg) |
| drawer_g1_zero | 42030162 | false | timeout | 6.00 (n=1) | abd14615d560 | [videos/drawer_g1_zero_015.svg](videos/drawer_g1_zero_015.svg) |
| drawer_g1_zero | 42030163 | false | timeout | 6.00 (n=1) | c5dfad025d9c | [videos/drawer_g1_zero_016.svg](videos/drawer_g1_zero_016.svg) |
| drawer_g1_zero | 42030164 | false | timeout | 6.00 (n=1) | bfda7ff132bd | [videos/drawer_g1_zero_017.svg](videos/drawer_g1_zero_017.svg) |
| drawer_g1_zero | 42030165 | false | timeout | 6.00 (n=1) | 6aa7147a207b | [videos/drawer_g1_zero_018.svg](videos/drawer_g1_zero_018.svg) |
| drawer_g1_zero | 42030166 | false | timeout | 6.00 (n=1) | 26a4f5573090 | [videos/drawer_g1_zero_019.svg](videos/drawer_g1_zero_019.svg) |
| drawer_g1_zero | 42030167 | false | timeout | 6.00 (n=1) | 4f0c9e89e022 | [videos/drawer_g1_zero_020.svg](videos/drawer_g1_zero_020.svg) |
| drawer_g1_zero | 42030168 | false | timeout | 6.00 (n=1) | d0d850023977 | [videos/drawer_g1_zero_021.svg](videos/drawer_g1_zero_021.svg) |
| drawer_g1_zero | 42030169 | false | timeout | 6.00 (n=1) | c5dfad025d9c | [videos/drawer_g1_zero_022.svg](videos/drawer_g1_zero_022.svg) |
| drawer_g1_zero | 42030170 | false | timeout | 6.00 (n=1) | 974af4e2bc9f | [videos/drawer_g1_zero_023.svg](videos/drawer_g1_zero_023.svg) |
| drawer_g1_zero | 42030171 | false | timeout | 6.00 (n=1) | 78fc50b751af | [videos/drawer_g1_zero_024.svg](videos/drawer_g1_zero_024.svg) |
| drawer_g1_zero | 42030173 | false | timeout | 6.00 (n=1) | 0cffc5f35fb5 | [videos/drawer_g1_zero_026.svg](videos/drawer_g1_zero_026.svg) |
| drawer_g1_zero | 42030172 | false | timeout | 6.00 (n=1) | 35d5000395aa | [videos/drawer_g1_zero_025.svg](videos/drawer_g1_zero_025.svg) |
| drawer_g1_zero | 42030175 | false | timeout | 6.00 (n=1) | 48b74a27fa57 | [videos/drawer_g1_zero_028.svg](videos/drawer_g1_zero_028.svg) |
| drawer_g1_zero | 42030174 | false | timeout | 6.00 (n=1) | 37ce7cc4fbdf | [videos/drawer_g1_zero_027.svg](videos/drawer_g1_zero_027.svg) |
| drawer_g1_zero | 42030176 | false | timeout | 6.00 (n=1) | cb28843463f6 | [videos/drawer_g1_zero_029.svg](videos/drawer_g1_zero_029.svg) |
| drawer_g1_zero | 42030177 | false | timeout | 6.00 (n=1) | 99af03496bfe | [videos/drawer_g1_zero_030.svg](videos/drawer_g1_zero_030.svg) |
| drawer_g1_zero | 42030178 | false | timeout | 6.00 (n=1) | 75318822af01 | [videos/drawer_g1_zero_031.svg](videos/drawer_g1_zero_031.svg) |
| drawer_g1_zero | 42030179 | false | timeout | 6.00 (n=1) | 973abdcfcced | [videos/drawer_g1_zero_032.svg](videos/drawer_g1_zero_032.svg) |
| drawer_g1_zero | 42030180 | false | timeout | 6.00 (n=1) | 60a9d30a1065 | [videos/drawer_g1_zero_033.svg](videos/drawer_g1_zero_033.svg) |
| drawer_g1_zero | 42030181 | false | timeout | 6.00 (n=1) | 79800f443677 | [videos/drawer_g1_zero_034.svg](videos/drawer_g1_zero_034.svg) |
| drawer_g1_zero | 42030182 | false | timeout | 6.00 (n=1) | 5579ebf95461 | [videos/drawer_g1_zero_035.svg](videos/drawer_g1_zero_035.svg) |
| drawer_g1_zero | 42030183 | false | timeout | 6.00 (n=1) | 75318822af01 | [videos/drawer_g1_zero_036.svg](videos/drawer_g1_zero_036.svg) |
| drawer_g1_zero | 42030184 | false | timeout | 6.00 (n=1) | f3ac0dbe2a08 | [videos/drawer_g1_zero_037.svg](videos/drawer_g1_zero_037.svg) |
| drawer_g1_zero | 42030185 | false | timeout | 6.00 (n=1) | 678248a307f9 | [videos/drawer_g1_zero_038.svg](videos/drawer_g1_zero_038.svg) |
| drawer_g1_zero | 42030186 | false | timeout | 6.00 (n=1) | c5dfad025d9c | [videos/drawer_g1_zero_039.svg](videos/drawer_g1_zero_039.svg) |
| drawer_g1_zero | 42030187 | false | timeout | 6.00 (n=1) | 3260a7bac4b3 | [videos/drawer_g1_zero_040.svg](videos/drawer_g1_zero_040.svg) |
| drawer_g1_zero | 42030188 | false | timeout | 6.00 (n=1) | 8cbd0c0f7ec7 | [videos/drawer_g1_zero_041.svg](videos/drawer_g1_zero_041.svg) |
| drawer_g1_zero | 42030189 | false | timeout | 6.00 (n=1) | 2e2ccc856efc | [videos/drawer_g1_zero_042.svg](videos/drawer_g1_zero_042.svg) |
| drawer_g1_zero | 42030190 | false | timeout | 6.00 (n=1) | fb41ed054c9f | [videos/drawer_g1_zero_043.svg](videos/drawer_g1_zero_043.svg) |
| drawer_g1_zero | 42030191 | false | timeout | 6.00 (n=1) | bc25e7a3c10d | [videos/drawer_g1_zero_044.svg](videos/drawer_g1_zero_044.svg) |
| drawer_g1_zero | 42030192 | false | timeout | 6.00 (n=1) | 13fb150a924b | [videos/drawer_g1_zero_045.svg](videos/drawer_g1_zero_045.svg) |
| drawer_g1_zero | 42030193 | false | timeout | 6.00 (n=1) | 466adc927656 | [videos/drawer_g1_zero_046.svg](videos/drawer_g1_zero_046.svg) |
| drawer_g1_zero | 42030194 | false | timeout | 6.00 (n=1) | 29c4dfee7482 | [videos/drawer_g1_zero_047.svg](videos/drawer_g1_zero_047.svg) |
| drawer_g1_zero | 42030195 | false | timeout | 6.00 (n=1) | b26de54bc245 | [videos/drawer_g1_zero_048.svg](videos/drawer_g1_zero_048.svg) |
| lever_latch_g1_strong | 42040154 | true | — | 0.46 (n=1) | c70673b21e68 | [videos/lever_latch_g1_strong_000.svg](videos/lever_latch_g1_strong_000.svg) |
| lever_latch_g1_strong | 42040157 | true | — | 0.42 (n=1) | b9c4a188c2d3 | [videos/lever_latch_g1_strong_003.svg](videos/lever_latch_g1_strong_003.svg) |
| lever_latch_g1_strong | 42040155 | true | — | 0.46 (n=1) | b18c3f658aa9 | [videos/lever_latch_g1_strong_001.svg](videos/lever_latch_g1_strong_001.svg) |
| drawer_g1_zero | 42030196 | false | timeout | 6.00 (n=1) | a9b9839a1900 | [videos/drawer_g1_zero_049.svg](videos/drawer_g1_zero_049.svg) |
| lever_latch_g1_strong | 42040158 | true | — | 0.42 (n=1) | 773b5534498d | [videos/lever_latch_g1_strong_004.svg](videos/lever_latch_g1_strong_004.svg) |
| lever_latch_g1_strong | 42040159 | true | — | 0.44 (n=1) | 92d405ba9bb7 | [videos/lever_latch_g1_strong_005.svg](videos/lever_latch_g1_strong_005.svg) |
| lever_latch_g1_strong | 42040156 | true | — | 0.40 (n=1) | 72174b68ad03 | [videos/lever_latch_g1_strong_002.svg](videos/lever_latch_g1_strong_002.svg) |
| lever_latch_g1_strong | 42040161 | true | — | 0.42 (n=1) | 2d61fe234f42 | [videos/lever_latch_g1_strong_007.svg](videos/lever_latch_g1_strong_007.svg) |
| lever_latch_g1_strong | 42040162 | true | — | 0.42 (n=1) | e30bd6efcd3d | [videos/lever_latch_g1_strong_008.svg](videos/lever_latch_g1_strong_008.svg) |
| lever_latch_g1_strong | 42040163 | true | — | 0.48 (n=1) | 6c75bfc5213e | [videos/lever_latch_g1_strong_009.svg](videos/lever_latch_g1_strong_009.svg) |
| lever_latch_g1_strong | 42040164 | true | — | 0.42 (n=1) | ef0347bbe4fe | [videos/lever_latch_g1_strong_010.svg](videos/lever_latch_g1_strong_010.svg) |
| lever_latch_g1_strong | 42040165 | true | — | 0.42 (n=1) | 7471ce62a1d0 | [videos/lever_latch_g1_strong_011.svg](videos/lever_latch_g1_strong_011.svg) |
| lever_latch_g1_strong | 42040166 | true | — | 0.44 (n=1) | db2f10522f0e | [videos/lever_latch_g1_strong_012.svg](videos/lever_latch_g1_strong_012.svg) |
| lever_latch_g1_strong | 42040160 | true | — | 0.42 (n=1) | fc6ff811663a | [videos/lever_latch_g1_strong_006.svg](videos/lever_latch_g1_strong_006.svg) |
| lever_latch_g1_strong | 42040167 | true | — | 0.42 (n=1) | 13bcd777a2a3 | [videos/lever_latch_g1_strong_013.svg](videos/lever_latch_g1_strong_013.svg) |
| lever_latch_g1_strong | 42040168 | true | — | 0.42 (n=1) | 30528b65d140 | [videos/lever_latch_g1_strong_014.svg](videos/lever_latch_g1_strong_014.svg) |
| lever_latch_g1_strong | 42040170 | true | — | 0.42 (n=1) | 77c81313151a | [videos/lever_latch_g1_strong_016.svg](videos/lever_latch_g1_strong_016.svg) |
| lever_latch_g1_strong | 42040169 | true | — | 0.40 (n=1) | 0772576b3564 | [videos/lever_latch_g1_strong_015.svg](videos/lever_latch_g1_strong_015.svg) |
| lever_latch_g1_strong | 42040171 | true | — | 0.48 (n=1) | 902c18e5e49b | [videos/lever_latch_g1_strong_017.svg](videos/lever_latch_g1_strong_017.svg) |
| lever_latch_g1_strong | 42040173 | true | — | 0.46 (n=1) | 94fe1adfcbfe | [videos/lever_latch_g1_strong_019.svg](videos/lever_latch_g1_strong_019.svg) |
| lever_latch_g1_strong | 42040174 | true | — | 0.42 (n=1) | 4bbe3f4a5505 | [videos/lever_latch_g1_strong_020.svg](videos/lever_latch_g1_strong_020.svg) |
| lever_latch_g1_strong | 42040172 | true | — | 0.42 (n=1) | ce831229aa3c | [videos/lever_latch_g1_strong_018.svg](videos/lever_latch_g1_strong_018.svg) |
| lever_latch_g1_strong | 42040175 | true | — | 0.42 (n=1) | c5c86000edea | [videos/lever_latch_g1_strong_021.svg](videos/lever_latch_g1_strong_021.svg) |
| lever_latch_g1_strong | 42040177 | true | — | 0.42 (n=1) | c0170486422b | [videos/lever_latch_g1_strong_023.svg](videos/lever_latch_g1_strong_023.svg) |
| lever_latch_g1_strong | 42040178 | true | — | 0.42 (n=1) | ea141959b56b | [videos/lever_latch_g1_strong_024.svg](videos/lever_latch_g1_strong_024.svg) |
| lever_latch_g1_strong | 42040176 | true | — | 0.46 (n=1) | 108a896f3eef | [videos/lever_latch_g1_strong_022.svg](videos/lever_latch_g1_strong_022.svg) |
| lever_latch_g1_strong | 42040179 | true | — | 0.40 (n=1) | f0e17dd84ce3 | [videos/lever_latch_g1_strong_025.svg](videos/lever_latch_g1_strong_025.svg) |
| lever_latch_g1_strong | 42040180 | true | — | 0.42 (n=1) | f56259b895b0 | [videos/lever_latch_g1_strong_026.svg](videos/lever_latch_g1_strong_026.svg) |
| lever_latch_g1_strong | 42040181 | true | — | 0.40 (n=1) | 34af15ad7d0a | [videos/lever_latch_g1_strong_027.svg](videos/lever_latch_g1_strong_027.svg) |
| lever_latch_g1_strong | 42040182 | true | — | 0.48 (n=1) | c8475b69169b | [videos/lever_latch_g1_strong_028.svg](videos/lever_latch_g1_strong_028.svg) |
| lever_latch_g1_strong | 42040183 | true | — | 0.44 (n=1) | a068916bdc4a | [videos/lever_latch_g1_strong_029.svg](videos/lever_latch_g1_strong_029.svg) |
| lever_latch_g1_strong | 42040184 | true | — | 0.40 (n=1) | e28cef812ee7 | [videos/lever_latch_g1_strong_030.svg](videos/lever_latch_g1_strong_030.svg) |
| lever_latch_g1_strong | 42040187 | true | — | 0.42 (n=1) | 23ab1d426016 | [videos/lever_latch_g1_strong_033.svg](videos/lever_latch_g1_strong_033.svg) |
| lever_latch_g1_strong | 42040186 | true | — | 0.42 (n=1) | 626247e19e95 | [videos/lever_latch_g1_strong_032.svg](videos/lever_latch_g1_strong_032.svg) |
| lever_latch_g1_strong | 42040188 | true | — | 0.40 (n=1) | c9b9fa6aa43a | [videos/lever_latch_g1_strong_034.svg](videos/lever_latch_g1_strong_034.svg) |
| lever_latch_g1_strong | 42040185 | true | — | 0.42 (n=1) | e474439e8d7e | [videos/lever_latch_g1_strong_031.svg](videos/lever_latch_g1_strong_031.svg) |
| lever_latch_g1_strong | 42040189 | true | — | 0.46 (n=1) | 42d68ef7d1fd | [videos/lever_latch_g1_strong_035.svg](videos/lever_latch_g1_strong_035.svg) |
| lever_latch_g1_strong | 42040193 | true | — | 0.52 (n=1) | a957614e6002 | [videos/lever_latch_g1_strong_039.svg](videos/lever_latch_g1_strong_039.svg) |
| lever_latch_g1_strong | 42040191 | true | — | 0.42 (n=1) | 727031cb163a | [videos/lever_latch_g1_strong_037.svg](videos/lever_latch_g1_strong_037.svg) |
| lever_latch_g1_strong | 42040192 | true | — | 0.42 (n=1) | 8c66dd13382e | [videos/lever_latch_g1_strong_038.svg](videos/lever_latch_g1_strong_038.svg) |
| lever_latch_g1_strong | 42040190 | true | — | 0.40 (n=1) | 97ecf9201c51 | [videos/lever_latch_g1_strong_036.svg](videos/lever_latch_g1_strong_036.svg) |
| lever_latch_g1_strong | 42040195 | true | — | 0.48 (n=1) | b63e0b8077ba | [videos/lever_latch_g1_strong_041.svg](videos/lever_latch_g1_strong_041.svg) |
| lever_latch_g1_strong | 42040194 | true | — | 0.42 (n=1) | 44bfffa75e71 | [videos/lever_latch_g1_strong_040.svg](videos/lever_latch_g1_strong_040.svg) |
| lever_latch_g1_strong | 42040198 | true | — | 0.48 (n=1) | d5eec9018259 | [videos/lever_latch_g1_strong_044.svg](videos/lever_latch_g1_strong_044.svg) |
| lever_latch_g1_strong | 42040200 | true | — | 0.44 (n=1) | 280ede3b8fdd | [videos/lever_latch_g1_strong_046.svg](videos/lever_latch_g1_strong_046.svg) |
| lever_latch_g1_strong | 42040201 | true | — | 0.42 (n=1) | 483eeaca9deb | [videos/lever_latch_g1_strong_047.svg](videos/lever_latch_g1_strong_047.svg) |
| lever_latch_g1_strong | 42040199 | true | — | 0.44 (n=1) | 6a6f100bb50e | [videos/lever_latch_g1_strong_045.svg](videos/lever_latch_g1_strong_045.svg) |
| lever_latch_g1_strong | 42040202 | true | — | 0.40 (n=1) | 915d211dbf78 | [videos/lever_latch_g1_strong_048.svg](videos/lever_latch_g1_strong_048.svg) |
| lever_latch_g1_strong | 42040196 | true | — | 0.42 (n=1) | 28c233966076 | [videos/lever_latch_g1_strong_042.svg](videos/lever_latch_g1_strong_042.svg) |
| lever_latch_g1_strong | 42040197 | true | — | 0.54 (n=1) | afbf07ead3d2 | [videos/lever_latch_g1_strong_043.svg](videos/lever_latch_g1_strong_043.svg) |
| lever_latch_g1_strong | 42040203 | true | — | 0.40 (n=1) | 48e41c12ed6d | [videos/lever_latch_g1_strong_049.svg](videos/lever_latch_g1_strong_049.svg) |
| lever_latch_g1_it100 | 42050161 | false | timeout | 5.00 (n=1) | e2af408465bd | [videos/lever_latch_g1_it100_000.svg](videos/lever_latch_g1_it100_000.svg) |
| lever_latch_g1_it100 | 42050165 | false | timeout | 5.00 (n=1) | f96d81c72a94 | [videos/lever_latch_g1_it100_004.svg](videos/lever_latch_g1_it100_004.svg) |
| lever_latch_g1_it100 | 42050163 | false | timeout | 5.00 (n=1) | 4c7e7167a0ee | [videos/lever_latch_g1_it100_002.svg](videos/lever_latch_g1_it100_002.svg) |
| lever_latch_g1_it100 | 42050164 | false | timeout | 5.00 (n=1) | f99971e99cb9 | [videos/lever_latch_g1_it100_003.svg](videos/lever_latch_g1_it100_003.svg) |
| lever_latch_g1_it100 | 42050162 | false | timeout | 5.00 (n=1) | 88513624f0a1 | [videos/lever_latch_g1_it100_001.svg](videos/lever_latch_g1_it100_001.svg) |
| lever_latch_g1_it100 | 42050166 | false | timeout | 5.00 (n=1) | f86fb37c8319 | [videos/lever_latch_g1_it100_005.svg](videos/lever_latch_g1_it100_005.svg) |
| lever_latch_g1_it100 | 42050170 | false | timeout | 5.00 (n=1) | fbbe67c89f17 | [videos/lever_latch_g1_it100_009.svg](videos/lever_latch_g1_it100_009.svg) |
| lever_latch_g1_it100 | 42050167 | false | timeout | 5.00 (n=1) | a7336a598ea5 | [videos/lever_latch_g1_it100_006.svg](videos/lever_latch_g1_it100_006.svg) |
| lever_latch_g1_it100 | 42050169 | false | timeout | 5.00 (n=1) | a18d04c938b3 | [videos/lever_latch_g1_it100_008.svg](videos/lever_latch_g1_it100_008.svg) |
| lever_latch_g1_it100 | 42050168 | false | timeout | 5.00 (n=1) | f20a39c22bda | [videos/lever_latch_g1_it100_007.svg](videos/lever_latch_g1_it100_007.svg) |
| lever_latch_g1_it100 | 42050171 | false | timeout | 5.00 (n=1) | 83b9340555be | [videos/lever_latch_g1_it100_010.svg](videos/lever_latch_g1_it100_010.svg) |
| lever_latch_g1_it100 | 42050172 | false | timeout | 5.00 (n=1) | 70de31259ef8 | [videos/lever_latch_g1_it100_011.svg](videos/lever_latch_g1_it100_011.svg) |
| lever_latch_g1_it100 | 42050173 | false | timeout | 5.00 (n=1) | c1b67947f122 | [videos/lever_latch_g1_it100_012.svg](videos/lever_latch_g1_it100_012.svg) |
| lever_latch_g1_it100 | 42050174 | false | timeout | 5.00 (n=1) | e84874903178 | [videos/lever_latch_g1_it100_013.svg](videos/lever_latch_g1_it100_013.svg) |
| lever_latch_g1_it100 | 42050177 | false | timeout | 5.00 (n=1) | 2cd14afef39a | [videos/lever_latch_g1_it100_016.svg](videos/lever_latch_g1_it100_016.svg) |
| lever_latch_g1_it100 | 42050178 | false | timeout | 5.00 (n=1) | 715e53d61f3d | [videos/lever_latch_g1_it100_017.svg](videos/lever_latch_g1_it100_017.svg) |
| lever_latch_g1_it100 | 42050175 | false | timeout | 5.00 (n=1) | 51b35db6293f | [videos/lever_latch_g1_it100_014.svg](videos/lever_latch_g1_it100_014.svg) |
| lever_latch_g1_it100 | 42050179 | false | timeout | 5.00 (n=1) | 437b1c2881af | [videos/lever_latch_g1_it100_018.svg](videos/lever_latch_g1_it100_018.svg) |
| lever_latch_g1_it100 | 42050176 | false | timeout | 5.00 (n=1) | c389926e4004 | [videos/lever_latch_g1_it100_015.svg](videos/lever_latch_g1_it100_015.svg) |
| lever_latch_g1_it100 | 42050182 | false | timeout | 5.00 (n=1) | a86afd94d4c4 | [videos/lever_latch_g1_it100_021.svg](videos/lever_latch_g1_it100_021.svg) |
| lever_latch_g1_it100 | 42050184 | false | timeout | 5.00 (n=1) | d372976eb62e | [videos/lever_latch_g1_it100_023.svg](videos/lever_latch_g1_it100_023.svg) |
| lever_latch_g1_it100 | 42050180 | false | timeout | 5.00 (n=1) | 6036a113759d | [videos/lever_latch_g1_it100_019.svg](videos/lever_latch_g1_it100_019.svg) |
| lever_latch_g1_it100 | 42050181 | false | timeout | 5.00 (n=1) | 24a4ec6f91b4 | [videos/lever_latch_g1_it100_020.svg](videos/lever_latch_g1_it100_020.svg) |
| lever_latch_g1_it100 | 42050183 | false | timeout | 5.00 (n=1) | 54d1bc15e9c6 | [videos/lever_latch_g1_it100_022.svg](videos/lever_latch_g1_it100_022.svg) |
| lever_latch_g1_it100 | 42050188 | false | timeout | 5.00 (n=1) | 0fd71dd25b91 | [videos/lever_latch_g1_it100_027.svg](videos/lever_latch_g1_it100_027.svg) |
| lever_latch_g1_it100 | 42050186 | false | timeout | 5.00 (n=1) | f50e154d8d62 | [videos/lever_latch_g1_it100_025.svg](videos/lever_latch_g1_it100_025.svg) |
| lever_latch_g1_it100 | 42050185 | false | timeout | 5.00 (n=1) | b70446c06b07 | [videos/lever_latch_g1_it100_024.svg](videos/lever_latch_g1_it100_024.svg) |
| lever_latch_g1_it100 | 42050187 | false | timeout | 5.00 (n=1) | 227ac657e028 | [videos/lever_latch_g1_it100_026.svg](videos/lever_latch_g1_it100_026.svg) |
| lever_latch_g1_it100 | 42050189 | false | timeout | 5.00 (n=1) | d0d45ac48148 | [videos/lever_latch_g1_it100_028.svg](videos/lever_latch_g1_it100_028.svg) |
| lever_latch_g1_it100 | 42050191 | false | timeout | 5.00 (n=1) | cc42800e179c | [videos/lever_latch_g1_it100_030.svg](videos/lever_latch_g1_it100_030.svg) |
| lever_latch_g1_it100 | 42050190 | false | timeout | 5.00 (n=1) | 07a990bdbbfa | [videos/lever_latch_g1_it100_029.svg](videos/lever_latch_g1_it100_029.svg) |
| lever_latch_g1_it100 | 42050192 | false | timeout | 5.00 (n=1) | f2136b0ed609 | [videos/lever_latch_g1_it100_031.svg](videos/lever_latch_g1_it100_031.svg) |
| lever_latch_g1_it100 | 42050194 | false | timeout | 5.00 (n=1) | a1e4e84f6ee1 | [videos/lever_latch_g1_it100_033.svg](videos/lever_latch_g1_it100_033.svg) |
| lever_latch_g1_it100 | 42050196 | false | timeout | 5.00 (n=1) | b1b2fe64bbee | [videos/lever_latch_g1_it100_035.svg](videos/lever_latch_g1_it100_035.svg) |
| lever_latch_g1_it100 | 42050195 | false | timeout | 5.00 (n=1) | 91c4dea2cd48 | [videos/lever_latch_g1_it100_034.svg](videos/lever_latch_g1_it100_034.svg) |
| lever_latch_g1_it100 | 42050197 | false | timeout | 5.00 (n=1) | 57e031ae39fc | [videos/lever_latch_g1_it100_036.svg](videos/lever_latch_g1_it100_036.svg) |
| lever_latch_g1_it100 | 42050193 | false | timeout | 5.00 (n=1) | b42cee3b3843 | [videos/lever_latch_g1_it100_032.svg](videos/lever_latch_g1_it100_032.svg) |
| lever_latch_g1_it100 | 42050201 | false | timeout | 5.00 (n=1) | e31776f44548 | [videos/lever_latch_g1_it100_040.svg](videos/lever_latch_g1_it100_040.svg) |
| lever_latch_g1_it100 | 42050198 | false | timeout | 5.00 (n=1) | ae25489ddb15 | [videos/lever_latch_g1_it100_037.svg](videos/lever_latch_g1_it100_037.svg) |
| lever_latch_g1_it100 | 42050199 | false | timeout | 5.00 (n=1) | 402ec4bd22cd | [videos/lever_latch_g1_it100_038.svg](videos/lever_latch_g1_it100_038.svg) |
| lever_latch_g1_it100 | 42050203 | false | timeout | 5.00 (n=1) | 1a61f1a0fbed | [videos/lever_latch_g1_it100_042.svg](videos/lever_latch_g1_it100_042.svg) |
| lever_latch_g1_it100 | 42050204 | false | timeout | 5.00 (n=1) | 8ef39a078097 | [videos/lever_latch_g1_it100_043.svg](videos/lever_latch_g1_it100_043.svg) |
| lever_latch_g1_it100 | 42050200 | false | timeout | 5.00 (n=1) | 840a63a8cc39 | [videos/lever_latch_g1_it100_039.svg](videos/lever_latch_g1_it100_039.svg) |
| lever_latch_g1_it100 | 42050206 | false | timeout | 5.00 (n=1) | 601b40ca9ff2 | [videos/lever_latch_g1_it100_045.svg](videos/lever_latch_g1_it100_045.svg) |
| lever_latch_g1_it100 | 42050205 | false | timeout | 5.00 (n=1) | 6b57c373f2e9 | [videos/lever_latch_g1_it100_044.svg](videos/lever_latch_g1_it100_044.svg) |
| lever_latch_g1_it100 | 42050202 | false | timeout | 5.00 (n=1) | 0c69f01a077a | [videos/lever_latch_g1_it100_041.svg](videos/lever_latch_g1_it100_041.svg) |
| lever_latch_g1_it100 | 42050207 | false | timeout | 5.00 (n=1) | 4b9d0ad629cf | [videos/lever_latch_g1_it100_046.svg](videos/lever_latch_g1_it100_046.svg) |
| lever_latch_g1_it100 | 42050208 | false | timeout | 5.00 (n=1) | 7e2b85b1b14a | [videos/lever_latch_g1_it100_047.svg](videos/lever_latch_g1_it100_047.svg) |
| lever_latch_g1_it100 | 42050209 | false | timeout | 5.00 (n=1) | 0fc3acd36232 | [videos/lever_latch_g1_it100_048.svg](videos/lever_latch_g1_it100_048.svg) |
| lever_latch_g1_it100 | 42050210 | false | timeout | 5.00 (n=1) | 94054753f311 | [videos/lever_latch_g1_it100_049.svg](videos/lever_latch_g1_it100_049.svg) |
| lever_latch_g1_it25 | 42060169 | false | timeout | 5.00 (n=1) | ece01cd05147 | [videos/lever_latch_g1_it25_001.svg](videos/lever_latch_g1_it25_001.svg) |
| lever_latch_g1_it25 | 42060170 | false | timeout | 5.00 (n=1) | 18caa78d3f65 | [videos/lever_latch_g1_it25_002.svg](videos/lever_latch_g1_it25_002.svg) |
| lever_latch_g1_it25 | 42060168 | false | timeout | 5.00 (n=1) | 8938d1d2063b | [videos/lever_latch_g1_it25_000.svg](videos/lever_latch_g1_it25_000.svg) |
| lever_latch_g1_it25 | 42060171 | false | timeout | 5.00 (n=1) | 0ecd6fdfe175 | [videos/lever_latch_g1_it25_003.svg](videos/lever_latch_g1_it25_003.svg) |
| lever_latch_g1_it25 | 42060175 | false | timeout | 5.00 (n=1) | 9a5599176e35 | [videos/lever_latch_g1_it25_007.svg](videos/lever_latch_g1_it25_007.svg) |
| lever_latch_g1_it25 | 42060173 | false | timeout | 5.00 (n=1) | 6121e7c03b62 | [videos/lever_latch_g1_it25_005.svg](videos/lever_latch_g1_it25_005.svg) |
| lever_latch_g1_it25 | 42060172 | false | timeout | 5.00 (n=1) | f928f5c91f8a | [videos/lever_latch_g1_it25_004.svg](videos/lever_latch_g1_it25_004.svg) |
| lever_latch_g1_it25 | 42060174 | false | timeout | 5.00 (n=1) | 824b9b796af1 | [videos/lever_latch_g1_it25_006.svg](videos/lever_latch_g1_it25_006.svg) |
| lever_latch_g1_it25 | 42060176 | false | timeout | 5.00 (n=1) | 8cd5985039aa | [videos/lever_latch_g1_it25_008.svg](videos/lever_latch_g1_it25_008.svg) |
| lever_latch_g1_it25 | 42060180 | false | timeout | 5.00 (n=1) | b6d11a312cd4 | [videos/lever_latch_g1_it25_012.svg](videos/lever_latch_g1_it25_012.svg) |
| lever_latch_g1_it25 | 42060179 | false | timeout | 5.00 (n=1) | 340785e8ffdb | [videos/lever_latch_g1_it25_011.svg](videos/lever_latch_g1_it25_011.svg) |
| lever_latch_g1_it25 | 42060178 | false | timeout | 5.00 (n=1) | a83fd3b8fed3 | [videos/lever_latch_g1_it25_010.svg](videos/lever_latch_g1_it25_010.svg) |
| lever_latch_g1_it25 | 42060177 | false | timeout | 5.00 (n=1) | 18382bc64e7d | [videos/lever_latch_g1_it25_009.svg](videos/lever_latch_g1_it25_009.svg) |
| lever_latch_g1_it25 | 42060181 | false | timeout | 5.00 (n=1) | 890ae0325b2b | [videos/lever_latch_g1_it25_013.svg](videos/lever_latch_g1_it25_013.svg) |
| lever_latch_g1_it25 | 42060182 | false | timeout | 5.00 (n=1) | ba53ebec4824 | [videos/lever_latch_g1_it25_014.svg](videos/lever_latch_g1_it25_014.svg) |
| lever_latch_g1_it25 | 42060184 | false | timeout | 5.00 (n=1) | c13ac3ae1ab6 | [videos/lever_latch_g1_it25_016.svg](videos/lever_latch_g1_it25_016.svg) |
| lever_latch_g1_it25 | 42060183 | false | timeout | 5.00 (n=1) | 56dbe0ac9226 | [videos/lever_latch_g1_it25_015.svg](videos/lever_latch_g1_it25_015.svg) |
| lever_latch_g1_it25 | 42060185 | false | timeout | 5.00 (n=1) | 6ddc74cae1a2 | [videos/lever_latch_g1_it25_017.svg](videos/lever_latch_g1_it25_017.svg) |
| lever_latch_g1_it25 | 42060186 | false | timeout | 5.00 (n=1) | 51c693cfa5e2 | [videos/lever_latch_g1_it25_018.svg](videos/lever_latch_g1_it25_018.svg) |
| lever_latch_g1_it25 | 42060187 | false | timeout | 5.00 (n=1) | cb191c58896e | [videos/lever_latch_g1_it25_019.svg](videos/lever_latch_g1_it25_019.svg) |
| lever_latch_g1_it25 | 42060188 | false | timeout | 5.00 (n=1) | 5c22d5dc07e7 | [videos/lever_latch_g1_it25_020.svg](videos/lever_latch_g1_it25_020.svg) |
| lever_latch_g1_it25 | 42060189 | false | timeout | 5.00 (n=1) | 3220df81ce36 | [videos/lever_latch_g1_it25_021.svg](videos/lever_latch_g1_it25_021.svg) |
| lever_latch_g1_it25 | 42060190 | false | timeout | 5.00 (n=1) | 1f985f175be4 | [videos/lever_latch_g1_it25_022.svg](videos/lever_latch_g1_it25_022.svg) |
| lever_latch_g1_it25 | 42060191 | false | timeout | 5.00 (n=1) | ac55e8b5598b | [videos/lever_latch_g1_it25_023.svg](videos/lever_latch_g1_it25_023.svg) |
| lever_latch_g1_it25 | 42060192 | false | timeout | 5.00 (n=1) | 64c3823df340 | [videos/lever_latch_g1_it25_024.svg](videos/lever_latch_g1_it25_024.svg) |
| lever_latch_g1_it25 | 42060193 | false | timeout | 5.00 (n=1) | 3d0c675e6824 | [videos/lever_latch_g1_it25_025.svg](videos/lever_latch_g1_it25_025.svg) |
| lever_latch_g1_it25 | 42060195 | false | timeout | 5.00 (n=1) | 36d0ca05b042 | [videos/lever_latch_g1_it25_027.svg](videos/lever_latch_g1_it25_027.svg) |
| lever_latch_g1_it25 | 42060194 | false | timeout | 5.00 (n=1) | 386e7b085b62 | [videos/lever_latch_g1_it25_026.svg](videos/lever_latch_g1_it25_026.svg) |
| lever_latch_g1_it25 | 42060198 | false | timeout | 5.00 (n=1) | b06b272a9004 | [videos/lever_latch_g1_it25_030.svg](videos/lever_latch_g1_it25_030.svg) |
| lever_latch_g1_it25 | 42060197 | false | timeout | 5.00 (n=1) | ae2f4ecfb9f4 | [videos/lever_latch_g1_it25_029.svg](videos/lever_latch_g1_it25_029.svg) |
| lever_latch_g1_it25 | 42060196 | false | timeout | 5.00 (n=1) | 711522f2996f | [videos/lever_latch_g1_it25_028.svg](videos/lever_latch_g1_it25_028.svg) |
| lever_latch_g1_it25 | 42060199 | false | timeout | 5.00 (n=1) | d18886a1c1ea | [videos/lever_latch_g1_it25_031.svg](videos/lever_latch_g1_it25_031.svg) |
| lever_latch_g1_it25 | 42060200 | false | timeout | 5.00 (n=1) | 5297b68e0528 | [videos/lever_latch_g1_it25_032.svg](videos/lever_latch_g1_it25_032.svg) |
| lever_latch_g1_it25 | 42060202 | false | timeout | 5.00 (n=1) | 30efa1ec3855 | [videos/lever_latch_g1_it25_034.svg](videos/lever_latch_g1_it25_034.svg) |
| lever_latch_g1_it25 | 42060203 | false | timeout | 5.00 (n=1) | a231b6360b79 | [videos/lever_latch_g1_it25_035.svg](videos/lever_latch_g1_it25_035.svg) |
| lever_latch_g1_it25 | 42060201 | false | timeout | 5.00 (n=1) | faae7472d4e7 | [videos/lever_latch_g1_it25_033.svg](videos/lever_latch_g1_it25_033.svg) |
| lever_latch_g1_it25 | 42060206 | false | timeout | 5.00 (n=1) | 881b36811c18 | [videos/lever_latch_g1_it25_038.svg](videos/lever_latch_g1_it25_038.svg) |
| lever_latch_g1_it25 | 42060205 | false | timeout | 5.00 (n=1) | c940dc659db8 | [videos/lever_latch_g1_it25_037.svg](videos/lever_latch_g1_it25_037.svg) |
| lever_latch_g1_it25 | 42060207 | false | timeout | 5.00 (n=1) | 7ad50a8252dd | [videos/lever_latch_g1_it25_039.svg](videos/lever_latch_g1_it25_039.svg) |
| lever_latch_g1_it25 | 42060204 | false | timeout | 5.00 (n=1) | f5c25db55c7f | [videos/lever_latch_g1_it25_036.svg](videos/lever_latch_g1_it25_036.svg) |
| lever_latch_g1_it25 | 42060208 | false | timeout | 5.00 (n=1) | b5122a6cfb96 | [videos/lever_latch_g1_it25_040.svg](videos/lever_latch_g1_it25_040.svg) |
| lever_latch_g1_it25 | 42060209 | false | timeout | 5.00 (n=1) | d21667defa68 | [videos/lever_latch_g1_it25_041.svg](videos/lever_latch_g1_it25_041.svg) |
| lever_latch_g1_it25 | 42060210 | false | timeout | 5.00 (n=1) | cbc86da86c83 | [videos/lever_latch_g1_it25_042.svg](videos/lever_latch_g1_it25_042.svg) |
| lever_latch_g1_it25 | 42060211 | false | timeout | 5.00 (n=1) | b544dbc902d4 | [videos/lever_latch_g1_it25_043.svg](videos/lever_latch_g1_it25_043.svg) |
| lever_latch_g1_it25 | 42060212 | false | timeout | 5.00 (n=1) | 37243a80fbab | [videos/lever_latch_g1_it25_044.svg](videos/lever_latch_g1_it25_044.svg) |
| lever_latch_g1_it25 | 42060213 | false | timeout | 5.00 (n=1) | 8b06cd7edfc5 | [videos/lever_latch_g1_it25_045.svg](videos/lever_latch_g1_it25_045.svg) |
| lever_latch_g1_it25 | 42060214 | false | timeout | 5.00 (n=1) | a24668745ffb | [videos/lever_latch_g1_it25_046.svg](videos/lever_latch_g1_it25_046.svg) |
| lever_latch_g1_it25 | 42060215 | false | timeout | 5.00 (n=1) | 97151951f9b9 | [videos/lever_latch_g1_it25_047.svg](videos/lever_latch_g1_it25_047.svg) |
| lever_latch_g1_it25 | 42060216 | false | timeout | 5.00 (n=1) | fbdf9a4e5668 | [videos/lever_latch_g1_it25_048.svg](videos/lever_latch_g1_it25_048.svg) |
| lever_latch_g1_it25 | 42060217 | false | timeout | 5.00 (n=1) | a5405076371f | [videos/lever_latch_g1_it25_049.svg](videos/lever_latch_g1_it25_049.svg) |
| lever_latch_g1_zero | 42070175 | false | timeout | 5.00 (n=1) | 54afe140b21e | [videos/lever_latch_g1_zero_000.svg](videos/lever_latch_g1_zero_000.svg) |
| lever_latch_g1_zero | 42070177 | false | timeout | 5.00 (n=1) | be773dcbcaf9 | [videos/lever_latch_g1_zero_002.svg](videos/lever_latch_g1_zero_002.svg) |
| lever_latch_g1_zero | 42070176 | false | timeout | 5.00 (n=1) | f13af939555e | [videos/lever_latch_g1_zero_001.svg](videos/lever_latch_g1_zero_001.svg) |
| lever_latch_g1_zero | 42070178 | false | timeout | 5.00 (n=1) | bb7822a887cb | [videos/lever_latch_g1_zero_003.svg](videos/lever_latch_g1_zero_003.svg) |
| lever_latch_g1_zero | 42070179 | false | timeout | 5.00 (n=1) | af8bababd7e1 | [videos/lever_latch_g1_zero_004.svg](videos/lever_latch_g1_zero_004.svg) |
| lever_latch_g1_zero | 42070180 | false | timeout | 5.00 (n=1) | 852b79271553 | [videos/lever_latch_g1_zero_005.svg](videos/lever_latch_g1_zero_005.svg) |
| lever_latch_g1_zero | 42070181 | false | timeout | 5.00 (n=1) | 9ccd10d5e93d | [videos/lever_latch_g1_zero_006.svg](videos/lever_latch_g1_zero_006.svg) |
| lever_latch_g1_zero | 42070182 | false | timeout | 5.00 (n=1) | cf75890110d6 | [videos/lever_latch_g1_zero_007.svg](videos/lever_latch_g1_zero_007.svg) |
| lever_latch_g1_zero | 42070183 | false | timeout | 5.00 (n=1) | 50ed26516228 | [videos/lever_latch_g1_zero_008.svg](videos/lever_latch_g1_zero_008.svg) |
| lever_latch_g1_zero | 42070184 | false | timeout | 5.00 (n=1) | cee06d74d305 | [videos/lever_latch_g1_zero_009.svg](videos/lever_latch_g1_zero_009.svg) |
| lever_latch_g1_zero | 42070185 | false | timeout | 5.00 (n=1) | ee80daa51cca | [videos/lever_latch_g1_zero_010.svg](videos/lever_latch_g1_zero_010.svg) |
| lever_latch_g1_zero | 42070186 | false | timeout | 5.00 (n=1) | 2fed8f094cf5 | [videos/lever_latch_g1_zero_011.svg](videos/lever_latch_g1_zero_011.svg) |
| lever_latch_g1_zero | 42070189 | false | timeout | 5.00 (n=1) | 007274687ddf | [videos/lever_latch_g1_zero_014.svg](videos/lever_latch_g1_zero_014.svg) |
| lever_latch_g1_zero | 42070190 | false | timeout | 5.00 (n=1) | b4dc86d8a375 | [videos/lever_latch_g1_zero_015.svg](videos/lever_latch_g1_zero_015.svg) |
| lever_latch_g1_zero | 42070187 | false | timeout | 5.00 (n=1) | 1c8689c167ff | [videos/lever_latch_g1_zero_012.svg](videos/lever_latch_g1_zero_012.svg) |
| lever_latch_g1_zero | 42070188 | false | timeout | 5.00 (n=1) | b3c3a3846483 | [videos/lever_latch_g1_zero_013.svg](videos/lever_latch_g1_zero_013.svg) |
| lever_latch_g1_zero | 42070191 | false | timeout | 5.00 (n=1) | 53f0612a907e | [videos/lever_latch_g1_zero_016.svg](videos/lever_latch_g1_zero_016.svg) |
| lever_latch_g1_zero | 42070192 | false | timeout | 5.00 (n=1) | 688759371cff | [videos/lever_latch_g1_zero_017.svg](videos/lever_latch_g1_zero_017.svg) |
| lever_latch_g1_zero | 42070193 | false | timeout | 5.00 (n=1) | ef75514753d6 | [videos/lever_latch_g1_zero_018.svg](videos/lever_latch_g1_zero_018.svg) |
| lever_latch_g1_zero | 42070194 | false | timeout | 5.00 (n=1) | 51a9d9a8fff8 | [videos/lever_latch_g1_zero_019.svg](videos/lever_latch_g1_zero_019.svg) |
| lever_latch_g1_zero | 42070196 | false | timeout | 5.00 (n=1) | ea8a7ab5e4c0 | [videos/lever_latch_g1_zero_021.svg](videos/lever_latch_g1_zero_021.svg) |
| lever_latch_g1_zero | 42070195 | false | timeout | 5.00 (n=1) | daa9396e04cf | [videos/lever_latch_g1_zero_020.svg](videos/lever_latch_g1_zero_020.svg) |
| lever_latch_g1_zero | 42070198 | false | timeout | 5.00 (n=1) | 3e04ffb5805b | [videos/lever_latch_g1_zero_023.svg](videos/lever_latch_g1_zero_023.svg) |
| lever_latch_g1_zero | 42070197 | false | timeout | 5.00 (n=1) | fc6c44aef4a5 | [videos/lever_latch_g1_zero_022.svg](videos/lever_latch_g1_zero_022.svg) |
| lever_latch_g1_zero | 42070200 | false | timeout | 5.00 (n=1) | a56996f726ed | [videos/lever_latch_g1_zero_025.svg](videos/lever_latch_g1_zero_025.svg) |
| lever_latch_g1_zero | 42070199 | false | timeout | 5.00 (n=1) | d3ea8d14d4b1 | [videos/lever_latch_g1_zero_024.svg](videos/lever_latch_g1_zero_024.svg) |
| lever_latch_g1_zero | 42070202 | false | timeout | 5.00 (n=1) | 8934f4ba20e0 | [videos/lever_latch_g1_zero_027.svg](videos/lever_latch_g1_zero_027.svg) |
| lever_latch_g1_zero | 42070201 | false | timeout | 5.00 (n=1) | a0f2e9d6873c | [videos/lever_latch_g1_zero_026.svg](videos/lever_latch_g1_zero_026.svg) |
| lever_latch_g1_zero | 42070203 | false | timeout | 5.00 (n=1) | 4ff874e6a002 | [videos/lever_latch_g1_zero_028.svg](videos/lever_latch_g1_zero_028.svg) |
| lever_latch_g1_zero | 42070204 | false | timeout | 5.00 (n=1) | 58ce48e581f4 | [videos/lever_latch_g1_zero_029.svg](videos/lever_latch_g1_zero_029.svg) |
| lever_latch_g1_zero | 42070205 | false | timeout | 5.00 (n=1) | 28367e05087d | [videos/lever_latch_g1_zero_030.svg](videos/lever_latch_g1_zero_030.svg) |
| lever_latch_g1_zero | 42070206 | false | timeout | 5.00 (n=1) | 3774088872e5 | [videos/lever_latch_g1_zero_031.svg](videos/lever_latch_g1_zero_031.svg) |
| lever_latch_g1_zero | 42070207 | false | timeout | 5.00 (n=1) | bd269bbb0aee | [videos/lever_latch_g1_zero_032.svg](videos/lever_latch_g1_zero_032.svg) |
| lever_latch_g1_zero | 42070208 | false | timeout | 5.00 (n=1) | ec63d4444648 | [videos/lever_latch_g1_zero_033.svg](videos/lever_latch_g1_zero_033.svg) |
| lever_latch_g1_zero | 42070209 | false | timeout | 5.00 (n=1) | a6e09f3fb7c8 | [videos/lever_latch_g1_zero_034.svg](videos/lever_latch_g1_zero_034.svg) |
| lever_latch_g1_zero | 42070210 | false | timeout | 5.00 (n=1) | 1bffe8df2558 | [videos/lever_latch_g1_zero_035.svg](videos/lever_latch_g1_zero_035.svg) |
| lever_latch_g1_zero | 42070211 | false | timeout | 5.00 (n=1) | 134ea0009f80 | [videos/lever_latch_g1_zero_036.svg](videos/lever_latch_g1_zero_036.svg) |
| lever_latch_g1_zero | 42070212 | false | timeout | 5.00 (n=1) | ec8dc638fd8a | [videos/lever_latch_g1_zero_037.svg](videos/lever_latch_g1_zero_037.svg) |
| lever_latch_g1_zero | 42070213 | false | timeout | 5.00 (n=1) | 22a89d2784a3 | [videos/lever_latch_g1_zero_038.svg](videos/lever_latch_g1_zero_038.svg) |
| lever_latch_g1_zero | 42070214 | false | timeout | 5.00 (n=1) | e97225e5bdb9 | [videos/lever_latch_g1_zero_039.svg](videos/lever_latch_g1_zero_039.svg) |
| lever_latch_g1_zero | 42070216 | false | timeout | 5.00 (n=1) | bb7822a887cb | [videos/lever_latch_g1_zero_041.svg](videos/lever_latch_g1_zero_041.svg) |
| lever_latch_g1_zero | 42070215 | false | timeout | 5.00 (n=1) | d27a7bfda3e6 | [videos/lever_latch_g1_zero_040.svg](videos/lever_latch_g1_zero_040.svg) |
| lever_latch_g1_zero | 42070217 | false | timeout | 5.00 (n=1) | 42c04c33b96a | [videos/lever_latch_g1_zero_042.svg](videos/lever_latch_g1_zero_042.svg) |
| lever_latch_g1_zero | 42070218 | false | timeout | 5.00 (n=1) | 1f5267ca1e88 | [videos/lever_latch_g1_zero_043.svg](videos/lever_latch_g1_zero_043.svg) |
| lever_latch_g1_zero | 42070220 | false | timeout | 5.00 (n=1) | cf64ecf5758c | [videos/lever_latch_g1_zero_045.svg](videos/lever_latch_g1_zero_045.svg) |
| lever_latch_g1_zero | 42070219 | false | timeout | 5.00 (n=1) | ff720215f735 | [videos/lever_latch_g1_zero_044.svg](videos/lever_latch_g1_zero_044.svg) |
| lever_latch_g1_zero | 42070221 | false | timeout | 5.00 (n=1) | a1225536ddf4 | [videos/lever_latch_g1_zero_046.svg](videos/lever_latch_g1_zero_046.svg) |
| lever_latch_g1_zero | 42070222 | false | timeout | 5.00 (n=1) | dc13836756cf | [videos/lever_latch_g1_zero_047.svg](videos/lever_latch_g1_zero_047.svg) |
| lever_latch_g1_zero | 42070223 | false | timeout | 5.00 (n=1) | 1e4e08eb3b44 | [videos/lever_latch_g1_zero_048.svg](videos/lever_latch_g1_zero_048.svg) |
| lever_latch_g1_zero | 42070224 | false | timeout | 5.00 (n=1) | 34f2a897d8ec | [videos/lever_latch_g1_zero_049.svg](videos/lever_latch_g1_zero_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite nist_arena/hbench_suite_g1.yaml --adapter kinema --workers 4 --out examples/kinema_nist_g1 -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_g1_standin-kinema-rlkit_policy-20261213-153014",
  "suite": {
    "name": "kinema_nist_g1_standin",
    "path": "nist_arena/hbench_suite_g1.yaml",
    "sha256": "3e3ee63aca190e716e402340d51ae2aa7895a9d5d227ff5e3d8a081580b98898",
    "n_tasks": 8,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml",
    "task_spec_sha256": "a8fa24c9bd86b6f614124ad7dc30ae1f6a0d7fcc6fea527e8e0788a99a02eeb8",
    "policy_checkpoint_path": "~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/runs/reach/ckpt/final.pt",
    "policy_checkpoint_sha256": "4a55f1230e3a3d50f36cb47ab0a55d5b6a66fedba66e93d509986a750b937a09",
    "controller": "rlkit_policy",
    "controller_checksum": "4a55f1230e3a3d50f36cb47ab0a55d5b6a66fedba66e93d509986a750b937a09",
    "robot": "panda",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/Documents/robohouse-hbench/examples/kinema_shim/kinema_shim.py --task-spec ~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml --run-dir runs/reach",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "panda",
  "controller": "rlkit_policy",
  "controller_checksum": "4a55f1230e3a3d50f36cb47ab0a55d5b6a66fedba66e93d509986a750b937a09",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": null
  },
  "seeds": {
    "base_seed": 42,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "drawer_g1_strong": [
        42000126,
        42000127,
        42000128,
        42000129,
        42000130,
        42000131,
        42000132,
        42000133,
        42000134,
        42000135,
        42000136,
        42000137,
        42000138,
        42000139,
        42000140,
        42000141,
        42000142,
        42000143,
        42000144,
        42000145,
        42000146,
        42000147,
        42000148,
        42000149,
        42000150,
        42000151,
        42000152,
        42000153,
        42000154,
        42000155,
        42000156,
        42000157,
        42000158,
        42000159,
        42000160,
        42000161,
        42000162,
        42000163,
        42000164,
        42000165,
        42000166,
        42000167,
        42000168,
        42000169,
        42000170,
        42000171,
        42000172,
        42000173,
        42000174,
        42000175
      ],
      "drawer_g1_it100": [
        42010133,
        42010134,
        42010135,
        42010136,
        42010137,
        42010138,
        42010139,
        42010140,
        42010141,
        42010142,
        42010143,
        42010144,
        42010145,
        42010146,
        42010147,
        42010148,
        42010149,
        42010150,
        42010151,
        42010152,
        42010153,
        42010154,
        42010155,
        42010156,
        42010157,
        42010158,
        42010159,
        42010160,
        42010161,
        42010162,
        42010163,
        42010164,
        42010165,
        42010166,
        42010167,
        42010168,
        42010169,
        42010170,
        42010171,
        42010172,
        42010173,
        42010174,
        42010175,
        42010176,
        42010177,
        42010178,
        42010179,
        42010180,
        42010181,
        42010182
      ],
      "drawer_g1_it25": [
        42020140,
        42020141,
        42020142,
        42020143,
        42020144,
        42020145,
        42020146,
        42020147,
        42020148,
        42020149,
        42020150,
        42020151,
        42020152,
        42020153,
        42020154,
        42020155,
        42020156,
        42020157,
        42020158,
        42020159,
        42020160,
        42020161,
        42020162,
        42020163,
        42020164,
        42020165,
        42020166,
        42020167,
        42020168,
        42020169,
        42020170,
        42020171,
        42020172,
        42020173,
        42020174,
        42020175,
        42020176,
        42020177,
        42020178,
        42020179,
        42020180,
        42020181,
        42020182,
        42020183,
        42020184,
        42020185,
        42020186,
        42020187,
        42020188,
        42020189
      ],
      "drawer_g1_zero": [
        42030147,
        42030148,
        42030149,
        42030150,
        42030151,
        42030152,
        42030153,
        42030154,
        42030155,
        42030156,
        42030157,
        42030158,
        42030159,
        42030160,
        42030161,
        42030162,
        42030163,
        42030164,
        42030165,
        42030166,
        42030167,
        42030168,
        42030169,
        42030170,
        42030171,
        42030172,
        42030173,
        42030174,
        42030175,
        42030176,
        42030177,
        42030178,
        42030179,
        42030180,
        42030181,
        42030182,
        42030183,
        42030184,
        42030185,
        42030186,
        42030187,
        42030188,
        42030189,
        42030190,
        42030191,
        42030192,
        42030193,
        42030194,
        42030195,
        42030196
      ],
      "lever_latch_g1_strong": [
        42040154,
        42040155,
        42040156,
        42040157,
        42040158,
        42040159,
        42040160,
        42040161,
        42040162,
        42040163,
        42040164,
        42040165,
        42040166,
        42040167,
        42040168,
        42040169,
        42040170,
        42040171,
        42040172,
        42040173,
        42040174,
        42040175,
        42040176,
        42040177,
        42040178,
        42040179,
        42040180,
        42040181,
        42040182,
        42040183,
        42040184,
        42040185,
        42040186,
        42040187,
        42040188,
        42040189,
        42040190,
        42040191,
        42040192,
        42040193,
        42040194,
        42040195,
        42040196,
        42040197,
        42040198,
        42040199,
        42040200,
        42040201,
        42040202,
        42040203
      ],
      "lever_latch_g1_it100": [
        42050161,
        42050162,
        42050163,
        42050164,
        42050165,
        42050166,
        42050167,
        42050168,
        42050169,
        42050170,
        42050171,
        42050172,
        42050173,
        42050174,
        42050175,
        42050176,
        42050177,
        42050178,
        42050179,
        42050180,
        42050181,
        42050182,
        42050183,
        42050184,
        42050185,
        42050186,
        42050187,
        42050188,
        42050189,
        42050190,
        42050191,
        42050192,
        42050193,
        42050194,
        42050195,
        42050196,
        42050197,
        42050198,
        42050199,
        42050200,
        42050201,
        42050202,
        42050203,
        42050204,
        42050205,
        42050206,
        42050207,
        42050208,
        42050209,
        42050210
      ],
      "lever_latch_g1_it25": [
        42060168,
        42060169,
        42060170,
        42060171,
        42060172,
        42060173,
        42060174,
        42060175,
        42060176,
        42060177,
        42060178,
        42060179,
        42060180,
        42060181,
        42060182,
        42060183,
        42060184,
        42060185,
        42060186,
        42060187,
        42060188,
        42060189,
        42060190,
        42060191,
        42060192,
        42060193,
        42060194,
        42060195,
        42060196,
        42060197,
        42060198,
        42060199,
        42060200,
        42060201,
        42060202,
        42060203,
        42060204,
        42060205,
        42060206,
        42060207,
        42060208,
        42060209,
        42060210,
        42060211,
        42060212,
        42060213,
        42060214,
        42060215,
        42060216,
        42060217
      ],
      "lever_latch_g1_zero": [
        42070175,
        42070176,
        42070177,
        42070178,
        42070179,
        42070180,
        42070181,
        42070182,
        42070183,
        42070184,
        42070185,
        42070186,
        42070187,
        42070188,
        42070189,
        42070190,
        42070191,
        42070192,
        42070193,
        42070194,
        42070195,
        42070196,
        42070197,
        42070198,
        42070199,
        42070200,
        42070201,
        42070202,
        42070203,
        42070204,
        42070205,
        42070206,
        42070207,
        42070208,
        42070209,
        42070210,
        42070211,
        42070212,
        42070213,
        42070214,
        42070215,
        42070216,
        42070217,
        42070218,
        42070219,
        42070220,
        42070221,
        42070222,
        42070223,
        42070224
      ]
    }
  },
  "git": {
    "commit": "293002bf0bf7d576c75f2948678984ff963348ed",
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
  "started_at": "2026-12-13T23:30:14+00:00",
  "ended_at": "2026-12-13T23:34:41+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "nist_arena/hbench_suite_g1.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "examples/kinema_nist_g1",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 400,
    "wall_s": 266.422,
    "trials_per_s": 1.501
  }
}
```
</details>
