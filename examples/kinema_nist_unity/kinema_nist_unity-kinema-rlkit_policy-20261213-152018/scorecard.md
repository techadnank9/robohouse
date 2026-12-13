# Humanoid benchmark — kinema_nist_unity

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_unity · Run: kinema_nist_unity-kinema-rlkit_policy-20261213-152018 · Date: 2026-12-13T23:20:18+00:00

100/100 reproduced exactly (n=100)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.50 (0.48–0.58; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.29 (0.28–0.30; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

No failures (n=100 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.330 (p99 max 3.384) | 5.636 | 187 vs 50.0 required | 3.7× | n=50 |
| lever_latch | 0.609 (p99 max 14.654) | 7.296 | 148 vs 50.0 required | 3.0× | n=50 |

Run throughput: 2.661 trials/s with 4 worker(s), 100 trials in 37.577 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 11000036 | true | — | 0.48 (n=1) | 3e1402262828 | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 11000037 | true | — | 0.52 (n=1) | 49a7b865d80c | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 11000038 | true | — | 0.46 (n=1) | c04fa4770dc9 | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 11000034 | true | — | 0.60 (n=1) | 9d6211b7c133 | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 11000039 | true | — | 0.52 (n=1) | d16ba9dd8c45 | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 11000035 | true | — | 0.50 (n=1) | f0d5e9ef1b1f | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 11000033 | true | — | 0.46 (n=1) | 30d242a7b73e | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 11000040 | true | — | 0.52 (n=1) | bcba4a6352b5 | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 11000041 | true | — | 0.78 (n=1) | 7eb0158c8f0e | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 11000043 | true | — | 0.48 (n=1) | 183da58fc009 | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 11000044 | true | — | 0.52 (n=1) | b9c305bfc830 | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 11000042 | true | — | 1.10 (n=1) | 23a46d74ca7e | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 11000047 | true | — | 0.80 (n=1) | 26f0da9e4be7 | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 11000046 | true | — | 0.50 (n=1) | c4183a1ab40b | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 11000045 | true | — | 0.46 (n=1) | e921160ebf58 | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 11000048 | true | — | 0.48 (n=1) | c1716ac84291 | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 11000049 | true | — | 0.48 (n=1) | 829873aa05fd | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 11000050 | true | — | 0.46 (n=1) | 92974d3ee19b | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 11000051 | true | — | 0.48 (n=1) | 3db7e4b30a73 | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 11000052 | true | — | 0.50 (n=1) | c1c15e75ec50 | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 11000055 | true | — | 0.76 (n=1) | 1697762c75bd | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 11000054 | true | — | 0.78 (n=1) | ca7f86954328 | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 11000053 | true | — | 0.46 (n=1) | 84bac22d78c5 | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 11000056 | true | — | 0.48 (n=1) | 7c6a61ce2a1e | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 11000059 | true | — | 0.48 (n=1) | c2512306ddac | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 11000057 | true | — | 0.68 (n=1) | 2acc20605549 | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 11000060 | true | — | 0.48 (n=1) | 10ebadcd5cc4 | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 11000058 | true | — | 0.48 (n=1) | e7bf21f988f6 | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 11000061 | true | — | 0.48 (n=1) | 8f727233017a | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 11000062 | true | — | 0.48 (n=1) | 800de69e44e1 | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 11000063 | true | — | 0.88 (n=1) | 465a23941785 | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 11000064 | true | — | 0.46 (n=1) | 78aef3fe2b9c | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 11000066 | true | — | 0.60 (n=1) | 271d5521dda4 | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 11000065 | true | — | 0.46 (n=1) | 6765ae4282e4 | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 11000067 | true | — | 0.48 (n=1) | c302c4feb0ea | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 11000069 | true | — | 0.48 (n=1) | 4a63a16c076f | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 11000070 | true | — | 0.94 (n=1) | e6804ad5a319 | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 11000068 | true | — | 0.52 (n=1) | 21de4ffbadb4 | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 11000071 | true | — | 0.70 (n=1) | 7da3545fc314 | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 11000072 | true | — | 0.52 (n=1) | a15eee09ee29 | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 11000074 | true | — | 0.50 (n=1) | 7a443d3f37df | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 11000073 | true | — | 0.46 (n=1) | 00b156c431d7 | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 11000075 | true | — | 0.48 (n=1) | bd17d239021f | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 11000076 | true | — | 0.50 (n=1) | 8ad5bc2d1108 | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 11000077 | true | — | 0.50 (n=1) | 9c7b01ab90d9 | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 11000078 | true | — | 0.52 (n=1) | 1c5235fce740 | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 11000080 | true | — | 0.48 (n=1) | ca2d1e3a3e35 | [videos/drawer_047.svg](videos/drawer_047.svg) |
| drawer | 11000079 | true | — | 0.64 (n=1) | e6225e4a11a4 | [videos/drawer_046.svg](videos/drawer_046.svg) |
| drawer | 11000081 | true | — | 0.52 (n=1) | 230fb88cc00f | [videos/drawer_048.svg](videos/drawer_048.svg) |
| drawer | 11000082 | true | — | 0.74 (n=1) | bae9938d1abf | [videos/drawer_049.svg](videos/drawer_049.svg) |
| lever_latch | 11010040 | true | — | 0.30 (n=1) | 82d05bdf4193 | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 11010041 | true | — | 0.30 (n=1) | 5fded9276873 | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| lever_latch | 11010042 | true | — | 0.26 (n=1) | 7ff5986a2fcf | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| lever_latch | 11010045 | true | — | 0.30 (n=1) | e3c9a946b3b2 | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 11010044 | true | — | 0.36 (n=1) | 5e85181a0f96 | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 11010043 | true | — | 0.28 (n=1) | 633fbc5573e3 | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| lever_latch | 11010046 | true | — | 0.32 (n=1) | 5d8e9fdf2bc1 | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 11010047 | true | — | 0.32 (n=1) | 8d580cf229c2 | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 11010048 | true | — | 0.28 (n=1) | f9329faa1a4c | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 11010050 | true | — | 0.28 (n=1) | 50bc4c4bc012 | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 11010049 | true | — | 0.28 (n=1) | 694fe4c745b1 | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 11010053 | true | — | 0.28 (n=1) | 626e5c146b3e | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 11010054 | true | — | 0.30 (n=1) | 7991c178125a | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 11010052 | true | — | 0.30 (n=1) | fff5cb2eb5ff | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 11010051 | true | — | 0.28 (n=1) | 89f5558a2a81 | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 11010055 | true | — | 0.28 (n=1) | 45d8d239dcc6 | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 11010056 | true | — | 0.28 (n=1) | 5f485cd598bd | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 11010057 | true | — | 0.28 (n=1) | aa42c4b06776 | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 11010058 | true | — | 0.28 (n=1) | 3ec37812057a | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 11010059 | true | — | 0.30 (n=1) | 502750c97543 | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 11010060 | true | — | 0.32 (n=1) | a824457896f0 | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 11010062 | true | — | 0.30 (n=1) | 77daff0d26c8 | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 11010061 | true | — | 0.30 (n=1) | 52ab7b4f726f | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 11010063 | true | — | 0.28 (n=1) | c5d5bdd8cfcb | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 11010064 | true | — | 0.28 (n=1) | ca1971183eae | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 11010065 | true | — | 0.32 (n=1) | 5a5b7fb4ec67 | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 11010066 | true | — | 0.28 (n=1) | 3d7a4fa63bbd | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 11010068 | true | — | 0.28 (n=1) | 7d17c95f341c | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 11010067 | true | — | 0.30 (n=1) | 1467af22bdb5 | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 11010069 | true | — | 0.28 (n=1) | a408877045e4 | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 11010070 | true | — | 0.30 (n=1) | 3a481dd95947 | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 11010071 | true | — | 0.30 (n=1) | 6f97a545ffbd | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 11010072 | true | — | 0.28 (n=1) | 2a5c35da26fd | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 11010073 | true | — | 0.36 (n=1) | cb0295a3698d | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 11010074 | true | — | 0.34 (n=1) | d51686667998 | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 11010075 | true | — | 0.36 (n=1) | 4100c5fc5848 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 11010076 | true | — | 0.28 (n=1) | 63f7b3a2be6a | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 11010079 | true | — | 0.28 (n=1) | 67a2a4f77d39 | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 11010080 | true | — | 0.28 (n=1) | 73333af63355 | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 11010078 | true | — | 0.32 (n=1) | d9e7dabe5637 | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 11010077 | true | — | 0.26 (n=1) | ce4417278e19 | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 11010083 | true | — | 0.28 (n=1) | 6452d12de451 | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 11010081 | true | — | 0.30 (n=1) | 60b2c214e6ac | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 11010082 | true | — | 0.28 (n=1) | f2e817194fd9 | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 11010084 | true | — | 0.28 (n=1) | 5d716699b2be | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 11010085 | true | — | 0.28 (n=1) | 3ffc3db11eae | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 11010088 | true | — | 0.30 (n=1) | 5df539667ca7 | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| lever_latch | 11010086 | true | — | 0.36 (n=1) | e831f958e5ee | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |
| lever_latch | 11010087 | true | — | 0.30 (n=1) | 1f3c43492f07 | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 11010089 | true | — | 0.32 (n=1) | 208915d1f7f6 | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_unity.yaml --adapter kinema --workers 4 --out examples/kinema_nist_unity -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_unity-kinema-rlkit_policy-20261213-152018",
  "suite": {
    "name": "kinema_nist_unity",
    "path": "suites/kinema_nist_unity.yaml",
    "sha256": "0ec6be409f04763d2ba44e4e2eab722793f7bfaf82cb5f0094e3905122b4c679",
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
  "started_at": "2026-12-13T23:20:18+00:00",
  "ended_at": "2026-12-13T23:20:55+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_unity.yaml",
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
    "wall_s": 37.577,
    "trials_per_s": 2.661
  }
}
```
</details>
