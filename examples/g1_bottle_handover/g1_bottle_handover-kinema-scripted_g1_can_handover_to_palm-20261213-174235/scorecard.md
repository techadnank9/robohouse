# Humanoid benchmark — g1_bottle_handover

Robot: g1 · Controller: scripted_g1_can_handover_to_palm · Suite: g1_bottle_handover · Run: g1_bottle_handover-kinema-scripted_g1_can_handover_to_palm-20261213-174235 · Date: 2026-12-14T01:42:35+00:00

50/50 reproduced exactly (n=50)

## Overall score

74.0% [mean Wilson bounds 60.4%, 84.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

74.0% [mean Wilson bounds 60.4%, 84.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| bottle_handover_g1 | n=50 | 74.0% [60.4%, 84.1%] (n=50) | 4.04 (3.98–4.20; n=37) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 13 (n=50 trials) |


## Failure gallery

13 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| bottle_handover_g1 | 0.103 (p99 max 0.488) | 2.810 | 347 vs 50.0 required | 6.9× | n=50 |

Run throughput: 4.034 trials/s with 4 worker(s), 50 trials in 12.394 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| bottle_handover_g1 | 42000126 | true | — | 3.86 (n=1) | dbac227c1f21 | [videos/bottle_handover_g1_000.svg](videos/bottle_handover_g1_000.svg) |
| bottle_handover_g1 | 42000128 | true | — | 4.02 (n=1) | 27f076ec56f6 | [videos/bottle_handover_g1_002.svg](videos/bottle_handover_g1_002.svg) |
| bottle_handover_g1 | 42000127 | true | — | 3.98 (n=1) | dcab1757a763 | [videos/bottle_handover_g1_001.svg](videos/bottle_handover_g1_001.svg) |
| bottle_handover_g1 | 42000129 | true | — | 4.22 (n=1) | 9ce459899d2e | [videos/bottle_handover_g1_003.svg](videos/bottle_handover_g1_003.svg) |
| bottle_handover_g1 | 42000130 | true | — | 4.00 (n=1) | 5c8309b693a2 | [videos/bottle_handover_g1_004.svg](videos/bottle_handover_g1_004.svg) |
| bottle_handover_g1 | 42000131 | true | — | 3.94 (n=1) | a1ed4a7d419e | [videos/bottle_handover_g1_005.svg](videos/bottle_handover_g1_005.svg) |
| bottle_handover_g1 | 42000132 | true | — | 4.04 (n=1) | f7c33f051abc | [videos/bottle_handover_g1_006.svg](videos/bottle_handover_g1_006.svg) |
| bottle_handover_g1 | 42000133 | true | — | 4.22 (n=1) | 54af43411ebc | [videos/bottle_handover_g1_007.svg](videos/bottle_handover_g1_007.svg) |
| bottle_handover_g1 | 42000135 | true | — | 4.18 (n=1) | e04c1bb5b651 | [videos/bottle_handover_g1_009.svg](videos/bottle_handover_g1_009.svg) |
| bottle_handover_g1 | 42000137 | true | — | 3.92 (n=1) | 98390492ff2c | [videos/bottle_handover_g1_011.svg](videos/bottle_handover_g1_011.svg) |
| bottle_handover_g1 | 42000134 | false | timeout | 8.00 (n=1) | d163f9148608 | [videos/bottle_handover_g1_008.svg](videos/bottle_handover_g1_008.svg) |
| bottle_handover_g1 | 42000136 | false | timeout | 8.00 (n=1) | 87d9f78963b5 | [videos/bottle_handover_g1_010.svg](videos/bottle_handover_g1_010.svg) |
| bottle_handover_g1 | 42000139 | true | — | 4.22 (n=1) | cf036bc32135 | [videos/bottle_handover_g1_013.svg](videos/bottle_handover_g1_013.svg) |
| bottle_handover_g1 | 42000140 | true | — | 4.20 (n=1) | 917d8cf6e36b | [videos/bottle_handover_g1_014.svg](videos/bottle_handover_g1_014.svg) |
| bottle_handover_g1 | 42000138 | false | timeout | 8.00 (n=1) | a41e60a18a52 | [videos/bottle_handover_g1_012.svg](videos/bottle_handover_g1_012.svg) |
| bottle_handover_g1 | 42000142 | true | — | 4.14 (n=1) | 2b01f1933e02 | [videos/bottle_handover_g1_016.svg](videos/bottle_handover_g1_016.svg) |
| bottle_handover_g1 | 42000141 | true | — | 6.46 (n=1) | cdb03b7526db | [videos/bottle_handover_g1_015.svg](videos/bottle_handover_g1_015.svg) |
| bottle_handover_g1 | 42000144 | true | — | 4.02 (n=1) | 24d0692d5f0c | [videos/bottle_handover_g1_018.svg](videos/bottle_handover_g1_018.svg) |
| bottle_handover_g1 | 42000145 | true | — | 3.98 (n=1) | 235f5ed2bac8 | [videos/bottle_handover_g1_019.svg](videos/bottle_handover_g1_019.svg) |
| bottle_handover_g1 | 42000146 | true | — | 3.98 (n=1) | 5eb5a61689b1 | [videos/bottle_handover_g1_020.svg](videos/bottle_handover_g1_020.svg) |
| bottle_handover_g1 | 42000143 | false | timeout | 8.00 (n=1) | 8e27236e3252 | [videos/bottle_handover_g1_017.svg](videos/bottle_handover_g1_017.svg) |
| bottle_handover_g1 | 42000147 | true | — | 4.24 (n=1) | 0029d05cc746 | [videos/bottle_handover_g1_021.svg](videos/bottle_handover_g1_021.svg) |
| bottle_handover_g1 | 42000149 | true | — | 4.04 (n=1) | bfac90c687f8 | [videos/bottle_handover_g1_023.svg](videos/bottle_handover_g1_023.svg) |
| bottle_handover_g1 | 42000150 | true | — | 3.86 (n=1) | 13fa92dae1d6 | [videos/bottle_handover_g1_024.svg](videos/bottle_handover_g1_024.svg) |
| bottle_handover_g1 | 42000151 | true | — | 4.04 (n=1) | b867db657d78 | [videos/bottle_handover_g1_025.svg](videos/bottle_handover_g1_025.svg) |
| bottle_handover_g1 | 42000148 | false | timeout | 8.00 (n=1) | 1f9057400b35 | [videos/bottle_handover_g1_022.svg](videos/bottle_handover_g1_022.svg) |
| bottle_handover_g1 | 42000152 | true | — | 4.28 (n=1) | 106371811f7e | [videos/bottle_handover_g1_026.svg](videos/bottle_handover_g1_026.svg) |
| bottle_handover_g1 | 42000153 | true | — | 4.20 (n=1) | 543e139ae22c | [videos/bottle_handover_g1_027.svg](videos/bottle_handover_g1_027.svg) |
| bottle_handover_g1 | 42000154 | true | — | 3.92 (n=1) | 9c34723c2175 | [videos/bottle_handover_g1_028.svg](videos/bottle_handover_g1_028.svg) |
| bottle_handover_g1 | 42000155 | true | — | 4.00 (n=1) | 9a5406c29044 | [videos/bottle_handover_g1_029.svg](videos/bottle_handover_g1_029.svg) |
| bottle_handover_g1 | 42000157 | true | — | 4.18 (n=1) | e7c6fe1e89cf | [videos/bottle_handover_g1_031.svg](videos/bottle_handover_g1_031.svg) |
| bottle_handover_g1 | 42000158 | true | — | 4.04 (n=1) | 8ef22002febf | [videos/bottle_handover_g1_032.svg](videos/bottle_handover_g1_032.svg) |
| bottle_handover_g1 | 42000156 | false | timeout | 8.00 (n=1) | 327cbfc0be49 | [videos/bottle_handover_g1_030.svg](videos/bottle_handover_g1_030.svg) |
| bottle_handover_g1 | 42000159 | false | timeout | 8.00 (n=1) | 512f7941278e | [videos/bottle_handover_g1_033.svg](videos/bottle_handover_g1_033.svg) |
| bottle_handover_g1 | 42000161 | true | — | 4.00 (n=1) | bee7cd0611b7 | [videos/bottle_handover_g1_035.svg](videos/bottle_handover_g1_035.svg) |
| bottle_handover_g1 | 42000162 | true | — | 5.18 (n=1) | 0ecb6d703da2 | [videos/bottle_handover_g1_036.svg](videos/bottle_handover_g1_036.svg) |
| bottle_handover_g1 | 42000160 | false | timeout | 8.00 (n=1) | 3b12bf4c85ff | [videos/bottle_handover_g1_034.svg](videos/bottle_handover_g1_034.svg) |
| bottle_handover_g1 | 42000165 | true | — | 4.02 (n=1) | 60268abe2a1f | [videos/bottle_handover_g1_039.svg](videos/bottle_handover_g1_039.svg) |
| bottle_handover_g1 | 42000163 | false | timeout | 8.00 (n=1) | 3c214b67241c | [videos/bottle_handover_g1_037.svg](videos/bottle_handover_g1_037.svg) |
| bottle_handover_g1 | 42000164 | false | timeout | 8.00 (n=1) | 0e50f15ce088 | [videos/bottle_handover_g1_038.svg](videos/bottle_handover_g1_038.svg) |
| bottle_handover_g1 | 42000167 | true | — | 3.96 (n=1) | 782d83a380b9 | [videos/bottle_handover_g1_041.svg](videos/bottle_handover_g1_041.svg) |
| bottle_handover_g1 | 42000166 | false | timeout | 8.00 (n=1) | a2f586bed289 | [videos/bottle_handover_g1_040.svg](videos/bottle_handover_g1_040.svg) |
| bottle_handover_g1 | 42000168 | true | — | 3.78 (n=1) | ee8f7955aeda | [videos/bottle_handover_g1_042.svg](videos/bottle_handover_g1_042.svg) |
| bottle_handover_g1 | 42000171 | true | — | 4.00 (n=1) | 40589d94e978 | [videos/bottle_handover_g1_045.svg](videos/bottle_handover_g1_045.svg) |
| bottle_handover_g1 | 42000169 | false | timeout | 8.00 (n=1) | 466a6ea1d134 | [videos/bottle_handover_g1_043.svg](videos/bottle_handover_g1_043.svg) |
| bottle_handover_g1 | 42000172 | true | — | 4.18 (n=1) | 10a4f25f84f1 | [videos/bottle_handover_g1_046.svg](videos/bottle_handover_g1_046.svg) |
| bottle_handover_g1 | 42000170 | false | timeout | 8.00 (n=1) | 67f03d03ad60 | [videos/bottle_handover_g1_044.svg](videos/bottle_handover_g1_044.svg) |
| bottle_handover_g1 | 42000173 | true | — | 4.12 (n=1) | 493bdb984349 | [videos/bottle_handover_g1_047.svg](videos/bottle_handover_g1_047.svg) |
| bottle_handover_g1 | 42000174 | true | — | 4.22 (n=1) | ed2a0ff36767 | [videos/bottle_handover_g1_048.svg](videos/bottle_handover_g1_048.svg) |
| bottle_handover_g1 | 42000175 | true | — | 4.00 (n=1) | a20d668a0732 | [videos/bottle_handover_g1_049.svg](videos/bottle_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_bottle_handover.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_bottle --adapter-arg task_spec=nist_arena/bottle_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=to_palm -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_bottle_handover-kinema-scripted_g1_can_handover_to_palm-20261213-174235",
  "suite": {
    "name": "g1_bottle_handover",
    "path": "suites/g1_bottle_handover.yaml",
    "sha256": "ce76fed5d7626e54ac39376f3245fb81804cf10ae9add7ed4a742622c7d02040",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/bottle_handover_g1/task.yaml",
    "task_spec_sha256": "d851e3baa1119c135ecf0c0bd50a0dc48ee6077e1a2cac1ed59ed2583ed8c4ab",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_to_palm",
    "controller_checksum": "024a9ebb26dad6074b93cb6e4ffbfc3d29bcbb046fb14fb3f158fe70d7f0f2ab",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/bottle_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode to_palm",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_to_palm",
  "controller_checksum": "024a9ebb26dad6074b93cb6e4ffbfc3d29bcbb046fb14fb3f158fe70d7f0f2ab",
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
      "bottle_handover_g1": [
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
    "commit": "f2a47352deecc05b660aabdc8539570d6f056bee",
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
  "started_at": "2026-12-14T01:42:35+00:00",
  "ended_at": "2026-12-14T01:42:47+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_bottle_handover.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_bottle",
    "--adapter-arg",
    "task_spec=nist_arena/bottle_handover_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=to_palm",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 12.394,
    "trials_per_s": 4.034
  }
}
```
</details>
