# Humanoid benchmark — kinema_tutorial_weak

Robot: panda · Controller: rlkit_policy · Suite: kinema_tutorial_weak · Run: kinema_tutorial_weak-kinema-rlkit_policy-20261213-132441 · Date: 2026-12-13T21:24:41+00:00

50/50 reproduced exactly (n=50)

## Overall score

12.0% [mean Wilson bounds 5.6%, 23.8%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

12.0% [mean Wilson bounds 5.6%, 23.8%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| tutorial_reach | n=50 | 12.0% [5.6%, 23.8%] (n=50) | 0.40 (0.30–0.45; n=6) | 0.00 (n=50) | Kinema tutorial (Unity export) | specified |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 44 (n=50 trials) |


## Failure gallery

44 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| tutorial_reach | 0.060 (p99 max 0.096) | 1.087 | 873 vs 50.0 required | 17.5× | n=50 |

Run throughput: 4.212 trials/s with 1 worker(s), 50 trials in 11.872 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| tutorial_reach | 42000126 | false | timeout | 3.00 (n=1) | 2553a12df3a2 | [videos/tutorial_reach_000.svg](videos/tutorial_reach_000.svg) |
| tutorial_reach | 42000127 | false | timeout | 3.00 (n=1) | 6241ab367046 | [videos/tutorial_reach_001.svg](videos/tutorial_reach_001.svg) |
| tutorial_reach | 42000128 | false | timeout | 3.00 (n=1) | 066ca42d89d4 | [videos/tutorial_reach_002.svg](videos/tutorial_reach_002.svg) |
| tutorial_reach | 42000129 | true | — | 0.46 (n=1) | 1ad82e5dc40a | [videos/tutorial_reach_003.svg](videos/tutorial_reach_003.svg) |
| tutorial_reach | 42000130 | false | timeout | 3.00 (n=1) | 09c31deebcc5 | [videos/tutorial_reach_004.svg](videos/tutorial_reach_004.svg) |
| tutorial_reach | 42000131 | false | timeout | 3.00 (n=1) | c645aded9624 | [videos/tutorial_reach_005.svg](videos/tutorial_reach_005.svg) |
| tutorial_reach | 42000132 | false | timeout | 3.00 (n=1) | 0702a9ff5a23 | [videos/tutorial_reach_006.svg](videos/tutorial_reach_006.svg) |
| tutorial_reach | 42000133 | true | — | 0.66 (n=1) | 01f32f4c7b89 | [videos/tutorial_reach_007.svg](videos/tutorial_reach_007.svg) |
| tutorial_reach | 42000134 | false | timeout | 3.00 (n=1) | ba05280d060a | [videos/tutorial_reach_008.svg](videos/tutorial_reach_008.svg) |
| tutorial_reach | 42000135 | false | timeout | 3.00 (n=1) | 08da8de89ae7 | [videos/tutorial_reach_009.svg](videos/tutorial_reach_009.svg) |
| tutorial_reach | 42000136 | true | — | 0.26 (n=1) | a3c983557f53 | [videos/tutorial_reach_010.svg](videos/tutorial_reach_010.svg) |
| tutorial_reach | 42000137 | false | timeout | 3.00 (n=1) | 16abdcd59571 | [videos/tutorial_reach_011.svg](videos/tutorial_reach_011.svg) |
| tutorial_reach | 42000138 | false | timeout | 3.00 (n=1) | 382155e407a5 | [videos/tutorial_reach_012.svg](videos/tutorial_reach_012.svg) |
| tutorial_reach | 42000139 | false | timeout | 3.00 (n=1) | 62a8b9beabf3 | [videos/tutorial_reach_013.svg](videos/tutorial_reach_013.svg) |
| tutorial_reach | 42000140 | false | timeout | 3.00 (n=1) | 157a3451e864 | [videos/tutorial_reach_014.svg](videos/tutorial_reach_014.svg) |
| tutorial_reach | 42000141 | false | timeout | 3.00 (n=1) | 386b08d6bb7d | [videos/tutorial_reach_015.svg](videos/tutorial_reach_015.svg) |
| tutorial_reach | 42000142 | false | timeout | 3.00 (n=1) | 73b1474dfc23 | [videos/tutorial_reach_016.svg](videos/tutorial_reach_016.svg) |
| tutorial_reach | 42000143 | false | timeout | 3.00 (n=1) | e2423d8caadb | [videos/tutorial_reach_017.svg](videos/tutorial_reach_017.svg) |
| tutorial_reach | 42000144 | false | timeout | 3.00 (n=1) | f5b8f816ab79 | [videos/tutorial_reach_018.svg](videos/tutorial_reach_018.svg) |
| tutorial_reach | 42000145 | true | — | 0.24 (n=1) | 525ff6e46aff | [videos/tutorial_reach_019.svg](videos/tutorial_reach_019.svg) |
| tutorial_reach | 42000146 | false | timeout | 3.00 (n=1) | ff91f1279f32 | [videos/tutorial_reach_020.svg](videos/tutorial_reach_020.svg) |
| tutorial_reach | 42000147 | false | timeout | 3.00 (n=1) | 1cdd179d529b | [videos/tutorial_reach_021.svg](videos/tutorial_reach_021.svg) |
| tutorial_reach | 42000148 | false | timeout | 3.00 (n=1) | df01c8727c90 | [videos/tutorial_reach_022.svg](videos/tutorial_reach_022.svg) |
| tutorial_reach | 42000149 | false | timeout | 3.00 (n=1) | ec16367241b0 | [videos/tutorial_reach_023.svg](videos/tutorial_reach_023.svg) |
| tutorial_reach | 42000150 | false | timeout | 3.00 (n=1) | a408ed451201 | [videos/tutorial_reach_024.svg](videos/tutorial_reach_024.svg) |
| tutorial_reach | 42000151 | false | timeout | 3.00 (n=1) | a8510f00c1ab | [videos/tutorial_reach_025.svg](videos/tutorial_reach_025.svg) |
| tutorial_reach | 42000152 | false | timeout | 3.00 (n=1) | e73f412844b7 | [videos/tutorial_reach_026.svg](videos/tutorial_reach_026.svg) |
| tutorial_reach | 42000153 | false | timeout | 3.00 (n=1) | 373f41276c11 | [videos/tutorial_reach_027.svg](videos/tutorial_reach_027.svg) |
| tutorial_reach | 42000154 | false | timeout | 3.00 (n=1) | d4e1d476ec29 | [videos/tutorial_reach_028.svg](videos/tutorial_reach_028.svg) |
| tutorial_reach | 42000155 | false | timeout | 3.00 (n=1) | 64c82c620d5c | [videos/tutorial_reach_029.svg](videos/tutorial_reach_029.svg) |
| tutorial_reach | 42000156 | false | timeout | 3.00 (n=1) | 24deb78d4f33 | [videos/tutorial_reach_030.svg](videos/tutorial_reach_030.svg) |
| tutorial_reach | 42000157 | false | timeout | 3.00 (n=1) | 44e928f76397 | [videos/tutorial_reach_031.svg](videos/tutorial_reach_031.svg) |
| tutorial_reach | 42000158 | false | timeout | 3.00 (n=1) | 12136c2a4ce0 | [videos/tutorial_reach_032.svg](videos/tutorial_reach_032.svg) |
| tutorial_reach | 42000159 | false | timeout | 3.00 (n=1) | c6fdce7178eb | [videos/tutorial_reach_033.svg](videos/tutorial_reach_033.svg) |
| tutorial_reach | 42000160 | false | timeout | 3.00 (n=1) | 9b12fc58c5aa | [videos/tutorial_reach_034.svg](videos/tutorial_reach_034.svg) |
| tutorial_reach | 42000161 | true | — | 0.40 (n=1) | 48323c1240ba | [videos/tutorial_reach_035.svg](videos/tutorial_reach_035.svg) |
| tutorial_reach | 42000162 | false | timeout | 3.00 (n=1) | 8babbf5c6917 | [videos/tutorial_reach_036.svg](videos/tutorial_reach_036.svg) |
| tutorial_reach | 42000163 | false | timeout | 3.00 (n=1) | afc4c773b8b5 | [videos/tutorial_reach_037.svg](videos/tutorial_reach_037.svg) |
| tutorial_reach | 42000164 | false | timeout | 3.00 (n=1) | ecb7cedfe6e2 | [videos/tutorial_reach_038.svg](videos/tutorial_reach_038.svg) |
| tutorial_reach | 42000165 | true | — | 0.40 (n=1) | 306126b3187f | [videos/tutorial_reach_039.svg](videos/tutorial_reach_039.svg) |
| tutorial_reach | 42000166 | false | timeout | 3.00 (n=1) | 51e9ef3a3c4f | [videos/tutorial_reach_040.svg](videos/tutorial_reach_040.svg) |
| tutorial_reach | 42000167 | false | timeout | 3.00 (n=1) | f773d3e9cc59 | [videos/tutorial_reach_041.svg](videos/tutorial_reach_041.svg) |
| tutorial_reach | 42000168 | false | timeout | 3.00 (n=1) | 07bd36c795da | [videos/tutorial_reach_042.svg](videos/tutorial_reach_042.svg) |
| tutorial_reach | 42000169 | false | timeout | 3.00 (n=1) | 685a5ba23cbb | [videos/tutorial_reach_043.svg](videos/tutorial_reach_043.svg) |
| tutorial_reach | 42000170 | false | timeout | 3.00 (n=1) | ff7a9bf603a6 | [videos/tutorial_reach_044.svg](videos/tutorial_reach_044.svg) |
| tutorial_reach | 42000171 | false | timeout | 3.00 (n=1) | 86cd3bceaaf2 | [videos/tutorial_reach_045.svg](videos/tutorial_reach_045.svg) |
| tutorial_reach | 42000172 | false | timeout | 3.00 (n=1) | 4c14be8d9e44 | [videos/tutorial_reach_046.svg](videos/tutorial_reach_046.svg) |
| tutorial_reach | 42000173 | false | timeout | 3.00 (n=1) | 25afb3635de4 | [videos/tutorial_reach_047.svg](videos/tutorial_reach_047.svg) |
| tutorial_reach | 42000174 | false | timeout | 3.00 (n=1) | 16bebb61cced | [videos/tutorial_reach_048.svg](videos/tutorial_reach_048.svg) |
| tutorial_reach | 42000175 | false | timeout | 3.00 (n=1) | 4ddde46e7843 | [videos/tutorial_reach_049.svg](videos/tutorial_reach_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_tutorial_weak.yaml --adapter kinema --out examples/kinema -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_tutorial_weak-kinema-rlkit_policy-20261213-132441",
  "suite": {
    "name": "kinema_tutorial_weak",
    "path": "suites/kinema_tutorial_weak.yaml",
    "sha256": "dbf0d6197988a2f665dc4be312ad4b3360619ba31d16eec5d53a65eae7419fe2",
    "n_tasks": 1,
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
      "tutorial_reach": [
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
      ]
    }
  },
  "git": {
    "commit": "8db08b130c99bd7fe9041aae2a3f18ba6ea63f7a",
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
  "started_at": "2026-12-13T21:24:41+00:00",
  "ended_at": "2026-12-13T21:24:52+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_tutorial_weak.yaml",
    "--adapter",
    "kinema",
    "--out",
    "examples/kinema",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 1,
    "trials": 50,
    "wall_s": 11.872,
    "trials_per_s": 4.212
  }
}
```
</details>
