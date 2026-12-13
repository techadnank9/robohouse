# Humanoid benchmark — kinema_nist_g1_weak

Robot: panda · Controller: rlkit_policy · Suite: kinema_nist_g1_weak · Run: kinema_nist_g1_weak-kinema-rlkit_policy-20261213-152808 · Date: 2026-12-13T23:28:08+00:00

100/100 reproduced exactly (n=100)

## Overall score

38.0% [mean Wilson bounds 31.3%, 46.4%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

38.0% [mean Wilson bounds 31.3%, 46.4%] (n=2 measured tasks; n=100 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drawer_g1 | n=50 | 76.0% [62.6%, 85.7%] (n=50) | 1.23 (0.79–1.98; n=38) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |
| lever_latch_g1 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | Unity-authored scene exported with Kinema (hbench-built, not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 62 (n=100 trials) |


## Failure gallery

62 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drawer_g1 | 0.196 (p99 max 1.337) | 5.532 | 181 vs 50.0 required | 3.6× | n=50 |
| lever_latch_g1 | 0.142 (p99 max 0.777) | 5.564 | 186 vs 50.0 required | 3.7× | n=50 |

Run throughput: 0.847 trials/s with 4 worker(s), 100 trials in 118.017 s.


<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drawer_g1 | 42000127 | true | — | 0.68 (n=1) | f681661f22f1 | [videos/drawer_g1_001.svg](videos/drawer_g1_001.svg) |
| drawer_g1 | 42000126 | true | — | 0.94 (n=1) | e49c3814f255 | [videos/drawer_g1_000.svg](videos/drawer_g1_000.svg) |
| drawer_g1 | 42000128 | true | — | 1.02 (n=1) | 5b31dbc3953b | [videos/drawer_g1_002.svg](videos/drawer_g1_002.svg) |
| drawer_g1 | 42000129 | false | timeout | 6.00 (n=1) | 1930ae9c4245 | [videos/drawer_g1_003.svg](videos/drawer_g1_003.svg) |
| drawer_g1 | 42000130 | true | — | 0.68 (n=1) | b3ea042260d6 | [videos/drawer_g1_004.svg](videos/drawer_g1_004.svg) |
| drawer_g1 | 42000134 | true | — | 1.18 (n=1) | b85cc1d07401 | [videos/drawer_g1_008.svg](videos/drawer_g1_008.svg) |
| drawer_g1 | 42000131 | false | timeout | 6.00 (n=1) | 374651e5bffc | [videos/drawer_g1_005.svg](videos/drawer_g1_005.svg) |
| drawer_g1 | 42000135 | true | — | 3.64 (n=1) | 42dd8dbc3761 | [videos/drawer_g1_009.svg](videos/drawer_g1_009.svg) |
| drawer_g1 | 42000132 | false | timeout | 6.00 (n=1) | 17c96decbf73 | [videos/drawer_g1_006.svg](videos/drawer_g1_006.svg) |
| drawer_g1 | 42000133 | false | timeout | 6.00 (n=1) | 28cf29e5c727 | [videos/drawer_g1_007.svg](videos/drawer_g1_007.svg) |
| drawer_g1 | 42000137 | true | — | 2.72 (n=1) | cc041603ab21 | [videos/drawer_g1_011.svg](videos/drawer_g1_011.svg) |
| drawer_g1 | 42000138 | true | — | 0.50 (n=1) | 70ad58e9096c | [videos/drawer_g1_012.svg](videos/drawer_g1_012.svg) |
| drawer_g1 | 42000140 | true | — | 1.86 (n=1) | bc27eaa1c915 | [videos/drawer_g1_014.svg](videos/drawer_g1_014.svg) |
| drawer_g1 | 42000141 | true | — | 2.12 (n=1) | c766887a18d2 | [videos/drawer_g1_015.svg](videos/drawer_g1_015.svg) |
| drawer_g1 | 42000139 | true | — | 1.76 (n=1) | af18c055e3e9 | [videos/drawer_g1_013.svg](videos/drawer_g1_013.svg) |
| drawer_g1 | 42000142 | true | — | 0.94 (n=1) | 951c97aa9c22 | [videos/drawer_g1_016.svg](videos/drawer_g1_016.svg) |
| drawer_g1 | 42000145 | true | — | 0.76 (n=1) | 7e129476cdda | [videos/drawer_g1_019.svg](videos/drawer_g1_019.svg) |
| drawer_g1 | 42000143 | true | — | 1.52 (n=1) | beced01cdd38 | [videos/drawer_g1_017.svg](videos/drawer_g1_017.svg) |
| drawer_g1 | 42000144 | true | — | 3.52 (n=1) | 09d3cec010a1 | [videos/drawer_g1_018.svg](videos/drawer_g1_018.svg) |
| drawer_g1 | 42000146 | true | — | 0.68 (n=1) | 1b8102cf7524 | [videos/drawer_g1_020.svg](videos/drawer_g1_020.svg) |
| drawer_g1 | 42000147 | true | — | 0.64 (n=1) | bc71207f33c6 | [videos/drawer_g1_021.svg](videos/drawer_g1_021.svg) |
| drawer_g1 | 42000136 | true | — | 1.14 (n=1) | af3737105521 | [videos/drawer_g1_010.svg](videos/drawer_g1_010.svg) |
| drawer_g1 | 42000150 | true | — | 2.00 (n=1) | ea8cbca01055 | [videos/drawer_g1_024.svg](videos/drawer_g1_024.svg) |
| drawer_g1 | 42000149 | false | timeout | 6.00 (n=1) | f49e88b9cb6b | [videos/drawer_g1_023.svg](videos/drawer_g1_023.svg) |
| drawer_g1 | 42000148 | false | timeout | 6.00 (n=1) | 0ef7dc82405a | [videos/drawer_g1_022.svg](videos/drawer_g1_022.svg) |
| drawer_g1 | 42000152 | true | — | 4.80 (n=1) | 0cb0f5ac0a18 | [videos/drawer_g1_026.svg](videos/drawer_g1_026.svg) |
| drawer_g1 | 42000153 | true | — | 2.22 (n=1) | bfdfedbbcae7 | [videos/drawer_g1_027.svg](videos/drawer_g1_027.svg) |
| drawer_g1 | 42000155 | false | timeout | 6.00 (n=1) | 57160a16e9ea | [videos/drawer_g1_029.svg](videos/drawer_g1_029.svg) |
| drawer_g1 | 42000156 | true | — | 0.70 (n=1) | 43e4bc6a5f4c | [videos/drawer_g1_030.svg](videos/drawer_g1_030.svg) |
| drawer_g1 | 42000157 | true | — | 0.84 (n=1) | 8dcf4e6c3fe3 | [videos/drawer_g1_031.svg](videos/drawer_g1_031.svg) |
| drawer_g1 | 42000158 | true | — | 4.48 (n=1) | b6b8d86f41ad | [videos/drawer_g1_032.svg](videos/drawer_g1_032.svg) |
| drawer_g1 | 42000154 | true | — | 1.52 (n=1) | f26d2bb8cc1f | [videos/drawer_g1_028.svg](videos/drawer_g1_028.svg) |
| drawer_g1 | 42000159 | true | — | 1.38 (n=1) | 0dfb39d8b88e | [videos/drawer_g1_033.svg](videos/drawer_g1_033.svg) |
| drawer_g1 | 42000151 | false | timeout | 6.00 (n=1) | aaf7823901c2 | [videos/drawer_g1_025.svg](videos/drawer_g1_025.svg) |
| drawer_g1 | 42000162 | true | — | 0.80 (n=1) | f0fe1d18dfc7 | [videos/drawer_g1_036.svg](videos/drawer_g1_036.svg) |
| drawer_g1 | 42000161 | true | — | 4.44 (n=1) | eb0e23bfe0fd | [videos/drawer_g1_035.svg](videos/drawer_g1_035.svg) |
| drawer_g1 | 42000165 | true | — | 0.42 (n=1) | 12a9446c4d58 | [videos/drawer_g1_039.svg](videos/drawer_g1_039.svg) |
| drawer_g1 | 42000160 | false | timeout | 6.00 (n=1) | df0d6986f1a9 | [videos/drawer_g1_034.svg](videos/drawer_g1_034.svg) |
| drawer_g1 | 42000166 | true | — | 0.78 (n=1) | 250157a18d9e | [videos/drawer_g1_040.svg](videos/drawer_g1_040.svg) |
| drawer_g1 | 42000164 | true | — | 5.38 (n=1) | 3e09afc69aa0 | [videos/drawer_g1_038.svg](videos/drawer_g1_038.svg) |
| drawer_g1 | 42000168 | true | — | 1.62 (n=1) | ae7852b8e7d1 | [videos/drawer_g1_042.svg](videos/drawer_g1_042.svg) |
| drawer_g1 | 42000163 | false | timeout | 6.00 (n=1) | 2cf7ba4a4e94 | [videos/drawer_g1_037.svg](videos/drawer_g1_037.svg) |
| drawer_g1 | 42000167 | false | timeout | 6.00 (n=1) | 1a9948b60743 | [videos/drawer_g1_041.svg](videos/drawer_g1_041.svg) |
| drawer_g1 | 42000169 | true | — | 1.94 (n=1) | dd13a7f0a49a | [videos/drawer_g1_043.svg](videos/drawer_g1_043.svg) |
| drawer_g1 | 42000170 | false | timeout | 6.00 (n=1) | f878ff943a9a | [videos/drawer_g1_044.svg](videos/drawer_g1_044.svg) |
| drawer_g1 | 42000172 | true | — | 1.12 (n=1) | 9a977c1a9aa4 | [videos/drawer_g1_046.svg](videos/drawer_g1_046.svg) |
| drawer_g1 | 42000171 | true | — | 1.28 (n=1) | 55c8fe15f5c1 | [videos/drawer_g1_045.svg](videos/drawer_g1_045.svg) |
| drawer_g1 | 42000174 | true | — | 1.12 (n=1) | e7b6c74b4c42 | [videos/drawer_g1_048.svg](videos/drawer_g1_048.svg) |
| drawer_g1 | 42000175 | true | — | 0.64 (n=1) | 3a5f4defee8f | [videos/drawer_g1_049.svg](videos/drawer_g1_049.svg) |
| drawer_g1 | 42000173 | true | — | 1.36 (n=1) | 691471256964 | [videos/drawer_g1_047.svg](videos/drawer_g1_047.svg) |
| lever_latch_g1 | 42010135 | false | timeout | 5.00 (n=1) | 87847688ad91 | [videos/lever_latch_g1_002.svg](videos/lever_latch_g1_002.svg) |
| lever_latch_g1 | 42010137 | false | timeout | 5.00 (n=1) | fe082dae6870 | [videos/lever_latch_g1_004.svg](videos/lever_latch_g1_004.svg) |
| lever_latch_g1 | 42010134 | false | timeout | 5.00 (n=1) | d16bd38f4b35 | [videos/lever_latch_g1_001.svg](videos/lever_latch_g1_001.svg) |
| lever_latch_g1 | 42010139 | false | timeout | 5.00 (n=1) | ee8be61c238b | [videos/lever_latch_g1_006.svg](videos/lever_latch_g1_006.svg) |
| lever_latch_g1 | 42010133 | false | timeout | 5.00 (n=1) | 71449dac8741 | [videos/lever_latch_g1_000.svg](videos/lever_latch_g1_000.svg) |
| lever_latch_g1 | 42010138 | false | timeout | 5.00 (n=1) | 3d4bc53e1644 | [videos/lever_latch_g1_005.svg](videos/lever_latch_g1_005.svg) |
| lever_latch_g1 | 42010141 | false | timeout | 5.00 (n=1) | f1bbccbbc230 | [videos/lever_latch_g1_008.svg](videos/lever_latch_g1_008.svg) |
| lever_latch_g1 | 42010140 | false | timeout | 5.00 (n=1) | aabd43597069 | [videos/lever_latch_g1_007.svg](videos/lever_latch_g1_007.svg) |
| lever_latch_g1 | 42010143 | false | timeout | 5.00 (n=1) | 51626906ff48 | [videos/lever_latch_g1_010.svg](videos/lever_latch_g1_010.svg) |
| lever_latch_g1 | 42010136 | false | timeout | 5.00 (n=1) | 50c8bfab04ea | [videos/lever_latch_g1_003.svg](videos/lever_latch_g1_003.svg) |
| lever_latch_g1 | 42010145 | false | timeout | 5.00 (n=1) | 8a479d7354a6 | [videos/lever_latch_g1_012.svg](videos/lever_latch_g1_012.svg) |
| lever_latch_g1 | 42010144 | false | timeout | 5.00 (n=1) | 4e0cb98676c7 | [videos/lever_latch_g1_011.svg](videos/lever_latch_g1_011.svg) |
| lever_latch_g1 | 42010147 | false | timeout | 5.00 (n=1) | 5aa4cbc36943 | [videos/lever_latch_g1_014.svg](videos/lever_latch_g1_014.svg) |
| lever_latch_g1 | 42010142 | false | timeout | 5.00 (n=1) | 1fca1e5a4400 | [videos/lever_latch_g1_009.svg](videos/lever_latch_g1_009.svg) |
| lever_latch_g1 | 42010148 | false | timeout | 5.00 (n=1) | cff2332ba087 | [videos/lever_latch_g1_015.svg](videos/lever_latch_g1_015.svg) |
| lever_latch_g1 | 42010149 | false | timeout | 5.00 (n=1) | cac58dce11b5 | [videos/lever_latch_g1_016.svg](videos/lever_latch_g1_016.svg) |
| lever_latch_g1 | 42010151 | false | timeout | 5.00 (n=1) | aed03975f411 | [videos/lever_latch_g1_018.svg](videos/lever_latch_g1_018.svg) |
| lever_latch_g1 | 42010152 | false | timeout | 5.00 (n=1) | 4327ffc8df4b | [videos/lever_latch_g1_019.svg](videos/lever_latch_g1_019.svg) |
| lever_latch_g1 | 42010146 | false | timeout | 5.00 (n=1) | 4e4ab351d0ac | [videos/lever_latch_g1_013.svg](videos/lever_latch_g1_013.svg) |
| lever_latch_g1 | 42010153 | false | timeout | 5.00 (n=1) | 8d7f9b6d102b | [videos/lever_latch_g1_020.svg](videos/lever_latch_g1_020.svg) |
| lever_latch_g1 | 42010154 | false | timeout | 5.00 (n=1) | 2c19095b0c6f | [videos/lever_latch_g1_021.svg](videos/lever_latch_g1_021.svg) |
| lever_latch_g1 | 42010150 | false | timeout | 5.00 (n=1) | cd9d79ff69fb | [videos/lever_latch_g1_017.svg](videos/lever_latch_g1_017.svg) |
| lever_latch_g1 | 42010155 | false | timeout | 5.00 (n=1) | 7b07b4d99803 | [videos/lever_latch_g1_022.svg](videos/lever_latch_g1_022.svg) |
| lever_latch_g1 | 42010157 | false | timeout | 5.00 (n=1) | 2e8bec647494 | [videos/lever_latch_g1_024.svg](videos/lever_latch_g1_024.svg) |
| lever_latch_g1 | 42010158 | false | timeout | 5.00 (n=1) | b8cab9c1c6a1 | [videos/lever_latch_g1_025.svg](videos/lever_latch_g1_025.svg) |
| lever_latch_g1 | 42010156 | false | timeout | 5.00 (n=1) | 9551d86e30ba | [videos/lever_latch_g1_023.svg](videos/lever_latch_g1_023.svg) |
| lever_latch_g1 | 42010159 | false | timeout | 5.00 (n=1) | 2edbf1213a75 | [videos/lever_latch_g1_026.svg](videos/lever_latch_g1_026.svg) |
| lever_latch_g1 | 42010160 | false | timeout | 5.00 (n=1) | 4c5b1ddc8ca2 | [videos/lever_latch_g1_027.svg](videos/lever_latch_g1_027.svg) |
| lever_latch_g1 | 42010161 | false | timeout | 5.00 (n=1) | 3af3778ea7ac | [videos/lever_latch_g1_028.svg](videos/lever_latch_g1_028.svg) |
| lever_latch_g1 | 42010162 | false | timeout | 5.00 (n=1) | 45418972b10f | [videos/lever_latch_g1_029.svg](videos/lever_latch_g1_029.svg) |
| lever_latch_g1 | 42010165 | false | timeout | 5.00 (n=1) | 5c36d4be0315 | [videos/lever_latch_g1_032.svg](videos/lever_latch_g1_032.svg) |
| lever_latch_g1 | 42010164 | false | timeout | 5.00 (n=1) | 69763389be41 | [videos/lever_latch_g1_031.svg](videos/lever_latch_g1_031.svg) |
| lever_latch_g1 | 42010163 | false | timeout | 5.00 (n=1) | 5224e91fdc05 | [videos/lever_latch_g1_030.svg](videos/lever_latch_g1_030.svg) |
| lever_latch_g1 | 42010167 | false | timeout | 5.00 (n=1) | cf4466b564a6 | [videos/lever_latch_g1_034.svg](videos/lever_latch_g1_034.svg) |
| lever_latch_g1 | 42010166 | false | timeout | 5.00 (n=1) | a1cd8a727afe | [videos/lever_latch_g1_033.svg](videos/lever_latch_g1_033.svg) |
| lever_latch_g1 | 42010168 | false | timeout | 5.00 (n=1) | e4392296bad7 | [videos/lever_latch_g1_035.svg](videos/lever_latch_g1_035.svg) |
| lever_latch_g1 | 42010169 | false | timeout | 5.00 (n=1) | 76965859cf82 | [videos/lever_latch_g1_036.svg](videos/lever_latch_g1_036.svg) |
| lever_latch_g1 | 42010170 | false | timeout | 5.00 (n=1) | a8750e4eda0d | [videos/lever_latch_g1_037.svg](videos/lever_latch_g1_037.svg) |
| lever_latch_g1 | 42010172 | false | timeout | 5.00 (n=1) | 845f4ba11607 | [videos/lever_latch_g1_039.svg](videos/lever_latch_g1_039.svg) |
| lever_latch_g1 | 42010171 | false | timeout | 5.00 (n=1) | b5ca19dad30f | [videos/lever_latch_g1_038.svg](videos/lever_latch_g1_038.svg) |
| lever_latch_g1 | 42010174 | false | timeout | 5.00 (n=1) | 49e360d38034 | [videos/lever_latch_g1_041.svg](videos/lever_latch_g1_041.svg) |
| lever_latch_g1 | 42010177 | false | timeout | 5.00 (n=1) | de9272130554 | [videos/lever_latch_g1_044.svg](videos/lever_latch_g1_044.svg) |
| lever_latch_g1 | 42010175 | false | timeout | 5.00 (n=1) | 2bf33562b841 | [videos/lever_latch_g1_042.svg](videos/lever_latch_g1_042.svg) |
| lever_latch_g1 | 42010173 | false | timeout | 5.00 (n=1) | 396eaca118c2 | [videos/lever_latch_g1_040.svg](videos/lever_latch_g1_040.svg) |
| lever_latch_g1 | 42010178 | false | timeout | 5.00 (n=1) | add015a26d1b | [videos/lever_latch_g1_045.svg](videos/lever_latch_g1_045.svg) |
| lever_latch_g1 | 42010179 | false | timeout | 5.00 (n=1) | d3092dfb35e0 | [videos/lever_latch_g1_046.svg](videos/lever_latch_g1_046.svg) |
| lever_latch_g1 | 42010176 | false | timeout | 5.00 (n=1) | bf2e37ea7415 | [videos/lever_latch_g1_043.svg](videos/lever_latch_g1_043.svg) |
| lever_latch_g1 | 42010180 | false | timeout | 5.00 (n=1) | eb44e2bf87ad | [videos/lever_latch_g1_047.svg](videos/lever_latch_g1_047.svg) |
| lever_latch_g1 | 42010181 | false | timeout | 5.00 (n=1) | 269486c5cf5b | [videos/lever_latch_g1_048.svg](videos/lever_latch_g1_048.svg) |
| lever_latch_g1 | 42010182 | false | timeout | 5.00 (n=1) | 6bc60aca7b7c | [videos/lever_latch_g1_049.svg](videos/lever_latch_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_nist_g1_weak.yaml --adapter kinema --workers 4 --out examples/kinema_nist_g1 -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_nist_g1_weak-kinema-rlkit_policy-20261213-152808",
  "suite": {
    "name": "kinema_nist_g1_weak",
    "path": "suites/kinema_nist_g1_weak.yaml",
    "sha256": "abf0f6fd7087f74832c83ec82a1eafa124dee37a99879981ebeaac759ee7efa6",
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
  "started_at": "2026-12-13T23:28:08+00:00",
  "ended_at": "2026-12-13T23:30:06+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_nist_g1_weak.yaml",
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
    "wall_s": 118.017,
    "trials_per_s": 0.847
  }
}
```
</details>
