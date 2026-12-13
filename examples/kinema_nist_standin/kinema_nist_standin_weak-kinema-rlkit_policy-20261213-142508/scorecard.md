# Humanoid benchmark — kinema_nist_standin_weak

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_standin_weak · Run: kinema_nist_standin_weak-kinema-rlkit_policy-20261213-142508 · Date: 2026-12-13T22:25:08+00:00

200/200 reproduced exactly (n=200)

## Overall score

26.0% [mean Wilson bounds 23.5%, 31.9%] (n=4 measured tasks; n=200 trials; n=4 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

26.0% [mean Wilson bounds 23.5%, 31.9%] (n=4 measured tasks; n=200 trials; n=4 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| lever_latch | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.32 (0.28–0.34; n=50) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| cabinet | n=50 | 4.0% [1.1%, 13.5%] (n=50) | 1.46 (1.46–1.46; n=2) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| door | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 148 (n=200 trials) |


## Failure gallery

148 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.085 (p99 max 0.226) | 1.539 | 620 vs 50.0 required | 12.4× | n=50 |
| lever_latch | 0.095 (p99 max 0.437) | 1.523 | 620 vs 50.0 required | 12.4× | n=50 |
| cabinet | 0.088 (p99 max 0.249) | 1.638 | 585 vs 50.0 required | 11.7× | n=50 |
| door | 0.081 (p99 max 0.277) | 1.562 | 611 vs 50.0 required | 12.2× | n=50 |

Run throughput: 6.985 trials/s with 4 worker(s), 200 trials in 28.633 s.


<details><summary>Per-trial observations (n=200)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 7000023 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 7000024 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 7000021 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 7000022 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 7000027 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 7000028 | false | timeout | 5.00 (n=1) | cc72d141e5f2 | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 7000025 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 7000026 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 7000032 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 7000031 | false | timeout | 5.00 (n=1) | bf51e2de60a6 | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 7000029 | false | timeout | 5.00 (n=1) | fb2134c65577 | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 7000030 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 7000033 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 7000034 | false | timeout | 5.00 (n=1) | ad87f89e3ca2 | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 7000036 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 7000035 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 7000037 | false | timeout | 5.00 (n=1) | 43a2d72ee34a | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 7000038 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 7000039 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 7000040 | false | timeout | 5.00 (n=1) | 8618ef86d30f | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 7000041 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 7000042 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 7000043 | false | timeout | 5.00 (n=1) | bc639a5ec8d2 | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 7000044 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 7000045 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 7000046 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 7000048 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 7000047 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 7000049 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 7000050 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 7000051 | false | timeout | 5.00 (n=1) | 3407a54f5291 | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 7000052 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 7000053 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 7000054 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 7000055 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 7000056 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 7000057 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 7000058 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 7000059 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 7000060 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 7000061 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 7000062 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 7000063 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 7000064 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 7000065 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 7000066 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 7000068 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_047.svg](videos/drawer_047.svg) |
| drawer | 7000067 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_046.svg](videos/drawer_046.svg) |
| lever_latch | 7010028 | true | — | 0.28 (n=1) | 15801cef2b3a | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 7010029 | true | — | 0.30 (n=1) | 248e087d07cc | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| lever_latch | 7010030 | true | — | 0.28 (n=1) | c0676c4c4b9f | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| lever_latch | 7010031 | true | — | 0.28 (n=1) | 655c64ba5d79 | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| drawer | 7000069 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_048.svg](videos/drawer_048.svg) |
| drawer | 7000070 | false | timeout | 5.00 (n=1) | 93084a518e5f | [videos/drawer_049.svg](videos/drawer_049.svg) |
| lever_latch | 7010032 | true | — | 0.28 (n=1) | 392845ffe78c | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 7010033 | true | — | 0.32 (n=1) | aa48c8d8932e | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 7010036 | true | — | 0.30 (n=1) | bf889bc0dba9 | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 7010037 | true | — | 0.28 (n=1) | ae3cde79d365 | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 7010034 | true | — | 0.26 (n=1) | 72390dfe638b | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 7010038 | true | — | 0.38 (n=1) | 4d8d0fc0b0be | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 7010039 | true | — | 0.36 (n=1) | c64c3dc40819 | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 7010035 | true | — | 0.42 (n=1) | f97d375b8d3a | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 7010040 | true | — | 0.26 (n=1) | f58d7bc42cb8 | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 7010042 | true | — | 0.30 (n=1) | d098fb23cd35 | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 7010041 | true | — | 0.32 (n=1) | 3f977d6d7aee | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 7010043 | true | — | 0.30 (n=1) | 0f6380263706 | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 7010044 | true | — | 0.32 (n=1) | 2e43874eaca2 | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 7010045 | true | — | 0.28 (n=1) | 09d03860ccef | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 7010046 | true | — | 0.30 (n=1) | 8bed926fdcec | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 7010047 | true | — | 0.38 (n=1) | 8d02bcb59733 | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 7010048 | true | — | 0.44 (n=1) | 6161d27d1afa | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 7010049 | true | — | 0.28 (n=1) | a2814052f958 | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 7010050 | true | — | 0.32 (n=1) | 33241dad237f | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 7010051 | true | — | 0.34 (n=1) | 5625666c160d | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 7010052 | true | — | 0.32 (n=1) | c404ba9991a0 | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 7010053 | true | — | 0.30 (n=1) | ce4932153795 | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 7010054 | true | — | 0.32 (n=1) | 1736e9184f70 | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 7010055 | true | — | 0.26 (n=1) | 172d64246a8a | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 7010056 | true | — | 0.28 (n=1) | 0756438d9435 | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 7010058 | true | — | 0.36 (n=1) | 815bbd772393 | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 7010057 | true | — | 0.48 (n=1) | 50bbf6a3e365 | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 7010059 | true | — | 0.32 (n=1) | 71663b9d0823 | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 7010060 | true | — | 0.34 (n=1) | 07f0482e6e6e | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 7010062 | true | — | 0.28 (n=1) | 149346649de9 | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 7010061 | true | — | 0.30 (n=1) | ae4fae7aef3c | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 7010063 | true | — | 0.42 (n=1) | 18bb249b3910 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 7010064 | true | — | 0.36 (n=1) | 8d7942f1c49d | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 7010066 | true | — | 0.34 (n=1) | 4c41b0bcc6d7 | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 7010065 | true | — | 0.34 (n=1) | 64296f05ea58 | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 7010067 | true | — | 0.28 (n=1) | 9aa24a8d8db6 | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 7010068 | true | — | 0.32 (n=1) | 69ff92f0442c | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 7010069 | true | — | 0.34 (n=1) | f9f6f6bd8cbd | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 7010070 | true | — | 0.30 (n=1) | fa53104a1998 | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 7010071 | true | — | 0.30 (n=1) | cab1a80dd318 | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 7010072 | true | — | 0.58 (n=1) | a47f092160a8 | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 7010073 | true | — | 0.28 (n=1) | 2f9e91f5d3e0 | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 7010074 | true | — | 0.34 (n=1) | 42100df4120d | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |
| lever_latch | 7010075 | true | — | 0.34 (n=1) | 3ef8c6efe8a0 | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 7010076 | true | — | 0.34 (n=1) | c4d262b0b72d | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| lever_latch | 7010077 | true | — | 0.34 (n=1) | 37c4f39d32d6 | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |
| cabinet | 7020035 | false | timeout | 4.00 (n=1) | bda7c1ed4422 | [videos/cabinet_000.svg](videos/cabinet_000.svg) |
| cabinet | 7020036 | false | timeout | 4.00 (n=1) | ac70173a0224 | [videos/cabinet_001.svg](videos/cabinet_001.svg) |
| cabinet | 7020037 | false | timeout | 4.00 (n=1) | 962fcd14f0b6 | [videos/cabinet_002.svg](videos/cabinet_002.svg) |
| cabinet | 7020038 | false | timeout | 4.00 (n=1) | bda7c1ed4422 | [videos/cabinet_003.svg](videos/cabinet_003.svg) |
| cabinet | 7020039 | false | timeout | 4.00 (n=1) | 2cdb4ff1ba17 | [videos/cabinet_004.svg](videos/cabinet_004.svg) |
| cabinet | 7020040 | false | timeout | 4.00 (n=1) | 8173d31284fc | [videos/cabinet_005.svg](videos/cabinet_005.svg) |
| cabinet | 7020041 | false | timeout | 4.00 (n=1) | f9b01d65c2c1 | [videos/cabinet_006.svg](videos/cabinet_006.svg) |
| cabinet | 7020042 | false | timeout | 4.00 (n=1) | e01d43232cc0 | [videos/cabinet_007.svg](videos/cabinet_007.svg) |
| cabinet | 7020043 | true | — | 1.46 (n=1) | db48ef64b5fc | [videos/cabinet_008.svg](videos/cabinet_008.svg) |
| cabinet | 7020044 | false | timeout | 4.00 (n=1) | 108761eb31cb | [videos/cabinet_009.svg](videos/cabinet_009.svg) |
| cabinet | 7020046 | false | timeout | 4.00 (n=1) | 6090392ac12b | [videos/cabinet_011.svg](videos/cabinet_011.svg) |
| cabinet | 7020045 | false | timeout | 4.00 (n=1) | 9cdebec017c6 | [videos/cabinet_010.svg](videos/cabinet_010.svg) |
| cabinet | 7020047 | false | timeout | 4.00 (n=1) | 6b58368f80de | [videos/cabinet_012.svg](videos/cabinet_012.svg) |
| cabinet | 7020048 | false | timeout | 4.00 (n=1) | 3201d57d9d6f | [videos/cabinet_013.svg](videos/cabinet_013.svg) |
| cabinet | 7020049 | false | timeout | 4.00 (n=1) | 051e4d768c06 | [videos/cabinet_014.svg](videos/cabinet_014.svg) |
| cabinet | 7020050 | false | timeout | 4.00 (n=1) | 7e0822a26a39 | [videos/cabinet_015.svg](videos/cabinet_015.svg) |
| cabinet | 7020051 | false | timeout | 4.00 (n=1) | a38786f9afa2 | [videos/cabinet_016.svg](videos/cabinet_016.svg) |
| cabinet | 7020052 | false | timeout | 4.00 (n=1) | 5ec4d8c3c5ee | [videos/cabinet_017.svg](videos/cabinet_017.svg) |
| cabinet | 7020054 | false | timeout | 4.00 (n=1) | f8a051dd9bd4 | [videos/cabinet_019.svg](videos/cabinet_019.svg) |
| cabinet | 7020053 | false | timeout | 4.00 (n=1) | 4bd4b90d2dd5 | [videos/cabinet_018.svg](videos/cabinet_018.svg) |
| cabinet | 7020055 | false | timeout | 4.00 (n=1) | 7ee71d2418c4 | [videos/cabinet_020.svg](videos/cabinet_020.svg) |
| cabinet | 7020056 | false | timeout | 4.00 (n=1) | f5d774feb7b8 | [videos/cabinet_021.svg](videos/cabinet_021.svg) |
| cabinet | 7020058 | false | timeout | 4.00 (n=1) | 1c45716da6df | [videos/cabinet_023.svg](videos/cabinet_023.svg) |
| cabinet | 7020057 | false | timeout | 4.00 (n=1) | 6eb065aeadc6 | [videos/cabinet_022.svg](videos/cabinet_022.svg) |
| cabinet | 7020059 | false | timeout | 4.00 (n=1) | bda7c1ed4422 | [videos/cabinet_024.svg](videos/cabinet_024.svg) |
| cabinet | 7020060 | false | timeout | 4.00 (n=1) | 41f6dd70e55e | [videos/cabinet_025.svg](videos/cabinet_025.svg) |
| cabinet | 7020061 | false | timeout | 4.00 (n=1) | 615c9f5de4ed | [videos/cabinet_026.svg](videos/cabinet_026.svg) |
| cabinet | 7020062 | false | timeout | 4.00 (n=1) | 59b4e4ebefbb | [videos/cabinet_027.svg](videos/cabinet_027.svg) |
| cabinet | 7020063 | false | timeout | 4.00 (n=1) | 5317e5c8efb5 | [videos/cabinet_028.svg](videos/cabinet_028.svg) |
| cabinet | 7020064 | false | timeout | 4.00 (n=1) | 2cb43d833793 | [videos/cabinet_029.svg](videos/cabinet_029.svg) |
| cabinet | 7020065 | false | timeout | 4.00 (n=1) | a38786f9afa2 | [videos/cabinet_030.svg](videos/cabinet_030.svg) |
| cabinet | 7020066 | false | timeout | 4.00 (n=1) | 5317e5c8efb5 | [videos/cabinet_031.svg](videos/cabinet_031.svg) |
| cabinet | 7020067 | false | timeout | 4.00 (n=1) | 615c9f5de4ed | [videos/cabinet_032.svg](videos/cabinet_032.svg) |
| cabinet | 7020068 | false | timeout | 4.00 (n=1) | 9c08028dd439 | [videos/cabinet_033.svg](videos/cabinet_033.svg) |
| cabinet | 7020069 | false | timeout | 4.00 (n=1) | dfea0a6f67b1 | [videos/cabinet_034.svg](videos/cabinet_034.svg) |
| cabinet | 7020070 | false | timeout | 4.00 (n=1) | e733f70e416c | [videos/cabinet_035.svg](videos/cabinet_035.svg) |
| cabinet | 7020071 | false | timeout | 4.00 (n=1) | a505906239c1 | [videos/cabinet_036.svg](videos/cabinet_036.svg) |
| cabinet | 7020072 | true | — | 1.46 (n=1) | cd8169a7a398 | [videos/cabinet_037.svg](videos/cabinet_037.svg) |
| cabinet | 7020074 | false | timeout | 4.00 (n=1) | c5cc8f5b1a16 | [videos/cabinet_039.svg](videos/cabinet_039.svg) |
| cabinet | 7020073 | false | timeout | 4.00 (n=1) | 285443d57e66 | [videos/cabinet_038.svg](videos/cabinet_038.svg) |
| cabinet | 7020075 | false | timeout | 4.00 (n=1) | e01d43232cc0 | [videos/cabinet_040.svg](videos/cabinet_040.svg) |
| cabinet | 7020076 | false | timeout | 4.00 (n=1) | a38786f9afa2 | [videos/cabinet_041.svg](videos/cabinet_041.svg) |
| cabinet | 7020077 | false | timeout | 4.00 (n=1) | 5f81a3e580aa | [videos/cabinet_042.svg](videos/cabinet_042.svg) |
| cabinet | 7020078 | false | timeout | 4.00 (n=1) | 3bd213570c88 | [videos/cabinet_043.svg](videos/cabinet_043.svg) |
| cabinet | 7020079 | false | timeout | 4.00 (n=1) | 8036efb560b9 | [videos/cabinet_044.svg](videos/cabinet_044.svg) |
| cabinet | 7020080 | false | timeout | 4.00 (n=1) | 22f8ff0398ab | [videos/cabinet_045.svg](videos/cabinet_045.svg) |
| cabinet | 7020081 | false | timeout | 4.00 (n=1) | 07561765ad10 | [videos/cabinet_046.svg](videos/cabinet_046.svg) |
| cabinet | 7020082 | false | timeout | 4.00 (n=1) | d9578325a48d | [videos/cabinet_047.svg](videos/cabinet_047.svg) |
| cabinet | 7020083 | false | timeout | 4.00 (n=1) | f4589e629673 | [videos/cabinet_048.svg](videos/cabinet_048.svg) |
| cabinet | 7020084 | false | timeout | 4.00 (n=1) | 65c14887b9d1 | [videos/cabinet_049.svg](videos/cabinet_049.svg) |
| door | 7030042 | false | timeout | 5.00 (n=1) | eb6baeb50af0 | [videos/door_000.svg](videos/door_000.svg) |
| door | 7030043 | false | timeout | 5.00 (n=1) | 891e19be149d | [videos/door_001.svg](videos/door_001.svg) |
| door | 7030044 | false | timeout | 5.00 (n=1) | c7b3e85af4fb | [videos/door_002.svg](videos/door_002.svg) |
| door | 7030045 | false | timeout | 5.00 (n=1) | dffd12fddbfc | [videos/door_003.svg](videos/door_003.svg) |
| door | 7030046 | false | timeout | 5.00 (n=1) | 598ec27b6fc2 | [videos/door_004.svg](videos/door_004.svg) |
| door | 7030047 | false | timeout | 5.00 (n=1) | 6099ae1a1064 | [videos/door_005.svg](videos/door_005.svg) |
| door | 7030048 | false | timeout | 5.00 (n=1) | 8647e2251b77 | [videos/door_006.svg](videos/door_006.svg) |
| door | 7030049 | false | timeout | 5.00 (n=1) | dbb5789f7666 | [videos/door_007.svg](videos/door_007.svg) |
| door | 7030050 | false | timeout | 5.00 (n=1) | 9881595c46ec | [videos/door_008.svg](videos/door_008.svg) |
| door | 7030051 | false | timeout | 5.00 (n=1) | c25a02c9d07c | [videos/door_009.svg](videos/door_009.svg) |
| door | 7030052 | false | timeout | 5.00 (n=1) | 40871dc14b23 | [videos/door_010.svg](videos/door_010.svg) |
| door | 7030053 | false | timeout | 5.00 (n=1) | 5d1db9143746 | [videos/door_011.svg](videos/door_011.svg) |
| door | 7030054 | false | timeout | 5.00 (n=1) | 6f92eecc72d3 | [videos/door_012.svg](videos/door_012.svg) |
| door | 7030055 | false | timeout | 5.00 (n=1) | a7f00ae9e737 | [videos/door_013.svg](videos/door_013.svg) |
| door | 7030056 | false | timeout | 5.00 (n=1) | 849f9bae2bf8 | [videos/door_014.svg](videos/door_014.svg) |
| door | 7030057 | false | timeout | 5.00 (n=1) | b0eda2fcf146 | [videos/door_015.svg](videos/door_015.svg) |
| door | 7030058 | false | timeout | 5.00 (n=1) | a81cd664bcfd | [videos/door_016.svg](videos/door_016.svg) |
| door | 7030059 | false | timeout | 5.00 (n=1) | 3403cb96a993 | [videos/door_017.svg](videos/door_017.svg) |
| door | 7030060 | false | timeout | 5.00 (n=1) | 14b3e6aad7af | [videos/door_018.svg](videos/door_018.svg) |
| door | 7030061 | false | timeout | 5.00 (n=1) | 2490aed96668 | [videos/door_019.svg](videos/door_019.svg) |
| door | 7030062 | false | timeout | 5.00 (n=1) | 80a008406d11 | [videos/door_020.svg](videos/door_020.svg) |
| door | 7030063 | false | timeout | 5.00 (n=1) | a2f23ec43b1d | [videos/door_021.svg](videos/door_021.svg) |
| door | 7030064 | false | timeout | 5.00 (n=1) | 28453ca0e6f4 | [videos/door_022.svg](videos/door_022.svg) |
| door | 7030065 | false | timeout | 5.00 (n=1) | aa6109a3c700 | [videos/door_023.svg](videos/door_023.svg) |
| door | 7030066 | false | timeout | 5.00 (n=1) | 4d39f126249c | [videos/door_024.svg](videos/door_024.svg) |
| door | 7030067 | false | timeout | 5.00 (n=1) | 232e2a8d663e | [videos/door_025.svg](videos/door_025.svg) |
| door | 7030068 | false | timeout | 5.00 (n=1) | 733b84e36392 | [videos/door_026.svg](videos/door_026.svg) |
| door | 7030069 | false | timeout | 5.00 (n=1) | 84e11a7134d6 | [videos/door_027.svg](videos/door_027.svg) |
| door | 7030070 | false | timeout | 5.00 (n=1) | b40affce1fbb | [videos/door_028.svg](videos/door_028.svg) |
| door | 7030071 | false | timeout | 5.00 (n=1) | 415223cea435 | [videos/door_029.svg](videos/door_029.svg) |
| door | 7030072 | false | timeout | 5.00 (n=1) | 12eb2c81bf74 | [videos/door_030.svg](videos/door_030.svg) |
| door | 7030073 | false | timeout | 5.00 (n=1) | 147f6444e4c1 | [videos/door_031.svg](videos/door_031.svg) |
| door | 7030074 | false | timeout | 5.00 (n=1) | 7f2a83772bc6 | [videos/door_032.svg](videos/door_032.svg) |
| door | 7030075 | false | timeout | 5.00 (n=1) | fbe45ce95be3 | [videos/door_033.svg](videos/door_033.svg) |
| door | 7030076 | false | timeout | 5.00 (n=1) | 90558a2db0a7 | [videos/door_034.svg](videos/door_034.svg) |
| door | 7030077 | false | timeout | 5.00 (n=1) | 5c39d2a33c1d | [videos/door_035.svg](videos/door_035.svg) |
| door | 7030078 | false | timeout | 5.00 (n=1) | b23f2b31c841 | [videos/door_036.svg](videos/door_036.svg) |
| door | 7030079 | false | timeout | 5.00 (n=1) | 481c9bd83432 | [videos/door_037.svg](videos/door_037.svg) |
| door | 7030080 | false | timeout | 5.00 (n=1) | e58a05ac1b71 | [videos/door_038.svg](videos/door_038.svg) |
| door | 7030081 | false | timeout | 5.00 (n=1) | 09cf0e8de314 | [videos/door_039.svg](videos/door_039.svg) |
| door | 7030082 | false | timeout | 5.00 (n=1) | 765dcf9cc6b5 | [videos/door_040.svg](videos/door_040.svg) |
| door | 7030083 | false | timeout | 5.00 (n=1) | 868ee8bec57d | [videos/door_041.svg](videos/door_041.svg) |
| door | 7030084 | false | timeout | 5.00 (n=1) | ea3836bb9866 | [videos/door_042.svg](videos/door_042.svg) |
| door | 7030085 | false | timeout | 5.00 (n=1) | 900aee51e354 | [videos/door_043.svg](videos/door_043.svg) |
| door | 7030086 | false | timeout | 5.00 (n=1) | 849950ac4777 | [videos/door_044.svg](videos/door_044.svg) |
| door | 7030087 | false | timeout | 5.00 (n=1) | e463f63dad5c | [videos/door_045.svg](videos/door_045.svg) |
| door | 7030088 | false | timeout | 5.00 (n=1) | cc79a66bbee1 | [videos/door_046.svg](videos/door_046.svg) |
| door | 7030089 | false | timeout | 5.00 (n=1) | 3dde78ebdc63 | [videos/door_047.svg](videos/door_047.svg) |
| door | 7030090 | false | timeout | 5.00 (n=1) | 904ca51d0e8f | [videos/door_048.svg](videos/door_048.svg) |
| door | 7030091 | false | timeout | 5.00 (n=1) | 2ce2a680dc43 | [videos/door_049.svg](videos/door_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_standin_weak.yaml --adapter kinema --workers 4 --out examples/kinema_nist_standin -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_standin_weak-kinema-rlkit_policy-20261213-142508",
  "suite": {
    "name": "kinema_nist_standin_weak",
    "path": "suites/kinema_nist_standin_weak.yaml",
    "sha256": "1e78ed97136aaf628cb7ca64ec344353ed4a60da6d014f691fa59196cffff04c",
    "n_tasks": 4,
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
    "base_seed": 7,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "drawer": [
        7000021,
        7000022,
        7000023,
        7000024,
        7000025,
        7000026,
        7000027,
        7000028,
        7000029,
        7000030,
        7000031,
        7000032,
        7000033,
        7000034,
        7000035,
        7000036,
        7000037,
        7000038,
        7000039,
        7000040,
        7000041,
        7000042,
        7000043,
        7000044,
        7000045,
        7000046,
        7000047,
        7000048,
        7000049,
        7000050,
        7000051,
        7000052,
        7000053,
        7000054,
        7000055,
        7000056,
        7000057,
        7000058,
        7000059,
        7000060,
        7000061,
        7000062,
        7000063,
        7000064,
        7000065,
        7000066,
        7000067,
        7000068,
        7000069,
        7000070
      ],
      "lever_latch": [
        7010028,
        7010029,
        7010030,
        7010031,
        7010032,
        7010033,
        7010034,
        7010035,
        7010036,
        7010037,
        7010038,
        7010039,
        7010040,
        7010041,
        7010042,
        7010043,
        7010044,
        7010045,
        7010046,
        7010047,
        7010048,
        7010049,
        7010050,
        7010051,
        7010052,
        7010053,
        7010054,
        7010055,
        7010056,
        7010057,
        7010058,
        7010059,
        7010060,
        7010061,
        7010062,
        7010063,
        7010064,
        7010065,
        7010066,
        7010067,
        7010068,
        7010069,
        7010070,
        7010071,
        7010072,
        7010073,
        7010074,
        7010075,
        7010076,
        7010077
      ],
      "cabinet": [
        7020035,
        7020036,
        7020037,
        7020038,
        7020039,
        7020040,
        7020041,
        7020042,
        7020043,
        7020044,
        7020045,
        7020046,
        7020047,
        7020048,
        7020049,
        7020050,
        7020051,
        7020052,
        7020053,
        7020054,
        7020055,
        7020056,
        7020057,
        7020058,
        7020059,
        7020060,
        7020061,
        7020062,
        7020063,
        7020064,
        7020065,
        7020066,
        7020067,
        7020068,
        7020069,
        7020070,
        7020071,
        7020072,
        7020073,
        7020074,
        7020075,
        7020076,
        7020077,
        7020078,
        7020079,
        7020080,
        7020081,
        7020082,
        7020083,
        7020084
      ],
      "door": [
        7030042,
        7030043,
        7030044,
        7030045,
        7030046,
        7030047,
        7030048,
        7030049,
        7030050,
        7030051,
        7030052,
        7030053,
        7030054,
        7030055,
        7030056,
        7030057,
        7030058,
        7030059,
        7030060,
        7030061,
        7030062,
        7030063,
        7030064,
        7030065,
        7030066,
        7030067,
        7030068,
        7030069,
        7030070,
        7030071,
        7030072,
        7030073,
        7030074,
        7030075,
        7030076,
        7030077,
        7030078,
        7030079,
        7030080,
        7030081,
        7030082,
        7030083,
        7030084,
        7030085,
        7030086,
        7030087,
        7030088,
        7030089,
        7030090,
        7030091
      ]
    }
  },
  "git": {
    "commit": "092df903f949cfbbfea68b1619df695ea7e74cd9",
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
  "started_at": "2026-12-13T22:25:08+00:00",
  "ended_at": "2026-12-13T22:25:37+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_standin_weak.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "examples/kinema_nist_standin",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 200,
    "wall_s": 28.633,
    "trials_per_s": 6.985
  }
}
```
</details>
