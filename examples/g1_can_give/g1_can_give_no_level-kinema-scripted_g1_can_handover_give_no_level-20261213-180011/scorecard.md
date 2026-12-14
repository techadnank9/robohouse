# Humanoid benchmark — g1_can_give_no_level

Robot: g1 · Controller: scripted_g1_can_handover_give_no_level · Suite: g1_can_give_no_level · Run: g1_can_give_no_level-kinema-scripted_g1_can_handover_give_no_level-20261213-180011 · Date: 2026-12-14T02:00:11+00:00

50/50 reproduced exactly (n=50)

## Overall score

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_give_g1 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| task_failed | 9 (n=50 trials) |
| timeout | 41 (n=50 trials) |


## Failure gallery

50 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_give_g1 | 0.200 (p99 max 0.281) | 2.631 | 353 vs 50.0 required | 7.1× | n=50 |

Run throughput: 2.538 trials/s with 4 worker(s), 50 trials in 19.699 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_give_g1 | 42000129 | false | timeout | 10.00 (n=1) | 852022c8d17a | [videos/can_give_g1_003.svg](videos/can_give_g1_003.svg) |
| can_give_g1 | 42000128 | false | timeout | 10.00 (n=1) | 97abef4a4778 | [videos/can_give_g1_002.svg](videos/can_give_g1_002.svg) |
| can_give_g1 | 42000126 | false | timeout | 10.00 (n=1) | 74e80f8b1404 | [videos/can_give_g1_000.svg](videos/can_give_g1_000.svg) |
| can_give_g1 | 42000127 | false | timeout | 10.00 (n=1) | 5f385c1a6241 | [videos/can_give_g1_001.svg](videos/can_give_g1_001.svg) |
| can_give_g1 | 42000131 | false | task_failed | 5.82 (n=1) | 481ab1cc0c23 | [videos/can_give_g1_005.svg](videos/can_give_g1_005.svg) |
| can_give_g1 | 42000130 | false | timeout | 10.00 (n=1) | 0d9fd32a6fa9 | [videos/can_give_g1_004.svg](videos/can_give_g1_004.svg) |
| can_give_g1 | 42000132 | false | timeout | 10.00 (n=1) | 7903ed94a3e3 | [videos/can_give_g1_006.svg](videos/can_give_g1_006.svg) |
| can_give_g1 | 42000133 | false | timeout | 10.00 (n=1) | 3622e63867a0 | [videos/can_give_g1_007.svg](videos/can_give_g1_007.svg) |
| can_give_g1 | 42000134 | false | timeout | 10.00 (n=1) | b92a9c8f140a | [videos/can_give_g1_008.svg](videos/can_give_g1_008.svg) |
| can_give_g1 | 42000135 | false | timeout | 10.00 (n=1) | 4414f1179ebc | [videos/can_give_g1_009.svg](videos/can_give_g1_009.svg) |
| can_give_g1 | 42000136 | false | timeout | 10.00 (n=1) | 77a3fc2fc04b | [videos/can_give_g1_010.svg](videos/can_give_g1_010.svg) |
| can_give_g1 | 42000137 | false | timeout | 10.00 (n=1) | 300b8ff13daa | [videos/can_give_g1_011.svg](videos/can_give_g1_011.svg) |
| can_give_g1 | 42000138 | false | timeout | 10.00 (n=1) | 322fdabc0338 | [videos/can_give_g1_012.svg](videos/can_give_g1_012.svg) |
| can_give_g1 | 42000139 | false | timeout | 10.00 (n=1) | f3d32612dc79 | [videos/can_give_g1_013.svg](videos/can_give_g1_013.svg) |
| can_give_g1 | 42000140 | false | timeout | 10.00 (n=1) | 500ea535cfd7 | [videos/can_give_g1_014.svg](videos/can_give_g1_014.svg) |
| can_give_g1 | 42000141 | false | timeout | 10.00 (n=1) | 8bf716442ee2 | [videos/can_give_g1_015.svg](videos/can_give_g1_015.svg) |
| can_give_g1 | 42000142 | false | task_failed | 6.28 (n=1) | 1300d00849a6 | [videos/can_give_g1_016.svg](videos/can_give_g1_016.svg) |
| can_give_g1 | 42000143 | false | timeout | 10.00 (n=1) | cdd0fd8bae5a | [videos/can_give_g1_017.svg](videos/can_give_g1_017.svg) |
| can_give_g1 | 42000144 | false | timeout | 10.00 (n=1) | fa2676c851f8 | [videos/can_give_g1_018.svg](videos/can_give_g1_018.svg) |
| can_give_g1 | 42000145 | false | timeout | 10.00 (n=1) | fd3136bf246d | [videos/can_give_g1_019.svg](videos/can_give_g1_019.svg) |
| can_give_g1 | 42000146 | false | timeout | 10.00 (n=1) | baa915a474f8 | [videos/can_give_g1_020.svg](videos/can_give_g1_020.svg) |
| can_give_g1 | 42000147 | false | timeout | 10.00 (n=1) | b8648a3f2c38 | [videos/can_give_g1_021.svg](videos/can_give_g1_021.svg) |
| can_give_g1 | 42000148 | false | timeout | 10.00 (n=1) | 6f3dd0011ccb | [videos/can_give_g1_022.svg](videos/can_give_g1_022.svg) |
| can_give_g1 | 42000149 | false | timeout | 10.00 (n=1) | 8cf713a0206e | [videos/can_give_g1_023.svg](videos/can_give_g1_023.svg) |
| can_give_g1 | 42000150 | false | timeout | 10.00 (n=1) | 894699a9ab5d | [videos/can_give_g1_024.svg](videos/can_give_g1_024.svg) |
| can_give_g1 | 42000154 | false | task_failed | 4.98 (n=1) | fca5a7184302 | [videos/can_give_g1_028.svg](videos/can_give_g1_028.svg) |
| can_give_g1 | 42000153 | false | task_failed | 6.34 (n=1) | f1216b426c79 | [videos/can_give_g1_027.svg](videos/can_give_g1_027.svg) |
| can_give_g1 | 42000151 | false | timeout | 10.00 (n=1) | 6fd5ad6e232d | [videos/can_give_g1_025.svg](videos/can_give_g1_025.svg) |
| can_give_g1 | 42000152 | false | timeout | 10.00 (n=1) | fe28939ec300 | [videos/can_give_g1_026.svg](videos/can_give_g1_026.svg) |
| can_give_g1 | 42000157 | false | task_failed | 4.82 (n=1) | efc80c47a19e | [videos/can_give_g1_031.svg](videos/can_give_g1_031.svg) |
| can_give_g1 | 42000155 | false | timeout | 10.00 (n=1) | 8cef6e684fbd | [videos/can_give_g1_029.svg](videos/can_give_g1_029.svg) |
| can_give_g1 | 42000156 | false | timeout | 10.00 (n=1) | 619e9eca7fa9 | [videos/can_give_g1_030.svg](videos/can_give_g1_030.svg) |
| can_give_g1 | 42000158 | false | timeout | 10.00 (n=1) | c11c906898e7 | [videos/can_give_g1_032.svg](videos/can_give_g1_032.svg) |
| can_give_g1 | 42000159 | false | timeout | 10.00 (n=1) | 9bb8b75444d6 | [videos/can_give_g1_033.svg](videos/can_give_g1_033.svg) |
| can_give_g1 | 42000160 | false | timeout | 10.00 (n=1) | bff6b4047467 | [videos/can_give_g1_034.svg](videos/can_give_g1_034.svg) |
| can_give_g1 | 42000161 | false | timeout | 10.00 (n=1) | ee0d615e0a94 | [videos/can_give_g1_035.svg](videos/can_give_g1_035.svg) |
| can_give_g1 | 42000164 | false | task_failed | 2.76 (n=1) | 2fc551cd8497 | [videos/can_give_g1_038.svg](videos/can_give_g1_038.svg) |
| can_give_g1 | 42000162 | false | timeout | 10.00 (n=1) | eabe1ea3b806 | [videos/can_give_g1_036.svg](videos/can_give_g1_036.svg) |
| can_give_g1 | 42000163 | false | timeout | 10.00 (n=1) | b28d1b44079b | [videos/can_give_g1_037.svg](videos/can_give_g1_037.svg) |
| can_give_g1 | 42000165 | false | timeout | 10.00 (n=1) | 698456e5a48f | [videos/can_give_g1_039.svg](videos/can_give_g1_039.svg) |
| can_give_g1 | 42000168 | false | task_failed | 4.20 (n=1) | 035cda464510 | [videos/can_give_g1_042.svg](videos/can_give_g1_042.svg) |
| can_give_g1 | 42000166 | false | timeout | 10.00 (n=1) | 89bc32b4ad29 | [videos/can_give_g1_040.svg](videos/can_give_g1_040.svg) |
| can_give_g1 | 42000167 | false | timeout | 10.00 (n=1) | 7c2ddff6cb07 | [videos/can_give_g1_041.svg](videos/can_give_g1_041.svg) |
| can_give_g1 | 42000169 | false | timeout | 10.00 (n=1) | ebbcff8049ae | [videos/can_give_g1_043.svg](videos/can_give_g1_043.svg) |
| can_give_g1 | 42000170 | false | timeout | 10.00 (n=1) | 68d3274e21a4 | [videos/can_give_g1_044.svg](videos/can_give_g1_044.svg) |
| can_give_g1 | 42000172 | false | task_failed | 7.72 (n=1) | 860879902952 | [videos/can_give_g1_046.svg](videos/can_give_g1_046.svg) |
| can_give_g1 | 42000171 | false | timeout | 10.00 (n=1) | b6dbc8a76080 | [videos/can_give_g1_045.svg](videos/can_give_g1_045.svg) |
| can_give_g1 | 42000174 | false | task_failed | 5.94 (n=1) | 55da79ef9b23 | [videos/can_give_g1_048.svg](videos/can_give_g1_048.svg) |
| can_give_g1 | 42000173 | false | timeout | 10.00 (n=1) | 6f5a670e6f13 | [videos/can_give_g1_047.svg](videos/can_give_g1_047.svg) |
| can_give_g1 | 42000175 | false | timeout | 10.00 (n=1) | 38805008057e | [videos/can_give_g1_049.svg](videos/can_give_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_give_no_level.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_give --adapter-arg task_spec=nist_arena/can_give_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=give_no_level -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_give_no_level-kinema-scripted_g1_can_handover_give_no_level-20261213-180011",
  "suite": {
    "name": "g1_can_give_no_level",
    "path": "suites/g1_can_give_no_level.yaml",
    "sha256": "6ac5333c29e5409563ebee870e065d4cd3f7d9f3037a75dac9c9bd7fcdf46443",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/can_give_g1/task.yaml",
    "task_spec_sha256": "69ebdf145e761fc01a3c7f2c4ff46118c065ee0e408d0473200a7e196cd229d3",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_give_no_level",
    "controller_checksum": "7cbff5157c9ba7f6c5e9449ec2b47ecafb7ef66de2ab869bb292b7e4ccec593d",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_give_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode give_no_level",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_give_no_level",
  "controller_checksum": "7cbff5157c9ba7f6c5e9449ec2b47ecafb7ef66de2ab869bb292b7e4ccec593d",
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
      "can_give_g1": [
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
    "commit": "0d7fe497c5a481deb200ab41c7f0204303cf92cb",
    "dirty": true
  },
  "platform": {
    "os": "Darwin 25.6.0",
    "machine": "arm64",
    "cpu": "Apple M4",
    "gpu": "Apple arm64 integrated",
    "python": "3.12.8"
  },
  "packages": {
    "hbench": "0.1.0",
    "pyyaml": "6.0.4",
    "numpy": "2.5.5"
  },
  "started_at": "2026-12-14T02:00:11+00:00",
  "ended_at": "2026-12-14T02:00:31+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_give_no_level.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_give",
    "--adapter-arg",
    "task_spec=nist_arena/can_give_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=give_no_level",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 19.699,
    "trials_per_s": 2.538
  }
}
```
</details>
