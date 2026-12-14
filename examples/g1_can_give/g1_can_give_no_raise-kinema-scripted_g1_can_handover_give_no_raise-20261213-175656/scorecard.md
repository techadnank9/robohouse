# Humanoid benchmark — g1_can_give_no_raise

Robot: g1 · Controller: scripted_g1_can_handover_give_no_raise · Suite: g1_can_give_no_raise · Run: g1_can_give_no_raise-kinema-scripted_g1_can_handover_give_no_raise-20261213-175656 · Date: 2026-12-14T01:56:56+00:00

50/50 reproduced exactly (n=50)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_give_g1 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 5.48 (5.45–5.50; n=50) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

No failures (n=50 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_give_g1 | 0.203 (p99 max 0.285) | 2.718 | 342 vs 50.0 required | 6.8× | n=50 |

Run throughput: 3.756 trials/s with 4 worker(s), 50 trials in 13.311 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_give_g1 | 42000126 | true | — | 5.48 (n=1) | 3938fd44a876 | [videos/can_give_g1_000.svg](videos/can_give_g1_000.svg) |
| can_give_g1 | 42000129 | true | — | 5.48 (n=1) | 40202fb89e34 | [videos/can_give_g1_003.svg](videos/can_give_g1_003.svg) |
| can_give_g1 | 42000128 | true | — | 5.48 (n=1) | 28a3c2759c84 | [videos/can_give_g1_002.svg](videos/can_give_g1_002.svg) |
| can_give_g1 | 42000127 | true | — | 5.54 (n=1) | c4b71024de39 | [videos/can_give_g1_001.svg](videos/can_give_g1_001.svg) |
| can_give_g1 | 42000130 | true | — | 5.46 (n=1) | 4bcefefb0dca | [videos/can_give_g1_004.svg](videos/can_give_g1_004.svg) |
| can_give_g1 | 42000131 | true | — | 5.46 (n=1) | dc8a9e178e42 | [videos/can_give_g1_005.svg](videos/can_give_g1_005.svg) |
| can_give_g1 | 42000133 | true | — | 5.42 (n=1) | 42d43e6f17cc | [videos/can_give_g1_007.svg](videos/can_give_g1_007.svg) |
| can_give_g1 | 42000132 | true | — | 5.42 (n=1) | 656d52ad1c50 | [videos/can_give_g1_006.svg](videos/can_give_g1_006.svg) |
| can_give_g1 | 42000134 | true | — | 5.48 (n=1) | b321c0d84c84 | [videos/can_give_g1_008.svg](videos/can_give_g1_008.svg) |
| can_give_g1 | 42000135 | true | — | 5.48 (n=1) | 2ffcc79e848d | [videos/can_give_g1_009.svg](videos/can_give_g1_009.svg) |
| can_give_g1 | 42000136 | true | — | 5.52 (n=1) | b9f5d707dfc9 | [videos/can_give_g1_010.svg](videos/can_give_g1_010.svg) |
| can_give_g1 | 42000137 | true | — | 5.42 (n=1) | 0aea981a192e | [videos/can_give_g1_011.svg](videos/can_give_g1_011.svg) |
| can_give_g1 | 42000138 | true | — | 5.42 (n=1) | fa677abc2428 | [videos/can_give_g1_012.svg](videos/can_give_g1_012.svg) |
| can_give_g1 | 42000139 | true | — | 5.48 (n=1) | 1f3d10c7def4 | [videos/can_give_g1_013.svg](videos/can_give_g1_013.svg) |
| can_give_g1 | 42000140 | true | — | 5.44 (n=1) | cba307c28825 | [videos/can_give_g1_014.svg](videos/can_give_g1_014.svg) |
| can_give_g1 | 42000141 | true | — | 5.46 (n=1) | 94a879bc7dcc | [videos/can_give_g1_015.svg](videos/can_give_g1_015.svg) |
| can_give_g1 | 42000143 | true | — | 5.48 (n=1) | a6ee30b4f50f | [videos/can_give_g1_017.svg](videos/can_give_g1_017.svg) |
| can_give_g1 | 42000142 | true | — | 5.52 (n=1) | 5c8a1caff53d | [videos/can_give_g1_016.svg](videos/can_give_g1_016.svg) |
| can_give_g1 | 42000144 | true | — | 5.42 (n=1) | 259a7abf0346 | [videos/can_give_g1_018.svg](videos/can_give_g1_018.svg) |
| can_give_g1 | 42000145 | true | — | 5.48 (n=1) | 8c1d7f7596fa | [videos/can_give_g1_019.svg](videos/can_give_g1_019.svg) |
| can_give_g1 | 42000146 | true | — | 5.46 (n=1) | deefc226ccfd | [videos/can_give_g1_020.svg](videos/can_give_g1_020.svg) |
| can_give_g1 | 42000147 | true | — | 5.50 (n=1) | 5fadfb07b229 | [videos/can_give_g1_021.svg](videos/can_give_g1_021.svg) |
| can_give_g1 | 42000148 | true | — | 5.46 (n=1) | 3c33894ee160 | [videos/can_give_g1_022.svg](videos/can_give_g1_022.svg) |
| can_give_g1 | 42000149 | true | — | 5.48 (n=1) | 7c0c87044fcc | [videos/can_give_g1_023.svg](videos/can_give_g1_023.svg) |
| can_give_g1 | 42000150 | true | — | 5.50 (n=1) | dcc6e0396059 | [videos/can_give_g1_024.svg](videos/can_give_g1_024.svg) |
| can_give_g1 | 42000151 | true | — | 5.54 (n=1) | 6c53c428d10d | [videos/can_give_g1_025.svg](videos/can_give_g1_025.svg) |
| can_give_g1 | 42000152 | true | — | 5.46 (n=1) | ae13ca81df08 | [videos/can_give_g1_026.svg](videos/can_give_g1_026.svg) |
| can_give_g1 | 42000153 | true | — | 5.54 (n=1) | 538080facb10 | [videos/can_give_g1_027.svg](videos/can_give_g1_027.svg) |
| can_give_g1 | 42000154 | true | — | 5.48 (n=1) | e5ce76f0677e | [videos/can_give_g1_028.svg](videos/can_give_g1_028.svg) |
| can_give_g1 | 42000155 | true | — | 5.48 (n=1) | 217ffb65d1ba | [videos/can_give_g1_029.svg](videos/can_give_g1_029.svg) |
| can_give_g1 | 42000156 | true | — | 5.52 (n=1) | 46ff8c5803b6 | [videos/can_give_g1_030.svg](videos/can_give_g1_030.svg) |
| can_give_g1 | 42000157 | true | — | 5.52 (n=1) | 9e05b202f5fd | [videos/can_give_g1_031.svg](videos/can_give_g1_031.svg) |
| can_give_g1 | 42000158 | true | — | 5.42 (n=1) | 309d0b6f9371 | [videos/can_give_g1_032.svg](videos/can_give_g1_032.svg) |
| can_give_g1 | 42000159 | true | — | 5.54 (n=1) | 0e855861d5e6 | [videos/can_give_g1_033.svg](videos/can_give_g1_033.svg) |
| can_give_g1 | 42000160 | true | — | 5.52 (n=1) | 3de1974610a1 | [videos/can_give_g1_034.svg](videos/can_give_g1_034.svg) |
| can_give_g1 | 42000161 | true | — | 5.44 (n=1) | 7c29420fa0f1 | [videos/can_give_g1_035.svg](videos/can_give_g1_035.svg) |
| can_give_g1 | 42000162 | true | — | 5.48 (n=1) | b22c07c283af | [videos/can_give_g1_036.svg](videos/can_give_g1_036.svg) |
| can_give_g1 | 42000163 | true | — | 5.48 (n=1) | d2447435b000 | [videos/can_give_g1_037.svg](videos/can_give_g1_037.svg) |
| can_give_g1 | 42000164 | true | — | 5.44 (n=1) | 9e5a57fe3ba9 | [videos/can_give_g1_038.svg](videos/can_give_g1_038.svg) |
| can_give_g1 | 42000165 | true | — | 5.46 (n=1) | ff19b44dad2f | [videos/can_give_g1_039.svg](videos/can_give_g1_039.svg) |
| can_give_g1 | 42000166 | true | — | 5.44 (n=1) | 792422fa95b0 | [videos/can_give_g1_040.svg](videos/can_give_g1_040.svg) |
| can_give_g1 | 42000167 | true | — | 5.44 (n=1) | 6350eec5d255 | [videos/can_give_g1_041.svg](videos/can_give_g1_041.svg) |
| can_give_g1 | 42000168 | true | — | 5.50 (n=1) | b106fde8d878 | [videos/can_give_g1_042.svg](videos/can_give_g1_042.svg) |
| can_give_g1 | 42000169 | true | — | 5.44 (n=1) | 697eea4236b3 | [videos/can_give_g1_043.svg](videos/can_give_g1_043.svg) |
| can_give_g1 | 42000170 | true | — | 5.46 (n=1) | fb67012dfe5c | [videos/can_give_g1_044.svg](videos/can_give_g1_044.svg) |
| can_give_g1 | 42000171 | true | — | 5.46 (n=1) | d1295732dcf5 | [videos/can_give_g1_045.svg](videos/can_give_g1_045.svg) |
| can_give_g1 | 42000172 | true | — | 5.58 (n=1) | 152ef628dfff | [videos/can_give_g1_046.svg](videos/can_give_g1_046.svg) |
| can_give_g1 | 42000173 | true | — | 5.44 (n=1) | a0ab2794d845 | [videos/can_give_g1_047.svg](videos/can_give_g1_047.svg) |
| can_give_g1 | 42000174 | true | — | 5.48 (n=1) | d73925582e69 | [videos/can_give_g1_048.svg](videos/can_give_g1_048.svg) |
| can_give_g1 | 42000175 | true | — | 5.50 (n=1) | 3071ae452cea | [videos/can_give_g1_049.svg](videos/can_give_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_give_no_raise.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_give --adapter-arg task_spec=nist_arena/can_give_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=give_no_raise -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_give_no_raise-kinema-scripted_g1_can_handover_give_no_raise-20261213-175656",
  "suite": {
    "name": "g1_can_give_no_raise",
    "path": "suites/g1_can_give_no_raise.yaml",
    "sha256": "e404876f6bfafbec0d50419bd72685f66187b9d13d0662da3063e8e9259c52fa",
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
    "controller": "scripted_g1_can_handover_give_no_raise",
    "controller_checksum": "bbdba7895503219523c705203f9b110011a8fc2df7535784ca8462c678fad0d5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_give_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode give_no_raise",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_give_no_raise",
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
  "started_at": "2026-12-14T01:56:56+00:00",
  "ended_at": "2026-12-14T01:57:09+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_give_no_raise.yaml",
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
    "script_mode=give_no_raise",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 13.311,
    "trials_per_s": 3.756
  }
}
```
</details>
