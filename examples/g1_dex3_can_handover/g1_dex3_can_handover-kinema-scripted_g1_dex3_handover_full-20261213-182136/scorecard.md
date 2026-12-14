# Humanoid benchmark — g1_dex3_can_handover

Robot: g1 · Controller: scripted_g1_dex3_handover_full · Suite: g1_dex3_can_handover · Run: g1_dex3_can_handover-kinema-scripted_g1_dex3_handover_full-20261213-182136 · Date: 2026-12-14T02:21:36+00:00

50/50 reproduced exactly (n=50)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_hand_g1_dex3 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 13.22 (13.18–13.25; n=50) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

No failures (n=50 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_hand_g1_dex3 | 0.225 (p99 max 0.502) | 5.527 | 174 vs 50.0 required | 3.5× | n=50 |

Run throughput: 0.244 trials/s with 1 worker(s), 50 trials in 205.095 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_hand_g1_dex3 | 42000126 | true | — | 13.30 (n=1) | 0119fb67c594 | [videos/can_hand_g1_dex3_000.svg](videos/can_hand_g1_dex3_000.svg) |
| can_hand_g1_dex3 | 42000127 | true | — | 13.24 (n=1) | 8bdfe78584f6 | [videos/can_hand_g1_dex3_001.svg](videos/can_hand_g1_dex3_001.svg) |
| can_hand_g1_dex3 | 42000128 | true | — | 13.16 (n=1) | dac96b84e852 | [videos/can_hand_g1_dex3_002.svg](videos/can_hand_g1_dex3_002.svg) |
| can_hand_g1_dex3 | 42000129 | true | — | 13.16 (n=1) | b69f4325fd2a | [videos/can_hand_g1_dex3_003.svg](videos/can_hand_g1_dex3_003.svg) |
| can_hand_g1_dex3 | 42000130 | true | — | 13.24 (n=1) | b2a398c8a970 | [videos/can_hand_g1_dex3_004.svg](videos/can_hand_g1_dex3_004.svg) |
| can_hand_g1_dex3 | 42000131 | true | — | 13.14 (n=1) | 2abef4ae7a82 | [videos/can_hand_g1_dex3_005.svg](videos/can_hand_g1_dex3_005.svg) |
| can_hand_g1_dex3 | 42000132 | true | — | 13.26 (n=1) | 6b79a7d2f07b | [videos/can_hand_g1_dex3_006.svg](videos/can_hand_g1_dex3_006.svg) |
| can_hand_g1_dex3 | 42000133 | true | — | 13.20 (n=1) | d7ed61fc009e | [videos/can_hand_g1_dex3_007.svg](videos/can_hand_g1_dex3_007.svg) |
| can_hand_g1_dex3 | 42000134 | true | — | 13.22 (n=1) | f9e36f914bf0 | [videos/can_hand_g1_dex3_008.svg](videos/can_hand_g1_dex3_008.svg) |
| can_hand_g1_dex3 | 42000135 | true | — | 13.22 (n=1) | db67f1fd34dd | [videos/can_hand_g1_dex3_009.svg](videos/can_hand_g1_dex3_009.svg) |
| can_hand_g1_dex3 | 42000136 | true | — | 13.14 (n=1) | 404cfc69f824 | [videos/can_hand_g1_dex3_010.svg](videos/can_hand_g1_dex3_010.svg) |
| can_hand_g1_dex3 | 42000137 | true | — | 13.26 (n=1) | 67f5eac8a389 | [videos/can_hand_g1_dex3_011.svg](videos/can_hand_g1_dex3_011.svg) |
| can_hand_g1_dex3 | 42000138 | true | — | 13.22 (n=1) | 4b754f9e609b | [videos/can_hand_g1_dex3_012.svg](videos/can_hand_g1_dex3_012.svg) |
| can_hand_g1_dex3 | 42000139 | true | — | 13.18 (n=1) | d8378f54b911 | [videos/can_hand_g1_dex3_013.svg](videos/can_hand_g1_dex3_013.svg) |
| can_hand_g1_dex3 | 42000140 | true | — | 13.30 (n=1) | 4c0ceb7c60f0 | [videos/can_hand_g1_dex3_014.svg](videos/can_hand_g1_dex3_014.svg) |
| can_hand_g1_dex3 | 42000141 | true | — | 13.20 (n=1) | e4307257a4f7 | [videos/can_hand_g1_dex3_015.svg](videos/can_hand_g1_dex3_015.svg) |
| can_hand_g1_dex3 | 42000142 | true | — | 13.24 (n=1) | ff22dec9038a | [videos/can_hand_g1_dex3_016.svg](videos/can_hand_g1_dex3_016.svg) |
| can_hand_g1_dex3 | 42000143 | true | — | 13.26 (n=1) | dff379c8d00d | [videos/can_hand_g1_dex3_017.svg](videos/can_hand_g1_dex3_017.svg) |
| can_hand_g1_dex3 | 42000144 | true | — | 13.24 (n=1) | a2020f820b0c | [videos/can_hand_g1_dex3_018.svg](videos/can_hand_g1_dex3_018.svg) |
| can_hand_g1_dex3 | 42000145 | true | — | 13.20 (n=1) | 1cf28cb0fac3 | [videos/can_hand_g1_dex3_019.svg](videos/can_hand_g1_dex3_019.svg) |
| can_hand_g1_dex3 | 42000146 | true | — | 13.16 (n=1) | 5c20ce3c2aa4 | [videos/can_hand_g1_dex3_020.svg](videos/can_hand_g1_dex3_020.svg) |
| can_hand_g1_dex3 | 42000147 | true | — | 13.18 (n=1) | fa3afd05b04b | [videos/can_hand_g1_dex3_021.svg](videos/can_hand_g1_dex3_021.svg) |
| can_hand_g1_dex3 | 42000148 | true | — | 13.24 (n=1) | e9bf8b5ad4aa | [videos/can_hand_g1_dex3_022.svg](videos/can_hand_g1_dex3_022.svg) |
| can_hand_g1_dex3 | 42000149 | true | — | 13.14 (n=1) | 4bbfe5e668ec | [videos/can_hand_g1_dex3_023.svg](videos/can_hand_g1_dex3_023.svg) |
| can_hand_g1_dex3 | 42000150 | true | — | 13.28 (n=1) | bccd4cabd325 | [videos/can_hand_g1_dex3_024.svg](videos/can_hand_g1_dex3_024.svg) |
| can_hand_g1_dex3 | 42000151 | true | — | 13.12 (n=1) | 1635ff6c38fb | [videos/can_hand_g1_dex3_025.svg](videos/can_hand_g1_dex3_025.svg) |
| can_hand_g1_dex3 | 42000152 | true | — | 13.14 (n=1) | 39d70613ed3d | [videos/can_hand_g1_dex3_026.svg](videos/can_hand_g1_dex3_026.svg) |
| can_hand_g1_dex3 | 42000153 | true | — | 13.16 (n=1) | 1315b9d09650 | [videos/can_hand_g1_dex3_027.svg](videos/can_hand_g1_dex3_027.svg) |
| can_hand_g1_dex3 | 42000154 | true | — | 13.26 (n=1) | 202ba31858cf | [videos/can_hand_g1_dex3_028.svg](videos/can_hand_g1_dex3_028.svg) |
| can_hand_g1_dex3 | 42000155 | true | — | 13.22 (n=1) | ec775f22ee19 | [videos/can_hand_g1_dex3_029.svg](videos/can_hand_g1_dex3_029.svg) |
| can_hand_g1_dex3 | 42000156 | true | — | 13.18 (n=1) | 5d2e96c9523b | [videos/can_hand_g1_dex3_030.svg](videos/can_hand_g1_dex3_030.svg) |
| can_hand_g1_dex3 | 42000157 | true | — | 13.14 (n=1) | 7fb984dfbd46 | [videos/can_hand_g1_dex3_031.svg](videos/can_hand_g1_dex3_031.svg) |
| can_hand_g1_dex3 | 42000158 | true | — | 13.26 (n=1) | 333012cfef5e | [videos/can_hand_g1_dex3_032.svg](videos/can_hand_g1_dex3_032.svg) |
| can_hand_g1_dex3 | 42000159 | true | — | 13.16 (n=1) | 567995a957c0 | [videos/can_hand_g1_dex3_033.svg](videos/can_hand_g1_dex3_033.svg) |
| can_hand_g1_dex3 | 42000160 | true | — | 13.28 (n=1) | b9a5fea73433 | [videos/can_hand_g1_dex3_034.svg](videos/can_hand_g1_dex3_034.svg) |
| can_hand_g1_dex3 | 42000161 | true | — | 13.20 (n=1) | ec7cd2c03184 | [videos/can_hand_g1_dex3_035.svg](videos/can_hand_g1_dex3_035.svg) |
| can_hand_g1_dex3 | 42000162 | true | — | 13.24 (n=1) | c856592de1ee | [videos/can_hand_g1_dex3_036.svg](videos/can_hand_g1_dex3_036.svg) |
| can_hand_g1_dex3 | 42000163 | true | — | 13.18 (n=1) | 90fbcdf95975 | [videos/can_hand_g1_dex3_037.svg](videos/can_hand_g1_dex3_037.svg) |
| can_hand_g1_dex3 | 42000164 | true | — | 13.22 (n=1) | 06e7245a0a4e | [videos/can_hand_g1_dex3_038.svg](videos/can_hand_g1_dex3_038.svg) |
| can_hand_g1_dex3 | 42000165 | true | — | 13.26 (n=1) | b508bd803014 | [videos/can_hand_g1_dex3_039.svg](videos/can_hand_g1_dex3_039.svg) |
| can_hand_g1_dex3 | 42000166 | true | — | 13.22 (n=1) | 0377d4225327 | [videos/can_hand_g1_dex3_040.svg](videos/can_hand_g1_dex3_040.svg) |
| can_hand_g1_dex3 | 42000167 | true | — | 13.28 (n=1) | 7770d7ca6067 | [videos/can_hand_g1_dex3_041.svg](videos/can_hand_g1_dex3_041.svg) |
| can_hand_g1_dex3 | 42000168 | true | — | 13.26 (n=1) | 640aee722f26 | [videos/can_hand_g1_dex3_042.svg](videos/can_hand_g1_dex3_042.svg) |
| can_hand_g1_dex3 | 42000169 | true | — | 13.26 (n=1) | 0bfa07a0a249 | [videos/can_hand_g1_dex3_043.svg](videos/can_hand_g1_dex3_043.svg) |
| can_hand_g1_dex3 | 42000170 | true | — | 13.22 (n=1) | faa7d6a7b479 | [videos/can_hand_g1_dex3_044.svg](videos/can_hand_g1_dex3_044.svg) |
| can_hand_g1_dex3 | 42000171 | true | — | 13.24 (n=1) | 85e9b2b68a7e | [videos/can_hand_g1_dex3_045.svg](videos/can_hand_g1_dex3_045.svg) |
| can_hand_g1_dex3 | 42000172 | true | — | 13.16 (n=1) | d446376de2c5 | [videos/can_hand_g1_dex3_046.svg](videos/can_hand_g1_dex3_046.svg) |
| can_hand_g1_dex3 | 42000173 | true | — | 13.22 (n=1) | bb9d53175723 | [videos/can_hand_g1_dex3_047.svg](videos/can_hand_g1_dex3_047.svg) |
| can_hand_g1_dex3 | 42000174 | true | — | 13.18 (n=1) | 5026c0e5e589 | [videos/can_hand_g1_dex3_048.svg](videos/can_hand_g1_dex3_048.svg) |
| can_hand_g1_dex3 | 42000175 | true | — | 13.20 (n=1) | a4715e1aa066 | [videos/can_hand_g1_dex3_049.svg](videos/can_hand_g1_dex3_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_dex3_can_handover.yaml --adapter kinema --workers 1 --adapter-arg timeout_s=600 --adapter-arg task_spec=nist_arena/can_hand_g1_dex3/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_dex3_handover --out examples/g1_dex3_can_handover
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_dex3_can_handover-kinema-scripted_g1_dex3_handover_full-20261213-182136",
  "suite": {
    "name": "g1_dex3_can_handover",
    "path": "suites/g1_dex3_can_handover.yaml",
    "sha256": "073ad9eafd943d8eeaaf76d05cf54ba4921ba6f00a89908ca54512f471372160",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/Documents/robohouse-hbench/nist_arena/can_hand_g1_dex3/task.yaml",
    "task_spec_sha256": "b84ddd8be4887425e166a7bb0a32b3862cbcf20874e2e41f77971235fceef7c7",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_dex3_handover_full",
    "controller_checksum": "e632362eb68bcd3b13961062c8896e8c628311e1b9003468a1df0ebe8770e063",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/Documents/robohouse-hbench/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_hand_g1_dex3/task.yaml --run-dir '' --script g1_dex3_handover --script-mode full",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 600.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_dex3_handover_full",
  "controller_checksum": "e632362eb68bcd3b13961062c8896e8c628311e1b9003468a1df0ebe8770e063",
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
      "can_hand_g1_dex3": [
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
    "commit": "f4a6084070ec6de8ca4e982fc7ccd8e650cc8fbc",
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
  "started_at": "2026-12-14T02:21:36+00:00",
  "ended_at": "2026-12-14T02:25:01+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_dex3_can_handover.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "1",
    "--adapter-arg",
    "timeout_s=600",
    "--adapter-arg",
    "task_spec=nist_arena/can_hand_g1_dex3/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_dex3_handover",
    "--out",
    "examples/g1_dex3_can_handover"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 1,
    "trials": 50,
    "wall_s": 205.095,
    "trials_per_s": 0.244
  }
}
```
</details>
