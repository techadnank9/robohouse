# Humanoid benchmark — kinema_nist_g1

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_g1 · Run: kinema_nist_g1-kinema-rlkit_policy-20261213-152703 · Date: 2026-12-13T23:27:03+00:00

100/100 reproduced exactly (n=100)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer_g1 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.44 (0.38–0.44; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch_g1 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.42 (0.42–0.46; n=50) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

No failures (n=100 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer_g1 | 0.355 (p99 max 3.188) | 6.580 | 160 vs 50.0 required | 3.2× | n=50 |
| lever_latch_g1 | 0.183 (p99 max 1.184) | 5.351 | 190 vs 50.0 required | 3.8× | n=50 |

Run throughput: 1.726 trials/s with 4 worker(s), 100 trials in 57.951 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer_g1 | 42000129 | true | — | 0.46 (n=1) | ce2c4b4c8e71 | [videos/drawer_g1_003.svg](videos/drawer_g1_003.svg) |
| drawer_g1 | 42000126 | true | — | 0.38 (n=1) | 5623766f14f6 | [videos/drawer_g1_000.svg](videos/drawer_g1_000.svg) |
| drawer_g1 | 42000127 | true | — | 0.38 (n=1) | 0e000b352ea4 | [videos/drawer_g1_001.svg](videos/drawer_g1_001.svg) |
| drawer_g1 | 42000128 | true | — | 0.44 (n=1) | ed7add4988ba | [videos/drawer_g1_002.svg](videos/drawer_g1_002.svg) |
| drawer_g1 | 42000131 | true | — | 0.56 (n=1) | 0ffa72660393 | [videos/drawer_g1_005.svg](videos/drawer_g1_005.svg) |
| drawer_g1 | 42000130 | true | — | 0.38 (n=1) | 86d9ba134ce2 | [videos/drawer_g1_004.svg](videos/drawer_g1_004.svg) |
| drawer_g1 | 42000133 | true | — | 0.44 (n=1) | 8ff29291498e | [videos/drawer_g1_007.svg](videos/drawer_g1_007.svg) |
| drawer_g1 | 42000132 | true | — | 0.44 (n=1) | 252274db5780 | [videos/drawer_g1_006.svg](videos/drawer_g1_006.svg) |
| drawer_g1 | 42000135 | true | — | 0.44 (n=1) | e38db124eb05 | [videos/drawer_g1_009.svg](videos/drawer_g1_009.svg) |
| drawer_g1 | 42000134 | true | — | 0.44 (n=1) | 76e0ff5667f6 | [videos/drawer_g1_008.svg](videos/drawer_g1_008.svg) |
| drawer_g1 | 42000136 | true | — | 0.40 (n=1) | 47ded6e59320 | [videos/drawer_g1_010.svg](videos/drawer_g1_010.svg) |
| drawer_g1 | 42000139 | true | — | 0.40 (n=1) | a61479fb32db | [videos/drawer_g1_013.svg](videos/drawer_g1_013.svg) |
| drawer_g1 | 42000138 | true | — | 0.46 (n=1) | 31932d8ca014 | [videos/drawer_g1_012.svg](videos/drawer_g1_012.svg) |
| drawer_g1 | 42000137 | true | — | 0.44 (n=1) | e95e8f90a38c | [videos/drawer_g1_011.svg](videos/drawer_g1_011.svg) |
| drawer_g1 | 42000140 | true | — | 0.38 (n=1) | 2f106820d44e | [videos/drawer_g1_014.svg](videos/drawer_g1_014.svg) |
| drawer_g1 | 42000141 | true | — | 0.40 (n=1) | f3c084ad5199 | [videos/drawer_g1_015.svg](videos/drawer_g1_015.svg) |
| drawer_g1 | 42000142 | true | — | 0.44 (n=1) | ecaf6f3fa7ff | [videos/drawer_g1_016.svg](videos/drawer_g1_016.svg) |
| drawer_g1 | 42000145 | true | — | 0.44 (n=1) | 8a3354416ab7 | [videos/drawer_g1_019.svg](videos/drawer_g1_019.svg) |
| drawer_g1 | 42000147 | true | — | 0.36 (n=1) | abd3b1696aa7 | [videos/drawer_g1_021.svg](videos/drawer_g1_021.svg) |
| drawer_g1 | 42000148 | true | — | 0.42 (n=1) | 40a8f8f5b69d | [videos/drawer_g1_022.svg](videos/drawer_g1_022.svg) |
| drawer_g1 | 42000143 | true | — | 0.38 (n=1) | 63aafbd09814 | [videos/drawer_g1_017.svg](videos/drawer_g1_017.svg) |
| drawer_g1 | 42000149 | true | — | 0.42 (n=1) | 8a5e675a3f15 | [videos/drawer_g1_023.svg](videos/drawer_g1_023.svg) |
| drawer_g1 | 42000151 | true | — | 0.42 (n=1) | 1b5f4a3eb102 | [videos/drawer_g1_025.svg](videos/drawer_g1_025.svg) |
| drawer_g1 | 42000152 | true | — | 0.46 (n=1) | 6de9b7e8c769 | [videos/drawer_g1_026.svg](videos/drawer_g1_026.svg) |
| drawer_g1 | 42000153 | true | — | 0.44 (n=1) | 8e8a82f78d37 | [videos/drawer_g1_027.svg](videos/drawer_g1_027.svg) |
| drawer_g1 | 42000146 | true | — | 0.40 (n=1) | 3bed4ef801d2 | [videos/drawer_g1_020.svg](videos/drawer_g1_020.svg) |
| drawer_g1 | 42000154 | true | — | 0.38 (n=1) | 43b488b7ed13 | [videos/drawer_g1_028.svg](videos/drawer_g1_028.svg) |
| drawer_g1 | 42000156 | true | — | 0.44 (n=1) | 25c83c467a80 | [videos/drawer_g1_030.svg](videos/drawer_g1_030.svg) |
| drawer_g1 | 42000157 | true | — | 0.44 (n=1) | aea2bc8e37d0 | [videos/drawer_g1_031.svg](videos/drawer_g1_031.svg) |
| drawer_g1 | 42000158 | true | — | 0.38 (n=1) | eea009d0d3ac | [videos/drawer_g1_032.svg](videos/drawer_g1_032.svg) |
| drawer_g1 | 42000159 | true | — | 0.40 (n=1) | a66d2faa0cb1 | [videos/drawer_g1_033.svg](videos/drawer_g1_033.svg) |
| drawer_g1 | 42000160 | true | — | 0.44 (n=1) | 711d28486019 | [videos/drawer_g1_034.svg](videos/drawer_g1_034.svg) |
| drawer_g1 | 42000150 | true | — | 0.46 (n=1) | 8621f593844f | [videos/drawer_g1_024.svg](videos/drawer_g1_024.svg) |
| drawer_g1 | 42000161 | true | — | 0.44 (n=1) | 5acf4b9086ab | [videos/drawer_g1_035.svg](videos/drawer_g1_035.svg) |
| drawer_g1 | 42000163 | true | — | 0.36 (n=1) | 0f89c774b0bd | [videos/drawer_g1_037.svg](videos/drawer_g1_037.svg) |
| drawer_g1 | 42000164 | true | — | 0.48 (n=1) | d05fcb662f08 | [videos/drawer_g1_038.svg](videos/drawer_g1_038.svg) |
| drawer_g1 | 42000155 | true | — | 0.36 (n=1) | d6b82e052e6d | [videos/drawer_g1_029.svg](videos/drawer_g1_029.svg) |
| drawer_g1 | 42000165 | true | — | 0.44 (n=1) | 96011d34d61e | [videos/drawer_g1_039.svg](videos/drawer_g1_039.svg) |
| drawer_g1 | 42000167 | true | — | 0.38 (n=1) | 1dad70e5af92 | [videos/drawer_g1_041.svg](videos/drawer_g1_041.svg) |
| drawer_g1 | 42000168 | true | — | 0.38 (n=1) | dc6b8ec84127 | [videos/drawer_g1_042.svg](videos/drawer_g1_042.svg) |
| drawer_g1 | 42000169 | true | — | 0.38 (n=1) | 9887302de71a | [videos/drawer_g1_043.svg](videos/drawer_g1_043.svg) |
| drawer_g1 | 42000144 | true | — | 0.38 (n=1) | 10d7ff893a6e | [videos/drawer_g1_018.svg](videos/drawer_g1_018.svg) |
| drawer_g1 | 42000170 | true | — | 0.44 (n=1) | 7b224f80eb41 | [videos/drawer_g1_044.svg](videos/drawer_g1_044.svg) |
| drawer_g1 | 42000172 | true | — | 0.44 (n=1) | e80e40904b8f | [videos/drawer_g1_046.svg](videos/drawer_g1_046.svg) |
| drawer_g1 | 42000173 | true | — | 0.46 (n=1) | 14bd7221e714 | [videos/drawer_g1_047.svg](videos/drawer_g1_047.svg) |
| drawer_g1 | 42000174 | true | — | 0.44 (n=1) | cd9b5a63196f | [videos/drawer_g1_048.svg](videos/drawer_g1_048.svg) |
| drawer_g1 | 42000175 | true | — | 0.44 (n=1) | 998b9505ed68 | [videos/drawer_g1_049.svg](videos/drawer_g1_049.svg) |
| drawer_g1 | 42000166 | true | — | 0.38 (n=1) | 61d1d05e2b29 | [videos/drawer_g1_040.svg](videos/drawer_g1_040.svg) |
| drawer_g1 | 42000162 | true | — | 0.42 (n=1) | abaf2a5da324 | [videos/drawer_g1_036.svg](videos/drawer_g1_036.svg) |
| lever_latch_g1 | 42010133 | true | — | 0.40 (n=1) | 247386e873cd | [videos/lever_latch_g1_000.svg](videos/lever_latch_g1_000.svg) |
| lever_latch_g1 | 42010136 | true | — | 0.48 (n=1) | 9f5f4cd1d6ec | [videos/lever_latch_g1_003.svg](videos/lever_latch_g1_003.svg) |
| lever_latch_g1 | 42010137 | true | — | 0.46 (n=1) | 066149495309 | [videos/lever_latch_g1_004.svg](videos/lever_latch_g1_004.svg) |
| lever_latch_g1 | 42010138 | true | — | 0.42 (n=1) | 49f5f2b0fa37 | [videos/lever_latch_g1_005.svg](videos/lever_latch_g1_005.svg) |
| lever_latch_g1 | 42010139 | true | — | 0.42 (n=1) | 4a4ce6e8724c | [videos/lever_latch_g1_006.svg](videos/lever_latch_g1_006.svg) |
| lever_latch_g1 | 42010140 | true | — | 0.40 (n=1) | f75a4ff296b6 | [videos/lever_latch_g1_007.svg](videos/lever_latch_g1_007.svg) |
| lever_latch_g1 | 42010141 | true | — | 0.42 (n=1) | 5f16f962aaaa | [videos/lever_latch_g1_008.svg](videos/lever_latch_g1_008.svg) |
| lever_latch_g1 | 42010142 | true | — | 0.44 (n=1) | 1fc85da6a9ac | [videos/lever_latch_g1_009.svg](videos/lever_latch_g1_009.svg) |
| lever_latch_g1 | 42010134 | true | — | 0.52 (n=1) | 258c563f09ab | [videos/lever_latch_g1_001.svg](videos/lever_latch_g1_001.svg) |
| lever_latch_g1 | 42010143 | true | — | 0.44 (n=1) | e06cc780bc10 | [videos/lever_latch_g1_010.svg](videos/lever_latch_g1_010.svg) |
| lever_latch_g1 | 42010145 | true | — | 0.42 (n=1) | dd79779b31fb | [videos/lever_latch_g1_012.svg](videos/lever_latch_g1_012.svg) |
| lever_latch_g1 | 42010144 | true | — | 0.42 (n=1) | dbbce56398e7 | [videos/lever_latch_g1_011.svg](videos/lever_latch_g1_011.svg) |
| lever_latch_g1 | 42010146 | true | — | 0.42 (n=1) | 319d30db6c45 | [videos/lever_latch_g1_013.svg](videos/lever_latch_g1_013.svg) |
| lever_latch_g1 | 42010148 | true | — | 0.44 (n=1) | 68418dfbd7d8 | [videos/lever_latch_g1_015.svg](videos/lever_latch_g1_015.svg) |
| lever_latch_g1 | 42010149 | true | — | 0.48 (n=1) | 4d5fa1da0c6b | [videos/lever_latch_g1_016.svg](videos/lever_latch_g1_016.svg) |
| lever_latch_g1 | 42010147 | true | — | 0.42 (n=1) | f78f88b57bf5 | [videos/lever_latch_g1_014.svg](videos/lever_latch_g1_014.svg) |
| drawer_g1 | 42000171 | true | — | 0.44 (n=1) | f6788806accb | [videos/drawer_g1_045.svg](videos/drawer_g1_045.svg) |
| lever_latch_g1 | 42010150 | true | — | 0.44 (n=1) | 31bf383db9d9 | [videos/lever_latch_g1_017.svg](videos/lever_latch_g1_017.svg) |
| lever_latch_g1 | 42010153 | true | — | 0.42 (n=1) | 9446371cf672 | [videos/lever_latch_g1_020.svg](videos/lever_latch_g1_020.svg) |
| lever_latch_g1 | 42010135 | true | — | 0.48 (n=1) | da3c90ac54fb | [videos/lever_latch_g1_002.svg](videos/lever_latch_g1_002.svg) |
| lever_latch_g1 | 42010155 | true | — | 0.42 (n=1) | 02e547ca306a | [videos/lever_latch_g1_022.svg](videos/lever_latch_g1_022.svg) |
| lever_latch_g1 | 42010156 | true | — | 0.46 (n=1) | d3107a2a2011 | [videos/lever_latch_g1_023.svg](videos/lever_latch_g1_023.svg) |
| lever_latch_g1 | 42010157 | true | — | 0.42 (n=1) | 4b7855135c45 | [videos/lever_latch_g1_024.svg](videos/lever_latch_g1_024.svg) |
| lever_latch_g1 | 42010158 | true | — | 0.42 (n=1) | 4e835194d889 | [videos/lever_latch_g1_025.svg](videos/lever_latch_g1_025.svg) |
| lever_latch_g1 | 42010151 | true | — | 0.56 (n=1) | 2caa69439ae5 | [videos/lever_latch_g1_018.svg](videos/lever_latch_g1_018.svg) |
| lever_latch_g1 | 42010159 | true | — | 0.44 (n=1) | d6234f3b5ba4 | [videos/lever_latch_g1_026.svg](videos/lever_latch_g1_026.svg) |
| lever_latch_g1 | 42010161 | true | — | 0.42 (n=1) | 8be6593d88eb | [videos/lever_latch_g1_028.svg](videos/lever_latch_g1_028.svg) |
| lever_latch_g1 | 42010162 | true | — | 0.44 (n=1) | 7ef781dfb7e5 | [videos/lever_latch_g1_029.svg](videos/lever_latch_g1_029.svg) |
| lever_latch_g1 | 42010163 | true | — | 0.54 (n=1) | 86ddcee453b2 | [videos/lever_latch_g1_030.svg](videos/lever_latch_g1_030.svg) |
| lever_latch_g1 | 42010164 | true | — | 0.42 (n=1) | 374975cfd6f0 | [videos/lever_latch_g1_031.svg](videos/lever_latch_g1_031.svg) |
| lever_latch_g1 | 42010165 | true | — | 0.42 (n=1) | 64ff9f230c2d | [videos/lever_latch_g1_032.svg](videos/lever_latch_g1_032.svg) |
| lever_latch_g1 | 42010166 | true | — | 0.42 (n=1) | 17aa21b8b973 | [videos/lever_latch_g1_033.svg](videos/lever_latch_g1_033.svg) |
| lever_latch_g1 | 42010167 | true | — | 0.54 (n=1) | 08b197a729c7 | [videos/lever_latch_g1_034.svg](videos/lever_latch_g1_034.svg) |
| lever_latch_g1 | 42010168 | true | — | 0.40 (n=1) | b35c29a143ea | [videos/lever_latch_g1_035.svg](videos/lever_latch_g1_035.svg) |
| lever_latch_g1 | 42010169 | true | — | 0.42 (n=1) | 96ad85dacfc0 | [videos/lever_latch_g1_036.svg](videos/lever_latch_g1_036.svg) |
| lever_latch_g1 | 42010170 | true | — | 0.48 (n=1) | 4b2b15e32df2 | [videos/lever_latch_g1_037.svg](videos/lever_latch_g1_037.svg) |
| lever_latch_g1 | 42010171 | true | — | 0.42 (n=1) | 12bc596a21b7 | [videos/lever_latch_g1_038.svg](videos/lever_latch_g1_038.svg) |
| lever_latch_g1 | 42010172 | true | — | 0.42 (n=1) | 7419dc2fdc1e | [videos/lever_latch_g1_039.svg](videos/lever_latch_g1_039.svg) |
| lever_latch_g1 | 42010152 | true | — | 0.42 (n=1) | 31c674a62eea | [videos/lever_latch_g1_019.svg](videos/lever_latch_g1_019.svg) |
| lever_latch_g1 | 42010173 | true | — | 0.54 (n=1) | 4fc5925f1768 | [videos/lever_latch_g1_040.svg](videos/lever_latch_g1_040.svg) |
| lever_latch_g1 | 42010175 | true | — | 0.42 (n=1) | 82fc2aa8f913 | [videos/lever_latch_g1_042.svg](videos/lever_latch_g1_042.svg) |
| lever_latch_g1 | 42010176 | true | — | 0.44 (n=1) | 8831cfff9f79 | [videos/lever_latch_g1_043.svg](videos/lever_latch_g1_043.svg) |
| lever_latch_g1 | 42010174 | true | — | 0.42 (n=1) | 4095ddc918cb | [videos/lever_latch_g1_041.svg](videos/lever_latch_g1_041.svg) |
| lever_latch_g1 | 42010177 | true | — | 0.52 (n=1) | 7030c1163c80 | [videos/lever_latch_g1_044.svg](videos/lever_latch_g1_044.svg) |
| lever_latch_g1 | 42010179 | true | — | 0.40 (n=1) | 6768c97daee0 | [videos/lever_latch_g1_046.svg](videos/lever_latch_g1_046.svg) |
| lever_latch_g1 | 42010178 | true | — | 0.42 (n=1) | e5f01172ca31 | [videos/lever_latch_g1_045.svg](videos/lever_latch_g1_045.svg) |
| lever_latch_g1 | 42010180 | true | — | 0.42 (n=1) | 3d46fa7e9306 | [videos/lever_latch_g1_047.svg](videos/lever_latch_g1_047.svg) |
| lever_latch_g1 | 42010181 | true | — | 0.56 (n=1) | a8f0e9fda9a2 | [videos/lever_latch_g1_048.svg](videos/lever_latch_g1_048.svg) |
| lever_latch_g1 | 42010182 | true | — | 0.48 (n=1) | e870e893799d | [videos/lever_latch_g1_049.svg](videos/lever_latch_g1_049.svg) |
| lever_latch_g1 | 42010154 | true | — | 0.42 (n=1) | ab3b246d9a5c | [videos/lever_latch_g1_021.svg](videos/lever_latch_g1_021.svg) |
| lever_latch_g1 | 42010160 | true | — | 0.46 (n=1) | 111393b7654a | [videos/lever_latch_g1_027.svg](videos/lever_latch_g1_027.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_g1.yaml --adapter kinema --workers 4 --out examples/kinema_nist_g1 -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_g1-kinema-rlkit_policy-20261213-152703",
  "suite": {
    "name": "kinema_nist_g1",
    "path": "suites/kinema_nist_g1.yaml",
    "sha256": "8502a5a63151d58eb982292324d20383415fbc03055fab7c412cc11038881df1",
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
    "base_seed": 42,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "drawer_g1": [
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
      "lever_latch_g1": [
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
  "started_at": "2026-12-13T23:27:03+00:00",
  "ended_at": "2026-12-13T23:28:01+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_g1.yaml",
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
    "trials": 100,
    "wall_s": 57.951,
    "trials_per_s": 1.726
  }
}
```
</details>
