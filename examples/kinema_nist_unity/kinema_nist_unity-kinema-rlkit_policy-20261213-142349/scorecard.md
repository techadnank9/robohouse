# Humanoid benchmark — kinema_nist_unity

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_unity · Run: kinema_nist_unity-kinema-rlkit_policy-20261213-142349 · Date: 2026-12-13T22:23:49+00:00

100/100 reproduced exactly (n=100)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.52 (0.48–0.54; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.30 (0.28–0.30; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

No failures (n=100 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer | 0.273 (p99 max 1.709) | 3.976 | 319 vs 50.0 required | 6.4× | n=50 |
| lever_latch | 0.194 (p99 max 2.293) | 2.564 | 377 vs 50.0 required | 7.5× | n=50 |

Run throughput: 5.303 trials/s with 4 worker(s), 100 trials in 18.858 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer | 11000035 | true | — | 0.48 (n=1) | 238346e63d52 | [videos/drawer_002.svg](videos/drawer_002.svg) |
| drawer | 11000034 | true | — | 0.48 (n=1) | bb92977711b4 | [videos/drawer_001.svg](videos/drawer_001.svg) |
| drawer | 11000033 | true | — | 0.48 (n=1) | 83fc0a061b7b | [videos/drawer_000.svg](videos/drawer_000.svg) |
| drawer | 11000036 | true | — | 0.52 (n=1) | ed63c68b9090 | [videos/drawer_003.svg](videos/drawer_003.svg) |
| drawer | 11000040 | true | — | 0.52 (n=1) | 7ef500c42052 | [videos/drawer_007.svg](videos/drawer_007.svg) |
| drawer | 11000039 | true | — | 0.50 (n=1) | 7bd332b72f46 | [videos/drawer_006.svg](videos/drawer_006.svg) |
| drawer | 11000038 | true | — | 0.48 (n=1) | 98e247d3cd55 | [videos/drawer_005.svg](videos/drawer_005.svg) |
| drawer | 11000037 | true | — | 0.52 (n=1) | 6928697ad65e | [videos/drawer_004.svg](videos/drawer_004.svg) |
| drawer | 11000041 | true | — | 0.52 (n=1) | 975154322c06 | [videos/drawer_008.svg](videos/drawer_008.svg) |
| drawer | 11000043 | true | — | 0.56 (n=1) | 68e70b6fff2c | [videos/drawer_010.svg](videos/drawer_010.svg) |
| drawer | 11000044 | true | — | 0.46 (n=1) | 9429dffab98a | [videos/drawer_011.svg](videos/drawer_011.svg) |
| drawer | 11000042 | true | — | 0.88 (n=1) | 3d0e921d694d | [videos/drawer_009.svg](videos/drawer_009.svg) |
| drawer | 11000047 | true | — | 0.52 (n=1) | 741a48daf7df | [videos/drawer_014.svg](videos/drawer_014.svg) |
| drawer | 11000045 | true | — | 0.46 (n=1) | d30f0150fb1f | [videos/drawer_012.svg](videos/drawer_012.svg) |
| drawer | 11000046 | true | — | 0.52 (n=1) | 20add0f0bcf2 | [videos/drawer_013.svg](videos/drawer_013.svg) |
| drawer | 11000048 | true | — | 1.26 (n=1) | 9e27f885ce53 | [videos/drawer_015.svg](videos/drawer_015.svg) |
| drawer | 11000049 | true | — | 0.50 (n=1) | 4bfc58a1f659 | [videos/drawer_016.svg](videos/drawer_016.svg) |
| drawer | 11000051 | true | — | 0.46 (n=1) | c4122864f873 | [videos/drawer_018.svg](videos/drawer_018.svg) |
| drawer | 11000050 | true | — | 1.08 (n=1) | cd412158f3bd | [videos/drawer_017.svg](videos/drawer_017.svg) |
| drawer | 11000052 | true | — | 0.50 (n=1) | 25ff89444966 | [videos/drawer_019.svg](videos/drawer_019.svg) |
| drawer | 11000053 | true | — | 0.54 (n=1) | ea1cd5483d0c | [videos/drawer_020.svg](videos/drawer_020.svg) |
| drawer | 11000054 | true | — | 0.48 (n=1) | d422ef34991f | [videos/drawer_021.svg](videos/drawer_021.svg) |
| drawer | 11000055 | true | — | 0.48 (n=1) | 4850776107d3 | [videos/drawer_022.svg](videos/drawer_022.svg) |
| drawer | 11000056 | true | — | 0.54 (n=1) | 03d39c447202 | [videos/drawer_023.svg](videos/drawer_023.svg) |
| drawer | 11000057 | true | — | 0.52 (n=1) | 73f612c8172c | [videos/drawer_024.svg](videos/drawer_024.svg) |
| drawer | 11000058 | true | — | 0.54 (n=1) | 4268bd80285e | [videos/drawer_025.svg](videos/drawer_025.svg) |
| drawer | 11000059 | true | — | 0.56 (n=1) | aee7cd3f7f1a | [videos/drawer_026.svg](videos/drawer_026.svg) |
| drawer | 11000060 | true | — | 0.52 (n=1) | 2969e1a3fa8a | [videos/drawer_027.svg](videos/drawer_027.svg) |
| drawer | 11000061 | true | — | 0.50 (n=1) | 7de4eed2d28d | [videos/drawer_028.svg](videos/drawer_028.svg) |
| drawer | 11000062 | true | — | 0.48 (n=1) | 3ec706448768 | [videos/drawer_029.svg](videos/drawer_029.svg) |
| drawer | 11000063 | true | — | 0.52 (n=1) | d3f2eb1f17f1 | [videos/drawer_030.svg](videos/drawer_030.svg) |
| drawer | 11000064 | true | — | 0.52 (n=1) | 0dba5eed97fd | [videos/drawer_031.svg](videos/drawer_031.svg) |
| drawer | 11000065 | true | — | 0.48 (n=1) | 97d6e7ad5f85 | [videos/drawer_032.svg](videos/drawer_032.svg) |
| drawer | 11000066 | true | — | 0.54 (n=1) | b760d0ea1200 | [videos/drawer_033.svg](videos/drawer_033.svg) |
| drawer | 11000067 | true | — | 0.52 (n=1) | 5343d86b902f | [videos/drawer_034.svg](videos/drawer_034.svg) |
| drawer | 11000068 | true | — | 0.50 (n=1) | 56edb877a6f7 | [videos/drawer_035.svg](videos/drawer_035.svg) |
| drawer | 11000069 | true | — | 0.60 (n=1) | b11a7fd440cb | [videos/drawer_036.svg](videos/drawer_036.svg) |
| drawer | 11000070 | true | — | 0.52 (n=1) | 3dcf8509eefc | [videos/drawer_037.svg](videos/drawer_037.svg) |
| drawer | 11000071 | true | — | 0.48 (n=1) | 8ff83db5db42 | [videos/drawer_038.svg](videos/drawer_038.svg) |
| drawer | 11000074 | true | — | 0.56 (n=1) | 3f0e28cce601 | [videos/drawer_041.svg](videos/drawer_041.svg) |
| drawer | 11000075 | true | — | 0.54 (n=1) | 25d4a710eac4 | [videos/drawer_042.svg](videos/drawer_042.svg) |
| drawer | 11000072 | true | — | 0.54 (n=1) | 166f20bfcec7 | [videos/drawer_039.svg](videos/drawer_039.svg) |
| drawer | 11000073 | true | — | 0.54 (n=1) | 9f254c28cf8a | [videos/drawer_040.svg](videos/drawer_040.svg) |
| drawer | 11000076 | true | — | 0.50 (n=1) | 75db68857e2f | [videos/drawer_043.svg](videos/drawer_043.svg) |
| drawer | 11000077 | true | — | 0.50 (n=1) | c2458a38fe4d | [videos/drawer_044.svg](videos/drawer_044.svg) |
| drawer | 11000080 | true | — | 0.46 (n=1) | 02bacd00f457 | [videos/drawer_047.svg](videos/drawer_047.svg) |
| drawer | 11000078 | true | — | 0.56 (n=1) | 9e976953136c | [videos/drawer_045.svg](videos/drawer_045.svg) |
| drawer | 11000081 | true | — | 0.54 (n=1) | 6eb82f4301e8 | [videos/drawer_048.svg](videos/drawer_048.svg) |
| drawer | 11000079 | true | — | 0.48 (n=1) | 43a06796da0c | [videos/drawer_046.svg](videos/drawer_046.svg) |
| drawer | 11000082 | true | — | 0.46 (n=1) | f108c0946ae3 | [videos/drawer_049.svg](videos/drawer_049.svg) |
| lever_latch | 11010041 | true | — | 0.30 (n=1) | 3f0cda1acc2d | [videos/lever_latch_001.svg](videos/lever_latch_001.svg) |
| lever_latch | 11010040 | true | — | 0.30 (n=1) | b7077b6fcecc | [videos/lever_latch_000.svg](videos/lever_latch_000.svg) |
| lever_latch | 11010042 | true | — | 0.28 (n=1) | 4cf4d41ec6dc | [videos/lever_latch_002.svg](videos/lever_latch_002.svg) |
| lever_latch | 11010043 | true | — | 0.28 (n=1) | 1d8a954e57b7 | [videos/lever_latch_003.svg](videos/lever_latch_003.svg) |
| lever_latch | 11010046 | true | — | 0.30 (n=1) | 5b99726a1dbc | [videos/lever_latch_006.svg](videos/lever_latch_006.svg) |
| lever_latch | 11010044 | true | — | 0.36 (n=1) | bee457b729fa | [videos/lever_latch_004.svg](videos/lever_latch_004.svg) |
| lever_latch | 11010045 | true | — | 0.30 (n=1) | 4a91c85ccfc7 | [videos/lever_latch_005.svg](videos/lever_latch_005.svg) |
| lever_latch | 11010047 | true | — | 0.30 (n=1) | 857d8a84a3e0 | [videos/lever_latch_007.svg](videos/lever_latch_007.svg) |
| lever_latch | 11010049 | true | — | 0.28 (n=1) | c7be08d9d698 | [videos/lever_latch_009.svg](videos/lever_latch_009.svg) |
| lever_latch | 11010050 | true | — | 0.28 (n=1) | f2e25f25a389 | [videos/lever_latch_010.svg](videos/lever_latch_010.svg) |
| lever_latch | 11010048 | true | — | 0.28 (n=1) | a864de1794a9 | [videos/lever_latch_008.svg](videos/lever_latch_008.svg) |
| lever_latch | 11010051 | true | — | 0.28 (n=1) | e083b1cc66e2 | [videos/lever_latch_011.svg](videos/lever_latch_011.svg) |
| lever_latch | 11010052 | true | — | 0.30 (n=1) | b45fb83136f3 | [videos/lever_latch_012.svg](videos/lever_latch_012.svg) |
| lever_latch | 11010053 | true | — | 0.26 (n=1) | 591400d33e5f | [videos/lever_latch_013.svg](videos/lever_latch_013.svg) |
| lever_latch | 11010054 | true | — | 0.30 (n=1) | c30ea05c6690 | [videos/lever_latch_014.svg](videos/lever_latch_014.svg) |
| lever_latch | 11010055 | true | — | 0.28 (n=1) | b00e2df10aba | [videos/lever_latch_015.svg](videos/lever_latch_015.svg) |
| lever_latch | 11010057 | true | — | 0.30 (n=1) | 904d9076c652 | [videos/lever_latch_017.svg](videos/lever_latch_017.svg) |
| lever_latch | 11010056 | true | — | 0.30 (n=1) | cceee6d60d0a | [videos/lever_latch_016.svg](videos/lever_latch_016.svg) |
| lever_latch | 11010058 | true | — | 0.26 (n=1) | 8b2226718a29 | [videos/lever_latch_018.svg](videos/lever_latch_018.svg) |
| lever_latch | 11010059 | true | — | 0.30 (n=1) | e2ce3ff977f0 | [videos/lever_latch_019.svg](videos/lever_latch_019.svg) |
| lever_latch | 11010060 | true | — | 0.30 (n=1) | 3aa01b45e7a7 | [videos/lever_latch_020.svg](videos/lever_latch_020.svg) |
| lever_latch | 11010061 | true | — | 0.30 (n=1) | 97ab84e2b548 | [videos/lever_latch_021.svg](videos/lever_latch_021.svg) |
| lever_latch | 11010062 | true | — | 0.30 (n=1) | c89ac179222a | [videos/lever_latch_022.svg](videos/lever_latch_022.svg) |
| lever_latch | 11010063 | true | — | 0.30 (n=1) | 40d4e4d4a3f7 | [videos/lever_latch_023.svg](videos/lever_latch_023.svg) |
| lever_latch | 11010064 | true | — | 0.30 (n=1) | ad16f3378155 | [videos/lever_latch_024.svg](videos/lever_latch_024.svg) |
| lever_latch | 11010066 | true | — | 0.28 (n=1) | e42d4b008792 | [videos/lever_latch_026.svg](videos/lever_latch_026.svg) |
| lever_latch | 11010065 | true | — | 0.30 (n=1) | 4c7b0ef712b3 | [videos/lever_latch_025.svg](videos/lever_latch_025.svg) |
| lever_latch | 11010067 | true | — | 0.30 (n=1) | 35d5c81ec9da | [videos/lever_latch_027.svg](videos/lever_latch_027.svg) |
| lever_latch | 11010068 | true | — | 0.28 (n=1) | c1048d81de7b | [videos/lever_latch_028.svg](videos/lever_latch_028.svg) |
| lever_latch | 11010069 | true | — | 0.30 (n=1) | 1b1b252b8617 | [videos/lever_latch_029.svg](videos/lever_latch_029.svg) |
| lever_latch | 11010070 | true | — | 0.30 (n=1) | 8b197833b3d3 | [videos/lever_latch_030.svg](videos/lever_latch_030.svg) |
| lever_latch | 11010071 | true | — | 0.30 (n=1) | 419b4756c2ed | [videos/lever_latch_031.svg](videos/lever_latch_031.svg) |
| lever_latch | 11010072 | true | — | 0.28 (n=1) | fb5561bbabff | [videos/lever_latch_032.svg](videos/lever_latch_032.svg) |
| lever_latch | 11010073 | true | — | 0.36 (n=1) | f2cca5249d7d | [videos/lever_latch_033.svg](videos/lever_latch_033.svg) |
| lever_latch | 11010074 | true | — | 0.32 (n=1) | 9af5b43e2aca | [videos/lever_latch_034.svg](videos/lever_latch_034.svg) |
| lever_latch | 11010075 | true | — | 0.36 (n=1) | 7eed7d19f758 | [videos/lever_latch_035.svg](videos/lever_latch_035.svg) |
| lever_latch | 11010076 | true | — | 0.28 (n=1) | c4e05d0afbb2 | [videos/lever_latch_036.svg](videos/lever_latch_036.svg) |
| lever_latch | 11010078 | true | — | 0.32 (n=1) | 6aabfafa9a04 | [videos/lever_latch_038.svg](videos/lever_latch_038.svg) |
| lever_latch | 11010077 | true | — | 0.26 (n=1) | d63600f02a84 | [videos/lever_latch_037.svg](videos/lever_latch_037.svg) |
| lever_latch | 11010079 | true | — | 0.30 (n=1) | d21d3f55b53d | [videos/lever_latch_039.svg](videos/lever_latch_039.svg) |
| lever_latch | 11010080 | true | — | 0.28 (n=1) | 1174f5a5eb92 | [videos/lever_latch_040.svg](videos/lever_latch_040.svg) |
| lever_latch | 11010081 | true | — | 0.32 (n=1) | 2bf8a3f5ae93 | [videos/lever_latch_041.svg](videos/lever_latch_041.svg) |
| lever_latch | 11010082 | true | — | 0.28 (n=1) | b3e79c89718d | [videos/lever_latch_042.svg](videos/lever_latch_042.svg) |
| lever_latch | 11010083 | true | — | 0.30 (n=1) | d6c40f9e9238 | [videos/lever_latch_043.svg](videos/lever_latch_043.svg) |
| lever_latch | 11010084 | true | — | 0.30 (n=1) | f82808e32abc | [videos/lever_latch_044.svg](videos/lever_latch_044.svg) |
| lever_latch | 11010085 | true | — | 0.28 (n=1) | 26d154ce1d1e | [videos/lever_latch_045.svg](videos/lever_latch_045.svg) |
| lever_latch | 11010086 | true | — | 0.36 (n=1) | bfec1afc4de9 | [videos/lever_latch_046.svg](videos/lever_latch_046.svg) |
| lever_latch | 11010087 | true | — | 0.30 (n=1) | 6e132ae537ad | [videos/lever_latch_047.svg](videos/lever_latch_047.svg) |
| lever_latch | 11010088 | true | — | 0.30 (n=1) | a13344bdc754 | [videos/lever_latch_048.svg](videos/lever_latch_048.svg) |
| lever_latch | 11010089 | true | — | 0.30 (n=1) | 2a4aaae08880 | [videos/lever_latch_049.svg](videos/lever_latch_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_unity.yaml --adapter kinema --workers 4 --out examples/kinema_nist_unity -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_unity-kinema-rlkit_policy-20261213-142349",
  "suite": {
    "name": "kinema_nist_unity",
    "path": "suites/kinema_nist_unity.yaml",
    "sha256": "5e4a8285b4fccf7915b2953ff1447615326e47e34e6e16102fb09b5506c98114",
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
  "started_at": "2026-12-13T22:23:49+00:00",
  "ended_at": "2026-12-13T22:24:08+00:00",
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
    "wall_s": 18.858,
    "trials_per_s": 5.303
  }
}
```
</details>
