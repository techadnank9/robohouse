# Humanoid benchmark — g1_can_give

Robot: g1 · Controller: scripted_g1_can_handover_give · Suite: g1_can_give · Run: g1_can_give-kinema-scripted_g1_can_handover_give-20261213-175619 · Date: 2026-12-14T01:56:19+00:00

50/50 reproduced exactly (n=50)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_give_g1 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 7.68 (6.84–7.70; n=50) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

No failures (n=50 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_give_g1 | 0.207 (p99 max 0.626) | 2.760 | 340 vs 50.0 required | 6.8× | n=50 |

Run throughput: 2.913 trials/s with 4 worker(s), 50 trials in 17.162 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_give_g1 | 42000126 | true | — | 6.84 (n=1) | b25652a8bf52 | [videos/can_give_g1_000.svg](videos/can_give_g1_000.svg) |
| can_give_g1 | 42000128 | true | — | 7.70 (n=1) | a94f74152518 | [videos/can_give_g1_002.svg](videos/can_give_g1_002.svg) |
| can_give_g1 | 42000127 | true | — | 7.78 (n=1) | 152e46f01ac5 | [videos/can_give_g1_001.svg](videos/can_give_g1_001.svg) |
| can_give_g1 | 42000129 | true | — | 7.70 (n=1) | 12cd801e1deb | [videos/can_give_g1_003.svg](videos/can_give_g1_003.svg) |
| can_give_g1 | 42000130 | true | — | 6.82 (n=1) | 1d956d015e6d | [videos/can_give_g1_004.svg](videos/can_give_g1_004.svg) |
| can_give_g1 | 42000132 | true | — | 6.82 (n=1) | 581902660e6a | [videos/can_give_g1_006.svg](videos/can_give_g1_006.svg) |
| can_give_g1 | 42000131 | true | — | 7.70 (n=1) | 5776754ada39 | [videos/can_give_g1_005.svg](videos/can_give_g1_005.svg) |
| can_give_g1 | 42000133 | true | — | 7.70 (n=1) | 20670f90700f | [videos/can_give_g1_007.svg](videos/can_give_g1_007.svg) |
| can_give_g1 | 42000134 | true | — | 6.86 (n=1) | 0983d454cdea | [videos/can_give_g1_008.svg](videos/can_give_g1_008.svg) |
| can_give_g1 | 42000135 | true | — | 7.70 (n=1) | 76fd94429977 | [videos/can_give_g1_009.svg](videos/can_give_g1_009.svg) |
| can_give_g1 | 42000137 | true | — | 6.84 (n=1) | 180e77d9a189 | [videos/can_give_g1_011.svg](videos/can_give_g1_011.svg) |
| can_give_g1 | 42000136 | true | — | 7.78 (n=1) | 4d8de07aaf86 | [videos/can_give_g1_010.svg](videos/can_give_g1_010.svg) |
| can_give_g1 | 42000138 | true | — | 6.84 (n=1) | c512b2dad797 | [videos/can_give_g1_012.svg](videos/can_give_g1_012.svg) |
| can_give_g1 | 42000140 | true | — | 6.82 (n=1) | c20d4f206a35 | [videos/can_give_g1_014.svg](videos/can_give_g1_014.svg) |
| can_give_g1 | 42000141 | true | — | 6.82 (n=1) | d1b5b858d6fe | [videos/can_give_g1_015.svg](videos/can_give_g1_015.svg) |
| can_give_g1 | 42000139 | true | — | 7.74 (n=1) | e8c58d1fe8eb | [videos/can_give_g1_013.svg](videos/can_give_g1_013.svg) |
| can_give_g1 | 42000142 | true | — | 7.76 (n=1) | 8321ca107832 | [videos/can_give_g1_016.svg](videos/can_give_g1_016.svg) |
| can_give_g1 | 42000143 | true | — | 6.84 (n=1) | 8326ee748113 | [videos/can_give_g1_017.svg](videos/can_give_g1_017.svg) |
| can_give_g1 | 42000144 | true | — | 6.84 (n=1) | d4d0408e4224 | [videos/can_give_g1_018.svg](videos/can_give_g1_018.svg) |
| can_give_g1 | 42000145 | true | — | 7.74 (n=1) | bb9c0697b409 | [videos/can_give_g1_019.svg](videos/can_give_g1_019.svg) |
| can_give_g1 | 42000146 | true | — | 7.68 (n=1) | c3fdda7c4bd3 | [videos/can_give_g1_020.svg](videos/can_give_g1_020.svg) |
| can_give_g1 | 42000148 | true | — | 6.80 (n=1) | 42c8a6808a38 | [videos/can_give_g1_022.svg](videos/can_give_g1_022.svg) |
| can_give_g1 | 42000147 | true | — | 7.70 (n=1) | 1983c39ac84e | [videos/can_give_g1_021.svg](videos/can_give_g1_021.svg) |
| can_give_g1 | 42000149 | true | — | 7.68 (n=1) | e9518aea78e4 | [videos/can_give_g1_023.svg](videos/can_give_g1_023.svg) |
| can_give_g1 | 42000150 | true | — | 6.84 (n=1) | 396e878fe01e | [videos/can_give_g1_024.svg](videos/can_give_g1_024.svg) |
| can_give_g1 | 42000151 | true | — | 7.82 (n=1) | ce728d9a208e | [videos/can_give_g1_025.svg](videos/can_give_g1_025.svg) |
| can_give_g1 | 42000152 | true | — | 7.68 (n=1) | a2dac8b1fb95 | [videos/can_give_g1_026.svg](videos/can_give_g1_026.svg) |
| can_give_g1 | 42000153 | true | — | 7.82 (n=1) | 6c865a03541a | [videos/can_give_g1_027.svg](videos/can_give_g1_027.svg) |
| can_give_g1 | 42000154 | true | — | 6.84 (n=1) | 25f8d30e5303 | [videos/can_give_g1_028.svg](videos/can_give_g1_028.svg) |
| can_give_g1 | 42000155 | true | — | 6.84 (n=1) | 71e8ca3c9538 | [videos/can_give_g1_029.svg](videos/can_give_g1_029.svg) |
| can_give_g1 | 42000156 | true | — | 7.78 (n=1) | 27edd4c5ec52 | [videos/can_give_g1_030.svg](videos/can_give_g1_030.svg) |
| can_give_g1 | 42000157 | true | — | 7.78 (n=1) | 85bd74514e9e | [videos/can_give_g1_031.svg](videos/can_give_g1_031.svg) |
| can_give_g1 | 42000158 | true | — | 6.82 (n=1) | 2553b4885dfc | [videos/can_give_g1_032.svg](videos/can_give_g1_032.svg) |
| can_give_g1 | 42000159 | true | — | 7.82 (n=1) | 41d8250bdc01 | [videos/can_give_g1_033.svg](videos/can_give_g1_033.svg) |
| can_give_g1 | 42000160 | true | — | 7.76 (n=1) | ff125e5b22ce | [videos/can_give_g1_034.svg](videos/can_give_g1_034.svg) |
| can_give_g1 | 42000161 | true | — | 6.84 (n=1) | b457724824cc | [videos/can_give_g1_035.svg](videos/can_give_g1_035.svg) |
| can_give_g1 | 42000162 | true | — | 7.70 (n=1) | 26a80e3fb6d5 | [videos/can_give_g1_036.svg](videos/can_give_g1_036.svg) |
| can_give_g1 | 42000163 | true | — | 7.70 (n=1) | 6a89a740f1e8 | [videos/can_give_g1_037.svg](videos/can_give_g1_037.svg) |
| can_give_g1 | 42000164 | true | — | 6.88 (n=1) | 7b2630817891 | [videos/can_give_g1_038.svg](videos/can_give_g1_038.svg) |
| can_give_g1 | 42000165 | true | — | 6.82 (n=1) | db7e4b3a108e | [videos/can_give_g1_039.svg](videos/can_give_g1_039.svg) |
| can_give_g1 | 42000166 | true | — | 6.82 (n=1) | e6bab767d067 | [videos/can_give_g1_040.svg](videos/can_give_g1_040.svg) |
| can_give_g1 | 42000167 | true | — | 6.82 (n=1) | d97a79df18c8 | [videos/can_give_g1_041.svg](videos/can_give_g1_041.svg) |
| can_give_g1 | 42000169 | true | — | 6.82 (n=1) | 4dd7bb109185 | [videos/can_give_g1_043.svg](videos/can_give_g1_043.svg) |
| can_give_g1 | 42000168 | true | — | 6.84 (n=1) | a4736b8f9ea9 | [videos/can_give_g1_042.svg](videos/can_give_g1_042.svg) |
| can_give_g1 | 42000170 | true | — | 6.86 (n=1) | f0604ac932d1 | [videos/can_give_g1_044.svg](videos/can_give_g1_044.svg) |
| can_give_g1 | 42000171 | true | — | 6.82 (n=1) | bbad504288e7 | [videos/can_give_g1_045.svg](videos/can_give_g1_045.svg) |
| can_give_g1 | 42000172 | true | — | 7.78 (n=1) | 6cafa66df076 | [videos/can_give_g1_046.svg](videos/can_give_g1_046.svg) |
| can_give_g1 | 42000173 | true | — | 7.68 (n=1) | 053bb6d92cbd | [videos/can_give_g1_047.svg](videos/can_give_g1_047.svg) |
| can_give_g1 | 42000174 | true | — | 7.70 (n=1) | 18fdd929864b | [videos/can_give_g1_048.svg](videos/can_give_g1_048.svg) |
| can_give_g1 | 42000175 | true | — | 7.70 (n=1) | 9c311846e767 | [videos/can_give_g1_049.svg](videos/can_give_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_give.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_give --adapter-arg task_spec=nist_arena/can_give_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=give -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_give-kinema-scripted_g1_can_handover_give-20261213-175619",
  "suite": {
    "name": "g1_can_give",
    "path": "suites/g1_can_give.yaml",
    "sha256": "8320e9373cbf59953ceab3ac256ea3dcd3e37bdfc8c7b9d68aee3bf29b1bd174",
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
    "controller": "scripted_g1_can_handover_give",
    "controller_checksum": "bbdba7895503219523c705203f9b110011a8fc2df7535784ca8462c678fad0d5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_give_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode give",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_give",
  "controller_checksum": "bbdba7895503219523c705203f9b110011a8fc2df7535784ca8462c678fad0d5",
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
  "started_at": "2026-12-14T01:56:19+00:00",
  "ended_at": "2026-12-14T01:56:36+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_give.yaml",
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
    "script_mode=give",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 17.162,
    "trials_per_s": 2.913
  }
}
```
</details>
