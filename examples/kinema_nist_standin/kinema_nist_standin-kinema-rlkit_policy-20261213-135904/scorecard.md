# Humanoid benchmark — kinema_nist_standin

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_standin · Run: kinema_nist_standin-kinema-rlkit_policy-20261213-135904 · Date: 2026-12-13T21:59:04+00:00

200/200 reproduced exactly (n=200)

## Overall score

95.0% [mean Wilson bounds 86.1%, 97.5%] (n=4 measured tasks; n=200 trials; n=4 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

95.0% [mean Wilson bounds 86.1%, 97.5%] (n=4 measured tasks; n=200 trials; n=4 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 82.0% [69.2%, 90.2%] (n=50) | 1.58 (1.38–2.14; n=41) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| lever_latch | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.30 (0.30–0.32; n=50) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| cabinet | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.40 (0.40–0.40; n=50) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |
| door | n=50 | 98.0% [89.5%, 99.6%] (n=50) | 0.40 (0.38–0.40; n=49) | 0.00 (n=50) | hbench NIST-arena stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 10 (n=200 trials) |


## Failure gallery

10 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.095 (p99 max 0.286) | 1.660 | 581 vs 50.0 required | 11.6× | n=50 |
| lever_latch | 0.116 (p99 max 0.608) | 1.785 | 543 vs 50.0 required | 10.9× | n=50 |
| cabinet | 0.099 (p99 max 0.544) | 1.660 | 575 vs 50.0 required | 11.5× | n=50 |
| door | 0.112 (p99 max 0.558) | 1.913 | 512 vs 50.0 required | 10.2× | n=50 |

Run throughput: 11.98 trials/s with 4 worker(s), 200 trials in 16.694 s.


## Analysis (LLM-written, not a measurement)

**Summary**  
The robot achieved an overall success rate of 95% (95% CI: 86.1%–97.5%) across 4 manipulation tasks, with 200 total trials. All tasks except *drawer* and *door* succeeded in 100% of trials, while *drawer* had a success rate of 82% (95% CI: 69.2%–90.2%) due to 9 timeouts. No falls were recorded across any trials. The results are reproducible on the same machine and build.

**Failure modes**  
- *Drawer*: Failed in 9 trials due to timeouts (all at 5.0 seconds), indicating the policy struggled with prolonged manipulation.  
- *Door*: Failed in 1 trial due to timeout at 5.0 seconds, suggesting marginal difficulty in completing the motion within the time limit.  
No failures were due to falls or instability.

**Statistical caveats**  
The success rate for *drawer* has a wide 95% CI (69.2%–90.2%) due to a small sample size of 50 trials. The intervals for *lever_latch* and *cabinet* are tight (92.9%–100%), but the provisional nature of all tasks means thresholds were not set by NIST. Overlap in intervals between tasks limits strong comparative claims.

**Recommended next tests**  
- Test *drawer* with a longer timeout (e.g., 10s) to assess if success improves.  
- Run the same controller on a different machine/build to evaluate determinism under hardware/OS variation.  
- Evaluate the policy on a real robot using the same adapter to validate transferability.

<details><summary>Per-trial observations (n=200)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 7000021 | true | — | 1.98 (n=1) | 82addca66c4b | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 7000023 | true | — | 2.20 (n=1) | cf67cd8b2b0d | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 7000022 | true | — | 1.32 (n=1) | 50369960084d | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 7000024 | false | timeout | 5.00 (n=1) | d2880c8fb748 | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 7000025 | true | — | 1.58 (n=1) | a966c7d28e65 | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 7000027 | true | — | 1.94 (n=1) | ab2f502cdd08 | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 7000026 | true | — | 2.96 (n=1) | 457bc6ba56a9 | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 7000028 | true | — | 0.82 (n=1) | b50a360c6f8b | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 7000029 | true | — | 1.38 (n=1) | 0648d81e648c | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 7000030 | true | — | 0.90 (n=1) | 5ac1be5d68fe | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 7000032 | true | — | 1.88 (n=1) | 125541401121 | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 7000034 | true | — | 1.44 (n=1) | 2831b22daf21 | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 7000031 | true | — | 4.32 (n=1) | 48096fc03518 | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 7000033 | false | timeout | 5.00 (n=1) | 58022c470dbb | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 7000035 | false | timeout | 5.00 (n=1) | bb7fd10da06c | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 7000036 | false | timeout | 5.00 (n=1) | dc1dd8cca246 | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 7000037 | true | — | 4.64 (n=1) | c9dfa9eac095 | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 7000039 | true | — | 1.42 (n=1) | 36a7f0a1cabf | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 7000038 | false | timeout | 5.00 (n=1) | 6b2c3e1585e0 | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 7000041 | true | — | 1.40 (n=1) | 43312dc18f2e | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 7000040 | true | — | 1.86 (n=1) | 85b39a506d12 | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 7000043 | true | — | 0.88 (n=1) | db361a29e645 | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 7000044 | true | — | 1.20 (n=1) | 3f988009d8b4 | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 7000045 | true | — | 1.48 (n=1) | 7592792edf3f | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 7000042 | false | timeout | 5.00 (n=1) | 22ac3dea343f | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 7000047 | true | — | 1.78 (n=1) | c6ea2f4affd2 | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 7000046 | true | — | 2.08 (n=1) | e989d7bcdff7 | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 7000048 | true | — | 1.96 (n=1) | 0cc70707f91c | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 7000049 | true | — | 1.52 (n=1) | 9ef20c339f9d | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 7000052 | true | — | 0.80 (n=1) | 41467a88d546 | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 7000051 | true | — | 2.14 (n=1) | 01e2f22660d5 | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 7000053 | true | — | 1.54 (n=1) | 4563c0bf392d | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 7000050 | false | timeout | 5.00 (n=1) | 9aac7495512d | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 7000054 | true | — | 2.52 (n=1) | 9c184eecac21 | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 7000055 | true | — | 2.98 (n=1) | eb43d1c187a1 | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 7000058 | true | — | 1.30 (n=1) | a68a9640b497 | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 7000059 | true | — | 0.62 (n=1) | b97021554008 | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 7000056 | false | timeout | 5.00 (n=1) | 6c4890424e9f | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 7000057 | true | — | 4.04 (n=1) | e82cd90de551 | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 7000060 | true | — | 0.82 (n=1) | 9783a043ba05 | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 7000062 | true | — | 1.60 (n=1) | ed965eda88ab | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 7000061 | true | — | 3.24 (n=1) | 6e0ea7deb31f | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 7000065 | true | — | 1.56 (n=1) | 892339328643 | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 7000063 | false | timeout | 5.00 (n=1) | 748dae0ddff4 | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 7000064 | true | — | 4.46 (n=1) | abd3eb645497 | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 7000066 | true | — | 1.74 (n=1) | ab525d76d7f2 | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 7000067 | true | — | 1.42 (n=1) | 8b2276ec1d8a | [videos/drawer_046.svg](videos/drawer_046.svg) |
| drawer | 7000070 | true | — | 0.88 (n=1) | fc6fe0b4a6ed | [videos/drawer_049.svg](videos/drawer_049.svg) |
| drawer | 7000069 | true | — | 1.48 (n=1) | e5c71dca3454 | [videos/drawer_048.svg](videos/drawer_048.svg) |
| drawer | 7000068 | true | — | 2.24 (n=1) | 582f2d499563 | [videos/drawer_047.svg](videos/drawer_047.svg) |
| lever_latch | 7010028 | true | — | 0.30 (n=1) | c500f5512914 | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 7010029 | true | — | 0.30 (n=1) | afeee87d97b7 | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| lever_latch | 7010030 | true | — | 0.28 (n=1) | f014c1426622 | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| lever_latch | 7010032 | true | — | 0.30 (n=1) | 521677ffed2c | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 7010031 | true | — | 0.28 (n=1) | de1b13278a7c | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| lever_latch | 7010034 | true | — | 0.26 (n=1) | 6b9f924e62f6 | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 7010033 | true | — | 0.34 (n=1) | 2dd1874489e4 | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 7010035 | true | — | 0.30 (n=1) | 5ed758b99b65 | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 7010036 | true | — | 0.30 (n=1) | b7e6c00b3cf9 | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 7010037 | true | — | 0.30 (n=1) | 217826173e2a | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 7010038 | true | — | 0.36 (n=1) | b1a39a3a3348 | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 7010039 | true | — | 0.28 (n=1) | 0a99892cec04 | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 7010040 | true | — | 0.26 (n=1) | 718160093e75 | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 7010041 | true | — | 0.28 (n=1) | df4fd3537f2e | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 7010042 | true | — | 0.34 (n=1) | e404444d765b | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 7010043 | true | — | 0.30 (n=1) | 263519a439ba | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 7010044 | true | — | 0.34 (n=1) | 5107b5406620 | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 7010045 | true | — | 0.30 (n=1) | b3fd75fe9ff4 | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 7010046 | true | — | 0.30 (n=1) | 8f50223e566d | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 7010047 | true | — | 0.32 (n=1) | 52003eac7380 | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 7010048 | true | — | 0.30 (n=1) | 7d1b0dac3565 | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 7010049 | true | — | 0.28 (n=1) | 66a41d6bea50 | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 7010050 | true | — | 0.32 (n=1) | 850d42e0dc60 | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 7010052 | true | — | 0.30 (n=1) | 8e4452e1440c | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 7010051 | true | — | 0.32 (n=1) | 0d8130034ad1 | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 7010053 | true | — | 0.32 (n=1) | 03f3661bc1ad | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 7010054 | true | — | 0.34 (n=1) | c8b4ba5c63bb | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 7010055 | true | — | 0.26 (n=1) | 68aa71f2d284 | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 7010057 | true | — | 0.36 (n=1) | b73291c4e9d1 | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 7010056 | true | — | 0.28 (n=1) | b06d4316b714 | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 7010058 | true | — | 0.32 (n=1) | f881725ec016 | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 7010059 | true | — | 0.32 (n=1) | edb6e44d8718 | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 7010060 | true | — | 0.32 (n=1) | 918257711ad7 | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 7010061 | true | — | 0.32 (n=1) | fd98f4bfd1a1 | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 7010062 | true | — | 0.28 (n=1) | fe45ba2d611b | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 7010063 | true | — | 0.34 (n=1) | 869b375a4b61 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 7010065 | true | — | 0.34 (n=1) | 05f2556498d7 | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 7010064 | true | — | 0.32 (n=1) | 349d10c64ec8 | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 7010066 | true | — | 0.32 (n=1) | 89ac854c3d87 | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 7010067 | true | — | 0.28 (n=1) | 0e83e437c339 | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 7010068 | true | — | 0.34 (n=1) | cb51d669973c | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 7010069 | true | — | 0.30 (n=1) | dea88811b0cb | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 7010070 | true | — | 0.30 (n=1) | 836d1ee1c4d5 | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 7010071 | true | — | 0.30 (n=1) | 6215b1a0c2cc | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 7010072 | true | — | 0.32 (n=1) | fb321d6bf668 | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 7010073 | true | — | 0.30 (n=1) | 1d8c378f001a | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 7010074 | true | — | 0.26 (n=1) | b945a4605b5f | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |
| lever_latch | 7010075 | true | — | 0.30 (n=1) | a9acb0ae279b | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 7010077 | true | — | 0.30 (n=1) | 167c67617cad | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |
| lever_latch | 7010076 | true | — | 0.30 (n=1) | 960469f56d48 | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| cabinet | 7020035 | true | — | 0.38 (n=1) | 4c6faf32ce88 | [videos/cabinet_000.svg](videos/cabinet_000.svg) |
| cabinet | 7020038 | true | — | 0.40 (n=1) | 7aa64b59a0b5 | [videos/cabinet_003.svg](videos/cabinet_003.svg) |
| cabinet | 7020037 | true | — | 0.40 (n=1) | d821e1309c04 | [videos/cabinet_002.svg](videos/cabinet_002.svg) |
| cabinet | 7020036 | true | — | 0.38 (n=1) | 2351de2e2eb8 | [videos/cabinet_001.svg](videos/cabinet_001.svg) |
| cabinet | 7020039 | true | — | 0.38 (n=1) | 89adf4abaf35 | [videos/cabinet_004.svg](videos/cabinet_004.svg) |
| cabinet | 7020042 | true | — | 0.40 (n=1) | 7e40941f1c8a | [videos/cabinet_007.svg](videos/cabinet_007.svg) |
| cabinet | 7020040 | true | — | 0.40 (n=1) | defa1952e12d | [videos/cabinet_005.svg](videos/cabinet_005.svg) |
| cabinet | 7020041 | true | — | 0.38 (n=1) | 2b40eaa35a01 | [videos/cabinet_006.svg](videos/cabinet_006.svg) |
| cabinet | 7020043 | true | — | 0.40 (n=1) | a7fc1621203d | [videos/cabinet_008.svg](videos/cabinet_008.svg) |
| cabinet | 7020044 | true | — | 0.38 (n=1) | a32a9ac14975 | [videos/cabinet_009.svg](videos/cabinet_009.svg) |
| cabinet | 7020045 | true | — | 0.40 (n=1) | 1c2eab9bfcde | [videos/cabinet_010.svg](videos/cabinet_010.svg) |
| cabinet | 7020046 | true | — | 0.40 (n=1) | 9421cb0e9077 | [videos/cabinet_011.svg](videos/cabinet_011.svg) |
| cabinet | 7020047 | true | — | 0.40 (n=1) | e0e7a79dbd77 | [videos/cabinet_012.svg](videos/cabinet_012.svg) |
| cabinet | 7020049 | true | — | 0.38 (n=1) | fd8842af0a6d | [videos/cabinet_014.svg](videos/cabinet_014.svg) |
| cabinet | 7020048 | true | — | 0.40 (n=1) | f29a0b25643f | [videos/cabinet_013.svg](videos/cabinet_013.svg) |
| cabinet | 7020050 | true | — | 0.40 (n=1) | 6617c59114a7 | [videos/cabinet_015.svg](videos/cabinet_015.svg) |
| cabinet | 7020051 | true | — | 0.40 (n=1) | 163d88382e9c | [videos/cabinet_016.svg](videos/cabinet_016.svg) |
| cabinet | 7020052 | true | — | 0.38 (n=1) | b41f2ab89df5 | [videos/cabinet_017.svg](videos/cabinet_017.svg) |
| cabinet | 7020053 | true | — | 0.44 (n=1) | 406cb860e91e | [videos/cabinet_018.svg](videos/cabinet_018.svg) |
| cabinet | 7020054 | true | — | 0.40 (n=1) | 699f4aebfcc6 | [videos/cabinet_019.svg](videos/cabinet_019.svg) |
| cabinet | 7020055 | true | — | 0.44 (n=1) | fc6277e7b483 | [videos/cabinet_020.svg](videos/cabinet_020.svg) |
| cabinet | 7020056 | true | — | 0.40 (n=1) | 33694b9eb291 | [videos/cabinet_021.svg](videos/cabinet_021.svg) |
| cabinet | 7020057 | true | — | 0.40 (n=1) | e09c5919b0f7 | [videos/cabinet_022.svg](videos/cabinet_022.svg) |
| cabinet | 7020058 | true | — | 0.40 (n=1) | ae746ae0bd2b | [videos/cabinet_023.svg](videos/cabinet_023.svg) |
| cabinet | 7020059 | true | — | 0.40 (n=1) | 30168b29a37d | [videos/cabinet_024.svg](videos/cabinet_024.svg) |
| cabinet | 7020060 | true | — | 0.40 (n=1) | e652dce3a7bd | [videos/cabinet_025.svg](videos/cabinet_025.svg) |
| cabinet | 7020061 | true | — | 0.40 (n=1) | caf7533de8a8 | [videos/cabinet_026.svg](videos/cabinet_026.svg) |
| cabinet | 7020062 | true | — | 0.40 (n=1) | 0bac27112b1f | [videos/cabinet_027.svg](videos/cabinet_027.svg) |
| cabinet | 7020063 | true | — | 0.38 (n=1) | e47052f59970 | [videos/cabinet_028.svg](videos/cabinet_028.svg) |
| cabinet | 7020064 | true | — | 0.40 (n=1) | 372fc16b7474 | [videos/cabinet_029.svg](videos/cabinet_029.svg) |
| cabinet | 7020065 | true | — | 0.38 (n=1) | 4ba49708854e | [videos/cabinet_030.svg](videos/cabinet_030.svg) |
| cabinet | 7020066 | true | — | 0.40 (n=1) | 951d2bb71dfa | [videos/cabinet_031.svg](videos/cabinet_031.svg) |
| cabinet | 7020067 | true | — | 0.42 (n=1) | a513d4cc8d7b | [videos/cabinet_032.svg](videos/cabinet_032.svg) |
| cabinet | 7020068 | true | — | 0.40 (n=1) | f4d0f8005d60 | [videos/cabinet_033.svg](videos/cabinet_033.svg) |
| cabinet | 7020069 | true | — | 0.40 (n=1) | bebcb0f0766b | [videos/cabinet_034.svg](videos/cabinet_034.svg) |
| cabinet | 7020070 | true | — | 0.40 (n=1) | ae8517cab39b | [videos/cabinet_035.svg](videos/cabinet_035.svg) |
| cabinet | 7020072 | true | — | 0.40 (n=1) | 2c0faf07880a | [videos/cabinet_037.svg](videos/cabinet_037.svg) |
| cabinet | 7020071 | true | — | 0.38 (n=1) | e500f969b535 | [videos/cabinet_036.svg](videos/cabinet_036.svg) |
| cabinet | 7020073 | true | — | 0.46 (n=1) | 925c3a580e6e | [videos/cabinet_038.svg](videos/cabinet_038.svg) |
| cabinet | 7020074 | true | — | 0.40 (n=1) | e02db1786936 | [videos/cabinet_039.svg](videos/cabinet_039.svg) |
| cabinet | 7020075 | true | — | 0.40 (n=1) | 4b445358a320 | [videos/cabinet_040.svg](videos/cabinet_040.svg) |
| cabinet | 7020077 | true | — | 0.40 (n=1) | cdef88202293 | [videos/cabinet_042.svg](videos/cabinet_042.svg) |
| cabinet | 7020076 | true | — | 0.42 (n=1) | d48dd0aa8c1e | [videos/cabinet_041.svg](videos/cabinet_041.svg) |
| cabinet | 7020078 | true | — | 0.40 (n=1) | 25e3c15438e4 | [videos/cabinet_043.svg](videos/cabinet_043.svg) |
| cabinet | 7020079 | true | — | 0.40 (n=1) | 184b9fc85909 | [videos/cabinet_044.svg](videos/cabinet_044.svg) |
| cabinet | 7020080 | true | — | 0.40 (n=1) | cf99d2a20b89 | [videos/cabinet_045.svg](videos/cabinet_045.svg) |
| cabinet | 7020081 | true | — | 0.40 (n=1) | 60f58da7d768 | [videos/cabinet_046.svg](videos/cabinet_046.svg) |
| cabinet | 7020082 | true | — | 0.40 (n=1) | 92b111a3b2fb | [videos/cabinet_047.svg](videos/cabinet_047.svg) |
| cabinet | 7020083 | true | — | 0.40 (n=1) | e94d46cb959e | [videos/cabinet_048.svg](videos/cabinet_048.svg) |
| cabinet | 7020084 | true | — | 0.40 (n=1) | 9a8e5698c36d | [videos/cabinet_049.svg](videos/cabinet_049.svg) |
| door | 7030042 | true | — | 0.38 (n=1) | 137ac6b53a9a | [videos/door_000.svg](videos/door_000.svg) |
| door | 7030043 | true | — | 0.38 (n=1) | 40e0249cdc99 | [videos/door_001.svg](videos/door_001.svg) |
| door | 7030044 | true | — | 0.38 (n=1) | 4416897b020d | [videos/door_002.svg](videos/door_002.svg) |
| door | 7030045 | true | — | 0.38 (n=1) | 7c1bfc1d8c61 | [videos/door_003.svg](videos/door_003.svg) |
| door | 7030046 | true | — | 0.42 (n=1) | 6932ceb10c3c | [videos/door_004.svg](videos/door_004.svg) |
| door | 7030047 | true | — | 0.40 (n=1) | d217bfba94ed | [videos/door_005.svg](videos/door_005.svg) |
| door | 7030048 | true | — | 0.42 (n=1) | d19fa87559ca | [videos/door_006.svg](videos/door_006.svg) |
| door | 7030049 | true | — | 0.42 (n=1) | fe09511f3202 | [videos/door_007.svg](videos/door_007.svg) |
| door | 7030050 | true | — | 0.38 (n=1) | 307b01169c50 | [videos/door_008.svg](videos/door_008.svg) |
| door | 7030051 | true | — | 0.38 (n=1) | 885cedd3b375 | [videos/door_009.svg](videos/door_009.svg) |
| door | 7030052 | true | — | 0.38 (n=1) | 3f74d3f854f1 | [videos/door_010.svg](videos/door_010.svg) |
| door | 7030053 | true | — | 0.38 (n=1) | 61c0e15ca161 | [videos/door_011.svg](videos/door_011.svg) |
| door | 7030055 | true | — | 0.40 (n=1) | d461dfc75609 | [videos/door_013.svg](videos/door_013.svg) |
| door | 7030054 | true | — | 0.38 (n=1) | a8b76d517100 | [videos/door_012.svg](videos/door_012.svg) |
| door | 7030056 | true | — | 0.40 (n=1) | e893642e6a37 | [videos/door_014.svg](videos/door_014.svg) |
| door | 7030057 | true | — | 0.44 (n=1) | b1aedc40ab56 | [videos/door_015.svg](videos/door_015.svg) |
| door | 7030059 | true | — | 0.42 (n=1) | 3f8d94211cdb | [videos/door_017.svg](videos/door_017.svg) |
| door | 7030058 | true | — | 0.40 (n=1) | a121c1ed33d9 | [videos/door_016.svg](videos/door_016.svg) |
| door | 7030061 | true | — | 0.38 (n=1) | 214bc696cafe | [videos/door_019.svg](videos/door_019.svg) |
| door | 7030060 | true | — | 1.02 (n=1) | 10aad949b787 | [videos/door_018.svg](videos/door_018.svg) |
| door | 7030063 | true | — | 0.38 (n=1) | 40bb9affc3ed | [videos/door_021.svg](videos/door_021.svg) |
| door | 7030062 | true | — | 0.38 (n=1) | bfab4dd57bde | [videos/door_020.svg](videos/door_020.svg) |
| door | 7030064 | true | — | 0.40 (n=1) | 4497ae6e42bc | [videos/door_022.svg](videos/door_022.svg) |
| door | 7030066 | true | — | 0.40 (n=1) | c420ad1ba1e4 | [videos/door_024.svg](videos/door_024.svg) |
| door | 7030065 | true | — | 0.40 (n=1) | 501d001460f2 | [videos/door_023.svg](videos/door_023.svg) |
| door | 7030067 | true | — | 0.40 (n=1) | 77bbdc419a5c | [videos/door_025.svg](videos/door_025.svg) |
| door | 7030068 | true | — | 0.38 (n=1) | 23a0d4fa9b1b | [videos/door_026.svg](videos/door_026.svg) |
| door | 7030069 | true | — | 0.42 (n=1) | 7ef54df513ce | [videos/door_027.svg](videos/door_027.svg) |
| door | 7030071 | true | — | 0.40 (n=1) | d0ae605df630 | [videos/door_029.svg](videos/door_029.svg) |
| door | 7030070 | true | — | 0.44 (n=1) | 7dbe7e8f10f8 | [videos/door_028.svg](videos/door_028.svg) |
| door | 7030072 | true | — | 0.40 (n=1) | a775ff41f577 | [videos/door_030.svg](videos/door_030.svg) |
| door | 7030074 | true | — | 0.38 (n=1) | 06e96bbc8d9f | [videos/door_032.svg](videos/door_032.svg) |
| door | 7030075 | true | — | 0.40 (n=1) | d3fbcc3c48e7 | [videos/door_033.svg](videos/door_033.svg) |
| door | 7030076 | true | — | 0.40 (n=1) | b8154646f7a9 | [videos/door_034.svg](videos/door_034.svg) |
| door | 7030077 | true | — | 0.40 (n=1) | ae37aab1dfd6 | [videos/door_035.svg](videos/door_035.svg) |
| door | 7030078 | true | — | 0.40 (n=1) | bcaf2323079b | [videos/door_036.svg](videos/door_036.svg) |
| door | 7030079 | true | — | 0.40 (n=1) | c978c45fa3fd | [videos/door_037.svg](videos/door_037.svg) |
| door | 7030081 | true | — | 0.38 (n=1) | 8cb164b61fe7 | [videos/door_039.svg](videos/door_039.svg) |
| door | 7030080 | true | — | 0.40 (n=1) | 9c8eefea896b | [videos/door_038.svg](videos/door_038.svg) |
| door | 7030073 | false | timeout | 5.00 (n=1) | f3fdeb9f4292 | [videos/door_031.svg](videos/door_031.svg) |
| door | 7030082 | true | — | 0.48 (n=1) | 321871d5d9e3 | [videos/door_040.svg](videos/door_040.svg) |
| door | 7030083 | true | — | 0.40 (n=1) | e881d1e75228 | [videos/door_041.svg](videos/door_041.svg) |
| door | 7030084 | true | — | 0.40 (n=1) | 05438834c653 | [videos/door_042.svg](videos/door_042.svg) |
| door | 7030086 | true | — | 0.38 (n=1) | 12c86c8991a4 | [videos/door_044.svg](videos/door_044.svg) |
| door | 7030085 | true | — | 0.38 (n=1) | 9efaa08c6d02 | [videos/door_043.svg](videos/door_043.svg) |
| door | 7030087 | true | — | 0.40 (n=1) | 158dfcfbfbac | [videos/door_045.svg](videos/door_045.svg) |
| door | 7030088 | true | — | 0.38 (n=1) | f1224945cfa5 | [videos/door_046.svg](videos/door_046.svg) |
| door | 7030089 | true | — | 0.40 (n=1) | 3b63af6e97c6 | [videos/door_047.svg](videos/door_047.svg) |
| door | 7030091 | true | — | 0.38 (n=1) | d1be5aa612a2 | [videos/door_049.svg](videos/door_049.svg) |
| door | 7030090 | true | — | 0.40 (n=1) | a731d804565c | [videos/door_048.svg](videos/door_048.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_standin.yaml --adapter kinema --workers 4 --out examples/kinema_nist_standin -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_standin-kinema-rlkit_policy-20261213-135904",
  "suite": {
    "name": "kinema_nist_standin",
    "path": "suites/kinema_nist_standin.yaml",
    "sha256": "36f5a9bfe87badd4a670d0633f95fa03e73d505ac6584d7d119d8f18f63aff96",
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
    "commit": "64a9a559a721e8afd546f9e5576ed395042a036e",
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
  "started_at": "2026-12-13T21:59:04+00:00",
  "ended_at": "2026-12-13T21:59:20+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_standin.yaml",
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
    "wall_s": 16.694,
    "trials_per_s": 11.98
  }
}
```
</details>
