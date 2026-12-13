# Humanoid benchmark — kinema_nist_unity_weak

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_unity_weak · Run: kinema_nist_unity_weak-kinema-rlkit_policy-20261213-142418 · Date: 2026-12-13T22:24:18+00:00

100/100 reproduced exactly (n=100)

## Overall score

54.0% [mean Wilson bounds 44.2%, 63.2%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

54.0% [mean Wilson bounds 44.2%, 63.2%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 18.0% [9.8%, 30.8%] (n=50) | 1.16 (1.04–1.20; n=9) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch | n=50 | 90.0% [78.6%, 95.7%] (n=50) | 0.38 (0.36–0.40; n=45) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 46 (n=100 trials) |


## Failure gallery

46 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.103 (p99 max 0.412) | 1.640 | 592 vs 50.0 required | 11.8× | n=50 |
| lever_latch | 0.094 (p99 max 0.375) | 1.543 | 616 vs 50.0 required | 12.3× | n=50 |

Run throughput: 6.101 trials/s with 4 worker(s), 100 trials in 16.39 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 11000036 | true | — | 1.12 (n=1) | 3990402ff997 | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 11000034 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 11000033 | false | timeout | 6.00 (n=1) | b2f9868e60e7 | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 11000035 | false | timeout | 6.00 (n=1) | c9c941bbd474 | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 11000037 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 11000040 | true | — | 1.16 (n=1) | 15dbe97da6d4 | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 11000039 | true | — | 2.28 (n=1) | 13977c432775 | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 11000041 | true | — | 1.20 (n=1) | ddbfc8c511af | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 11000038 | false | timeout | 6.00 (n=1) | f232d4340000 | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 11000043 | true | — | 1.04 (n=1) | 9d7090fcd233 | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 11000046 | true | — | 0.76 (n=1) | b218718b5732 | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 11000042 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 11000044 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 11000048 | true | — | 1.78 (n=1) | c6d6b4176842 | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 11000045 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 11000047 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 11000049 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 11000050 | false | timeout | 6.00 (n=1) | 38a5ca782847 | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 11000051 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 11000052 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 11000056 | true | — | 0.80 (n=1) | aebf29d826c2 | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 11000053 | false | timeout | 6.00 (n=1) | eeea4eea75a7 | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 11000054 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 11000055 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 11000057 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 11000058 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 11000061 | true | — | 1.16 (n=1) | 36536ae8a959 | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 11000060 | false | timeout | 6.00 (n=1) | b74e26ba92f6 | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 11000059 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 11000062 | false | timeout | 6.00 (n=1) | 531bdf6c88c7 | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 11000063 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 11000064 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 11000065 | false | timeout | 6.00 (n=1) | 84e4782d67d4 | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 11000066 | false | timeout | 6.00 (n=1) | b34499939747 | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 11000067 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 11000068 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 11000069 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 11000070 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 11000071 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 11000072 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 11000073 | false | timeout | 6.00 (n=1) | 2f04896832b1 | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 11000074 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 11000075 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 11000076 | false | timeout | 6.00 (n=1) | 81e99ce52bdf | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 11000077 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 11000078 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 11000079 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_046.svg](videos/drawer_046.svg) |
| drawer | 11000080 | false | timeout | 6.00 (n=1) | 5cf5062e03be | [videos/drawer_047.svg](videos/drawer_047.svg) |
| drawer | 11000081 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_048.svg](videos/drawer_048.svg) |
| lever_latch | 11010040 | true | — | 0.40 (n=1) | 4406bbdf3b6a | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 11010041 | true | — | 0.30 (n=1) | 1827b6c69953 | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| drawer | 11000082 | false | timeout | 6.00 (n=1) | ef71265f26b8 | [videos/drawer_049.svg](videos/drawer_049.svg) |
| lever_latch | 11010043 | true | — | 0.38 (n=1) | 77c59baf1cfa | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| lever_latch | 11010042 | true | — | 0.36 (n=1) | 3c5e6ee4b5e2 | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| lever_latch | 11010046 | true | — | 0.38 (n=1) | ec5bb3128df2 | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 11010047 | true | — | 0.38 (n=1) | 3b2a8a2e941e | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 11010048 | true | — | 0.36 (n=1) | b6d44917734f | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 11010045 | true | — | 0.34 (n=1) | 88feb6ee4f8f | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 11010049 | true | — | 0.42 (n=1) | 72a52f02df54 | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 11010044 | false | timeout | 5.00 (n=1) | 99c39eb5e195 | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 11010050 | true | — | 0.40 (n=1) | 994d259ec4ae | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 11010051 | true | — | 0.38 (n=1) | c6f74fbe79da | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 11010052 | true | — | 0.38 (n=1) | 882e863e0fc4 | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 11010054 | true | — | 0.38 (n=1) | ad1a73adb3a8 | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 11010055 | true | — | 0.40 (n=1) | d111e2a8c665 | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 11010053 | true | — | 0.38 (n=1) | 3ebcb6fbe7a9 | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 11010056 | true | — | 0.34 (n=1) | 0e9b68135444 | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 11010058 | true | — | 0.28 (n=1) | 33e3f91490d8 | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 11010057 | true | — | 0.60 (n=1) | 5b468a030a00 | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 11010059 | true | — | 0.40 (n=1) | 912108e30e8f | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 11010060 | true | — | 0.44 (n=1) | 7fa6fc386c6e | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 11010061 | true | — | 0.40 (n=1) | c4f23f3ba92f | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 11010063 | true | — | 0.38 (n=1) | 6df1be006dd6 | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 11010064 | true | — | 0.38 (n=1) | 2be30e9cf0c1 | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 11010065 | true | — | 0.32 (n=1) | a2f0ec9b3537 | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 11010066 | true | — | 0.36 (n=1) | 1fe3b118f306 | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 11010067 | true | — | 0.34 (n=1) | c6f7d9f60682 | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 11010068 | true | — | 0.38 (n=1) | a56e3bd61838 | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 11010069 | true | — | 0.40 (n=1) | de9fa71350cb | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 11010070 | true | — | 0.30 (n=1) | aaf60b43949a | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 11010071 | true | — | 0.40 (n=1) | bdf64c4ea64a | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 11010062 | false | timeout | 5.00 (n=1) | c42428aec119 | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 11010072 | true | — | 0.38 (n=1) | 121b94edbe98 | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 11010074 | true | — | 0.40 (n=1) | fb603c11dc95 | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 11010076 | true | — | 0.38 (n=1) | 42c321bf02ff | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 11010077 | true | — | 0.38 (n=1) | 1e98cc37ab9d | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 11010078 | true | — | 0.42 (n=1) | f52ee3acc67b | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 11010079 | true | — | 0.48 (n=1) | 43020450b702 | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 11010080 | true | — | 0.40 (n=1) | 15a3edbeb63d | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 11010073 | false | timeout | 5.00 (n=1) | 7e4d61202bd9 | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 11010081 | true | — | 0.40 (n=1) | 46bec1ffe213 | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 11010075 | false | timeout | 5.00 (n=1) | 34af190974a4 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 11010082 | true | — | 0.38 (n=1) | 64414a25e367 | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 11010083 | true | — | 0.36 (n=1) | 02771ddd485b | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 11010084 | true | — | 0.28 (n=1) | 09fae748af8c | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 11010085 | true | — | 0.38 (n=1) | e8009a5405e7 | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 11010087 | true | — | 0.48 (n=1) | 7cede0c04332 | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 11010088 | true | — | 0.42 (n=1) | e36f2422a0e0 | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| lever_latch | 11010089 | true | — | 0.40 (n=1) | 3dc24d9c35ec | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |
| lever_latch | 11010086 | false | timeout | 5.00 (n=1) | f6074385d78f | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_unity_weak.yaml --adapter kinema --workers 4 --out examples/kinema_nist_unity -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_unity_weak-kinema-rlkit_policy-20261213-142418",
  "suite": {
    "name": "kinema_nist_unity_weak",
    "path": "suites/kinema_nist_unity_weak.yaml",
    "sha256": "1a157838034461c223190d21923bce083c80aa19069d01260b546f4c520d4c58",
    "n_tasks": 2,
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
    "base_seed": 11,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "drawer": [
        11000033,
        11000034,
        11000035,
        11000036,
        11000037,
        11000038,
        11000039,
        11000040,
        11000041,
        11000042,
        11000043,
        11000044,
        11000045,
        11000046,
        11000047,
        11000048,
        11000049,
        11000050,
        11000051,
        11000052,
        11000053,
        11000054,
        11000055,
        11000056,
        11000057,
        11000058,
        11000059,
        11000060,
        11000061,
        11000062,
        11000063,
        11000064,
        11000065,
        11000066,
        11000067,
        11000068,
        11000069,
        11000070,
        11000071,
        11000072,
        11000073,
        11000074,
        11000075,
        11000076,
        11000077,
        11000078,
        11000079,
        11000080,
        11000081,
        11000082
      ],
      "lever_latch": [
        11010040,
        11010041,
        11010042,
        11010043,
        11010044,
        11010045,
        11010046,
        11010047,
        11010048,
        11010049,
        11010050,
        11010051,
        11010052,
        11010053,
        11010054,
        11010055,
        11010056,
        11010057,
        11010058,
        11010059,
        11010060,
        11010061,
        11010062,
        11010063,
        11010064,
        11010065,
        11010066,
        11010067,
        11010068,
        11010069,
        11010070,
        11010071,
        11010072,
        11010073,
        11010074,
        11010075,
        11010076,
        11010077,
        11010078,
        11010079,
        11010080,
        11010081,
        11010082,
        11010083,
        11010084,
        11010085,
        11010086,
        11010087,
        11010088,
        11010089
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
  "started_at": "2026-12-13T22:24:18+00:00",
  "ended_at": "2026-12-13T22:24:34+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_unity_weak.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "examples/kinema_nist_unity",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 100,
    "wall_s": 16.39,
    "trials_per_s": 6.101
  }
}
```
</details>
