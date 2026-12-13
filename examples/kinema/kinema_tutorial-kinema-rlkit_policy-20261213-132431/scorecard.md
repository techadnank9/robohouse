# Humanoid benchmark — kinema_tutorial

Robot: panda · Controller: rlkit_policy · Suite: kinema_tutorial · Run: kinema_tutorial-kinema-rlkit_policy-20261213-132431 · Date: 2026-12-13T21:24:31+00:00

50/50 reproduced exactly (n=50)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| tutorial_reach | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 0.32 (0.28–0.40; n=50) | 0.00 (n=50) | Kinema tutorial (Unity export) | specified |


## Failure breakdown

No failures (n=50 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| tutorial_reach | 0.068 (p99 max 1.265) | 1.092 | 867 vs 50.0 required | 17.3× | n=50 |

Run throughput: 10.42 trials/s with 1 worker(s), 50 trials in 4.799 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| tutorial_reach | 42000126 | true | — | 0.28 (n=1) | 8427b0c60f73 | [videos/tutorial_reach_000.svg](videos/tutorial_reach_000.svg) |
| tutorial_reach | 42000127 | true | — | 0.42 (n=1) | 28bb4622da14 | [videos/tutorial_reach_001.svg](videos/tutorial_reach_001.svg) |
| tutorial_reach | 42000128 | true | — | 0.42 (n=1) | 4d60da573ba0 | [videos/tutorial_reach_002.svg](videos/tutorial_reach_002.svg) |
| tutorial_reach | 42000129 | true | — | 0.30 (n=1) | eee455ca97f7 | [videos/tutorial_reach_003.svg](videos/tutorial_reach_003.svg) |
| tutorial_reach | 42000130 | true | — | 0.48 (n=1) | 6671349bc11f | [videos/tutorial_reach_004.svg](videos/tutorial_reach_004.svg) |
| tutorial_reach | 42000131 | true | — | 0.40 (n=1) | 57d22aca2c8f | [videos/tutorial_reach_005.svg](videos/tutorial_reach_005.svg) |
| tutorial_reach | 42000132 | true | — | 0.28 (n=1) | aaf75cf80afb | [videos/tutorial_reach_006.svg](videos/tutorial_reach_006.svg) |
| tutorial_reach | 42000133 | true | — | 0.32 (n=1) | 1898334fe3a6 | [videos/tutorial_reach_007.svg](videos/tutorial_reach_007.svg) |
| tutorial_reach | 42000134 | true | — | 0.32 (n=1) | 057386f19c12 | [videos/tutorial_reach_008.svg](videos/tutorial_reach_008.svg) |
| tutorial_reach | 42000135 | true | — | 0.38 (n=1) | 95b46bfaadd9 | [videos/tutorial_reach_009.svg](videos/tutorial_reach_009.svg) |
| tutorial_reach | 42000136 | true | — | 0.32 (n=1) | 6403da02333b | [videos/tutorial_reach_010.svg](videos/tutorial_reach_010.svg) |
| tutorial_reach | 42000137 | true | — | 0.44 (n=1) | 048d74c9ce73 | [videos/tutorial_reach_011.svg](videos/tutorial_reach_011.svg) |
| tutorial_reach | 42000138 | true | — | 0.46 (n=1) | a33de31ca514 | [videos/tutorial_reach_012.svg](videos/tutorial_reach_012.svg) |
| tutorial_reach | 42000139 | true | — | 0.36 (n=1) | 41331738efde | [videos/tutorial_reach_013.svg](videos/tutorial_reach_013.svg) |
| tutorial_reach | 42000140 | true | — | 0.32 (n=1) | 8a9921569d15 | [videos/tutorial_reach_014.svg](videos/tutorial_reach_014.svg) |
| tutorial_reach | 42000141 | true | — | 0.30 (n=1) | 522a63e13a1b | [videos/tutorial_reach_015.svg](videos/tutorial_reach_015.svg) |
| tutorial_reach | 42000142 | true | — | 0.32 (n=1) | 2b3944265f96 | [videos/tutorial_reach_016.svg](videos/tutorial_reach_016.svg) |
| tutorial_reach | 42000143 | true | — | 0.26 (n=1) | f4a3f6d84b65 | [videos/tutorial_reach_017.svg](videos/tutorial_reach_017.svg) |
| tutorial_reach | 42000144 | true | — | 0.26 (n=1) | 1dfee7070956 | [videos/tutorial_reach_018.svg](videos/tutorial_reach_018.svg) |
| tutorial_reach | 42000145 | true | — | 0.22 (n=1) | b8823a47fa04 | [videos/tutorial_reach_019.svg](videos/tutorial_reach_019.svg) |
| tutorial_reach | 42000146 | true | — | 0.30 (n=1) | 1893f33b7751 | [videos/tutorial_reach_020.svg](videos/tutorial_reach_020.svg) |
| tutorial_reach | 42000147 | true | — | 0.44 (n=1) | 5596f5c2ff31 | [videos/tutorial_reach_021.svg](videos/tutorial_reach_021.svg) |
| tutorial_reach | 42000148 | true | — | 0.26 (n=1) | bec6fea701b8 | [videos/tutorial_reach_022.svg](videos/tutorial_reach_022.svg) |
| tutorial_reach | 42000149 | true | — | 0.30 (n=1) | a796d1bbcab5 | [videos/tutorial_reach_023.svg](videos/tutorial_reach_023.svg) |
| tutorial_reach | 42000150 | true | — | 0.32 (n=1) | 832c0e5bbebd | [videos/tutorial_reach_024.svg](videos/tutorial_reach_024.svg) |
| tutorial_reach | 42000151 | true | — | 0.30 (n=1) | 11b5f91b40cc | [videos/tutorial_reach_025.svg](videos/tutorial_reach_025.svg) |
| tutorial_reach | 42000152 | true | — | 0.48 (n=1) | 73a3ab1ab870 | [videos/tutorial_reach_026.svg](videos/tutorial_reach_026.svg) |
| tutorial_reach | 42000153 | true | — | 0.36 (n=1) | 90e57cb0da6a | [videos/tutorial_reach_027.svg](videos/tutorial_reach_027.svg) |
| tutorial_reach | 42000154 | true | — | 0.40 (n=1) | 871305c483f3 | [videos/tutorial_reach_028.svg](videos/tutorial_reach_028.svg) |
| tutorial_reach | 42000155 | true | — | 0.28 (n=1) | d72764c28472 | [videos/tutorial_reach_029.svg](videos/tutorial_reach_029.svg) |
| tutorial_reach | 42000156 | true | — | 0.26 (n=1) | 0909fa21a3fa | [videos/tutorial_reach_030.svg](videos/tutorial_reach_030.svg) |
| tutorial_reach | 42000157 | true | — | 0.28 (n=1) | f35c6045f971 | [videos/tutorial_reach_031.svg](videos/tutorial_reach_031.svg) |
| tutorial_reach | 42000158 | true | — | 0.36 (n=1) | 93e165d43e99 | [videos/tutorial_reach_032.svg](videos/tutorial_reach_032.svg) |
| tutorial_reach | 42000159 | true | — | 0.30 (n=1) | 281fa30e28f2 | [videos/tutorial_reach_033.svg](videos/tutorial_reach_033.svg) |
| tutorial_reach | 42000160 | true | — | 0.40 (n=1) | e7e6b5d3744b | [videos/tutorial_reach_034.svg](videos/tutorial_reach_034.svg) |
| tutorial_reach | 42000161 | true | — | 0.28 (n=1) | 3884e2c0a66c | [videos/tutorial_reach_035.svg](videos/tutorial_reach_035.svg) |
| tutorial_reach | 42000162 | true | — | 0.26 (n=1) | ef1682339b9a | [videos/tutorial_reach_036.svg](videos/tutorial_reach_036.svg) |
| tutorial_reach | 42000163 | true | — | 0.40 (n=1) | 2d91cceb9ad8 | [videos/tutorial_reach_037.svg](videos/tutorial_reach_037.svg) |
| tutorial_reach | 42000164 | true | — | 0.32 (n=1) | f29b9df9305c | [videos/tutorial_reach_038.svg](videos/tutorial_reach_038.svg) |
| tutorial_reach | 42000165 | true | — | 0.26 (n=1) | 6aa6ae4dbc20 | [videos/tutorial_reach_039.svg](videos/tutorial_reach_039.svg) |
| tutorial_reach | 42000166 | true | — | 0.48 (n=1) | 8c6722928d17 | [videos/tutorial_reach_040.svg](videos/tutorial_reach_040.svg) |
| tutorial_reach | 42000167 | true | — | 0.38 (n=1) | eed8f246852b | [videos/tutorial_reach_041.svg](videos/tutorial_reach_041.svg) |
| tutorial_reach | 42000168 | true | — | 0.28 (n=1) | bfb2aacb8069 | [videos/tutorial_reach_042.svg](videos/tutorial_reach_042.svg) |
| tutorial_reach | 42000169 | true | — | 0.42 (n=1) | f376cddd16d3 | [videos/tutorial_reach_043.svg](videos/tutorial_reach_043.svg) |
| tutorial_reach | 42000170 | true | — | 0.26 (n=1) | f0037dbca6a5 | [videos/tutorial_reach_044.svg](videos/tutorial_reach_044.svg) |
| tutorial_reach | 42000171 | true | — | 0.48 (n=1) | 893dddeadd07 | [videos/tutorial_reach_045.svg](videos/tutorial_reach_045.svg) |
| tutorial_reach | 42000172 | true | — | 0.32 (n=1) | a9f519305ae9 | [videos/tutorial_reach_046.svg](videos/tutorial_reach_046.svg) |
| tutorial_reach | 42000173 | true | — | 0.24 (n=1) | 9556426f3ff9 | [videos/tutorial_reach_047.svg](videos/tutorial_reach_047.svg) |
| tutorial_reach | 42000174 | true | — | 0.36 (n=1) | 5171e37b4729 | [videos/tutorial_reach_048.svg](videos/tutorial_reach_048.svg) |
| tutorial_reach | 42000175 | true | — | 0.44 (n=1) | 73f6960475fc | [videos/tutorial_reach_049.svg](videos/tutorial_reach_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/kinema_tutorial.yaml --adapter kinema --out examples/kinema -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "kinema_tutorial-kinema-rlkit_policy-20261213-132431",
  "suite": {
    "name": "kinema_tutorial",
    "path": "suites/kinema_tutorial.yaml",
    "sha256": "750776f38b6b151ecd21fa10a50656511ee7e45d648e37af18cdee4c397e32d5",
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
  "started_at": "2026-12-13T21:24:31+00:00",
  "ended_at": "2026-12-13T21:24:36+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/kinema_tutorial.yaml",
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
    "wall_s": 4.799,
    "trials_per_s": 10.42
  }
}
```
</details>
