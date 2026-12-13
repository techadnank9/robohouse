# Humanoid benchmark — kinema_nist_unity_weak

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_unity_weak · Run: kinema_nist_unity_weak-kinema-rlkit_policy-20261213-152104 · Date: 2026-12-13T23:21:04+00:00

100/100 reproduced exactly (n=100)

## Overall score

46.0% [mean Wilson bounds 40.6%, 52.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

46.0% [mean Wilson bounds 40.6%, 52.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch | n=50 | 92.0% [81.2%, 96.8%] (n=50) | 0.30 (0.30–0.32; n=46) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 54 (n=100 trials) |


## Failure gallery

54 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.123 (p99 max 0.401) | 2.753 | 355 vs 50.0 required | 7.1× | n=50 |
| lever_latch | 0.147 (p99 max 1.900) | 3.096 | 324 vs 50.0 required | 6.5× | n=50 |

Run throughput: 3.487 trials/s with 4 worker(s), 100 trials in 28.68 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 11000034 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 11000033 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 11000036 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 11000035 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 11000038 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 11000037 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 11000040 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 11000039 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 11000041 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 11000042 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 11000043 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 11000044 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 11000045 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 11000046 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 11000047 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 11000048 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 11000049 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 11000050 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 11000051 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 11000052 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 11000053 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 11000054 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 11000055 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 11000056 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 11000057 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 11000059 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 11000058 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 11000060 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 11000061 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 11000062 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 11000063 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 11000064 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 11000065 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 11000066 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 11000067 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 11000068 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 11000069 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 11000070 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 11000071 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 11000072 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 11000073 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 11000074 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 11000075 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 11000076 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 11000077 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 11000078 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 11000079 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_046.svg](videos/drawer_046.svg) |
| drawer | 11000080 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_047.svg](videos/drawer_047.svg) |
| drawer | 11000081 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_048.svg](videos/drawer_048.svg) |
| lever_latch | 11010041 | true | — | 0.30 (n=1) | 3b4a63342f6b | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| lever_latch | 11010040 | true | — | 0.40 (n=1) | 741feb6d8efd | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 11010042 | true | — | 0.26 (n=1) | b2aa00e4af57 | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| drawer | 11000082 | false | timeout | 6.00 (n=1) | c6daf2a58b7b | [videos/drawer_049.svg](videos/drawer_049.svg) |
| lever_latch | 11010043 | true | — | 0.30 (n=1) | 1b7572202020 | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| lever_latch | 11010045 | true | — | 0.30 (n=1) | 6ea2734190bc | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 11010047 | true | — | 0.32 (n=1) | 67be212eaef6 | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 11010048 | true | — | 0.28 (n=1) | b9d83c28c44b | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 11010049 | true | — | 0.30 (n=1) | 891d9daf8ab4 | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 11010050 | true | — | 0.30 (n=1) | 99a6390a20aa | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 11010046 | true | — | 0.32 (n=1) | e751b4a4ac04 | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 11010051 | true | — | 0.30 (n=1) | 5f1650254e5f | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 11010052 | true | — | 0.32 (n=1) | 6938bf5d0adc | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 11010053 | true | — | 0.28 (n=1) | e10ed7124473 | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 11010054 | true | — | 0.30 (n=1) | 80e5674139e4 | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 11010044 | false | timeout | 5.00 (n=1) | 00bd48c01efe | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 11010056 | true | — | 0.32 (n=1) | 9003b548aed6 | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 11010055 | true | — | 0.34 (n=1) | 19ee667e19ee | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 11010057 | true | — | 0.42 (n=1) | c27f845295dd | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 11010058 | true | — | 0.28 (n=1) | 665846fbbce7 | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 11010059 | true | — | 0.30 (n=1) | 240d5ba226eb | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 11010060 | true | — | 0.32 (n=1) | 995f670882f6 | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 11010061 | true | — | 0.38 (n=1) | 9982d9fd3d02 | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 11010063 | true | — | 0.30 (n=1) | c71cfef4a46f | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 11010062 | true | — | 0.34 (n=1) | 0795cad14a1a | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 11010064 | true | — | 0.30 (n=1) | 9d3231acf3fd | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 11010065 | true | — | 0.32 (n=1) | ff8e79f5ee32 | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 11010067 | true | — | 0.30 (n=1) | 6f0639188854 | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 11010066 | true | — | 0.30 (n=1) | 7c505250e0eb | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 11010068 | true | — | 0.28 (n=1) | 74b06d30e7f3 | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 11010069 | true | — | 0.30 (n=1) | eef374d9edcd | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 11010070 | true | — | 0.30 (n=1) | dafada0ece2a | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 11010071 | true | — | 0.30 (n=1) | 688f5510c00c | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 11010072 | true | — | 0.28 (n=1) | de2e484e56fb | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 11010074 | true | — | 0.36 (n=1) | ec7cedb01aa8 | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 11010076 | true | — | 0.30 (n=1) | 0f21fd82a0cb | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 11010077 | true | — | 0.28 (n=1) | 88fa6f3bac4d | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 11010078 | true | — | 0.34 (n=1) | 4834b7d88ec7 | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 11010079 | true | — | 0.38 (n=1) | f9d3d7bb4cda | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 11010080 | true | — | 0.36 (n=1) | 8dc4cdb84269 | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 11010081 | true | — | 0.30 (n=1) | 856aa0b22884 | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 11010082 | true | — | 0.38 (n=1) | 99b28e6bb4db | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 11010083 | true | — | 0.30 (n=1) | b76444e4be38 | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 11010084 | true | — | 0.30 (n=1) | 9b180839a9a1 | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 11010073 | false | timeout | 5.00 (n=1) | 2ebdb5bd65f0 | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 11010085 | true | — | 0.28 (n=1) | fbf67a21f446 | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 11010075 | false | timeout | 5.00 (n=1) | 9bc43b2cfba6 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 11010087 | true | — | 0.30 (n=1) | 4d2e6eddfe6e | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 11010088 | true | — | 0.32 (n=1) | 62d6af46f380 | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| lever_latch | 11010089 | true | — | 0.40 (n=1) | 460ecdceb4df | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |
| lever_latch | 11010086 | false | timeout | 5.00 (n=1) | 2c7ba90ae4a6 | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_unity_weak.yaml --adapter kinema --workers 4 --out examples/kinema_nist_unity -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_unity_weak-kinema-rlkit_policy-20261213-152104",
  "suite": {
    "name": "kinema_nist_unity_weak",
    "path": "suites/kinema_nist_unity_weak.yaml",
    "sha256": "059be66492509463edf96d9cdc2b30fa44bcc86e88d09f469231e09b11a5ba0d",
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
  "started_at": "2026-12-13T23:21:04+00:00",
  "ended_at": "2026-12-13T23:21:33+00:00",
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
    "wall_s": 28.68,
    "trials_per_s": 3.487
  }
}
```
</details>
