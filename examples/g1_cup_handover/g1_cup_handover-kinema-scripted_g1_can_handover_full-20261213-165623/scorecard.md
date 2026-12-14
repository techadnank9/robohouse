# Humanoid benchmark — g1_cup_handover

Robot: g1 · Controller: scripted_g1_can_handover_full · Suite: g1_cup_handover · Run: g1_cup_handover-kinema-scripted_g1_can_handover_full-20261213-165623 · Date: 2026-12-14T00:56:23+00:00

50/50 reproduced exactly (n=50)

## Overall score

98.0% [mean Wilson bounds 89.5%, 99.6%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

98.0% [mean Wilson bounds 89.5%, 99.6%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| cup_handover_g1 | n=50 | 98.0% [89.5%, 99.6%] (n=50) | 3.10 (2.86–4.28; n=49) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 1 (n=50 trials) |


## Failure gallery

1 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| cup_handover_g1 | 0.229 (p99 max 0.660) | 4.892 | 200 vs 50.0 required | 4.0× | n=50 |

Run throughput: 2.955 trials/s with 4 worker(s), 50 trials in 16.923 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| cup_handover_g1 | 42000126 | true | — | 2.68 (n=1) | 1a0bc9787d3b | [videos/cup_handover_g1_000.svg](videos/cup_handover_g1_000.svg) |
| cup_handover_g1 | 42000128 | true | — | 2.88 (n=1) | 1f2529b653e4 | [videos/cup_handover_g1_002.svg](videos/cup_handover_g1_002.svg) |
| cup_handover_g1 | 42000127 | true | — | 3.46 (n=1) | a327789a7fc9 | [videos/cup_handover_g1_001.svg](videos/cup_handover_g1_001.svg) |
| cup_handover_g1 | 42000129 | true | — | 5.04 (n=1) | 607888cdce97 | [videos/cup_handover_g1_003.svg](videos/cup_handover_g1_003.svg) |
| cup_handover_g1 | 42000130 | true | — | 2.88 (n=1) | 1d96544df28f | [videos/cup_handover_g1_004.svg](videos/cup_handover_g1_004.svg) |
| cup_handover_g1 | 42000132 | true | — | 2.88 (n=1) | 6d738e0717d1 | [videos/cup_handover_g1_006.svg](videos/cup_handover_g1_006.svg) |
| cup_handover_g1 | 42000131 | true | — | 5.34 (n=1) | 413ba95eb62b | [videos/cup_handover_g1_005.svg](videos/cup_handover_g1_005.svg) |
| cup_handover_g1 | 42000135 | true | — | 3.10 (n=1) | 048971bcda17 | [videos/cup_handover_g1_009.svg](videos/cup_handover_g1_009.svg) |
| cup_handover_g1 | 42000133 | true | — | 5.46 (n=1) | 72f5cafab979 | [videos/cup_handover_g1_007.svg](videos/cup_handover_g1_007.svg) |
| cup_handover_g1 | 42000136 | true | — | 2.76 (n=1) | 6fe6e95e0ad0 | [videos/cup_handover_g1_010.svg](videos/cup_handover_g1_010.svg) |
| cup_handover_g1 | 42000134 | true | — | 5.46 (n=1) | b1c3720bd9f4 | [videos/cup_handover_g1_008.svg](videos/cup_handover_g1_008.svg) |
| cup_handover_g1 | 42000137 | true | — | 2.78 (n=1) | 1f1c7c45f249 | [videos/cup_handover_g1_011.svg](videos/cup_handover_g1_011.svg) |
| cup_handover_g1 | 42000138 | true | — | 3.12 (n=1) | ba72662623e9 | [videos/cup_handover_g1_012.svg](videos/cup_handover_g1_012.svg) |
| cup_handover_g1 | 42000140 | true | — | 3.12 (n=1) | acd3e5f8e493 | [videos/cup_handover_g1_014.svg](videos/cup_handover_g1_014.svg) |
| cup_handover_g1 | 42000139 | true | — | 4.08 (n=1) | b4c85afcd070 | [videos/cup_handover_g1_013.svg](videos/cup_handover_g1_013.svg) |
| cup_handover_g1 | 42000143 | true | — | 2.66 (n=1) | 0683dc575190 | [videos/cup_handover_g1_017.svg](videos/cup_handover_g1_017.svg) |
| cup_handover_g1 | 42000142 | true | — | 4.26 (n=1) | 3d777fad0c85 | [videos/cup_handover_g1_016.svg](videos/cup_handover_g1_016.svg) |
| cup_handover_g1 | 42000141 | true | — | 5.38 (n=1) | ba6b1d5e3ff1 | [videos/cup_handover_g1_015.svg](videos/cup_handover_g1_015.svg) |
| cup_handover_g1 | 42000144 | true | — | 3.32 (n=1) | 2be09819d36b | [videos/cup_handover_g1_018.svg](videos/cup_handover_g1_018.svg) |
| cup_handover_g1 | 42000145 | true | — | 2.92 (n=1) | c0bba77191e6 | [videos/cup_handover_g1_019.svg](videos/cup_handover_g1_019.svg) |
| cup_handover_g1 | 42000147 | true | — | 2.82 (n=1) | 434ee9786287 | [videos/cup_handover_g1_021.svg](videos/cup_handover_g1_021.svg) |
| cup_handover_g1 | 42000146 | true | — | 4.64 (n=1) | 64df76500e43 | [videos/cup_handover_g1_020.svg](videos/cup_handover_g1_020.svg) |
| cup_handover_g1 | 42000149 | true | — | 2.86 (n=1) | a5abba14b8bb | [videos/cup_handover_g1_023.svg](videos/cup_handover_g1_023.svg) |
| cup_handover_g1 | 42000148 | true | — | 5.36 (n=1) | fe755b6a1ea9 | [videos/cup_handover_g1_022.svg](videos/cup_handover_g1_022.svg) |
| cup_handover_g1 | 42000150 | true | — | 2.64 (n=1) | 28ea16e8b2af | [videos/cup_handover_g1_024.svg](videos/cup_handover_g1_024.svg) |
| cup_handover_g1 | 42000151 | true | — | 2.86 (n=1) | 8632e51452b8 | [videos/cup_handover_g1_025.svg](videos/cup_handover_g1_025.svg) |
| cup_handover_g1 | 42000152 | true | — | 3.08 (n=1) | cb8a4aa96f5e | [videos/cup_handover_g1_026.svg](videos/cup_handover_g1_026.svg) |
| cup_handover_g1 | 42000154 | true | — | 2.70 (n=1) | a95cbabb26c4 | [videos/cup_handover_g1_028.svg](videos/cup_handover_g1_028.svg) |
| cup_handover_g1 | 42000153 | true | — | 3.66 (n=1) | e773294ffdb7 | [videos/cup_handover_g1_027.svg](videos/cup_handover_g1_027.svg) |
| cup_handover_g1 | 42000155 | true | — | 2.90 (n=1) | e8087c65d643 | [videos/cup_handover_g1_029.svg](videos/cup_handover_g1_029.svg) |
| cup_handover_g1 | 42000156 | true | — | 2.84 (n=1) | 3175935932c9 | [videos/cup_handover_g1_030.svg](videos/cup_handover_g1_030.svg) |
| cup_handover_g1 | 42000157 | true | — | 3.68 (n=1) | 7aa27a2d0232 | [videos/cup_handover_g1_031.svg](videos/cup_handover_g1_031.svg) |
| cup_handover_g1 | 42000158 | true | — | 3.14 (n=1) | 6feae39f8b0a | [videos/cup_handover_g1_032.svg](videos/cup_handover_g1_032.svg) |
| cup_handover_g1 | 42000159 | true | — | 2.84 (n=1) | 7c291545b727 | [videos/cup_handover_g1_033.svg](videos/cup_handover_g1_033.svg) |
| cup_handover_g1 | 42000160 | true | — | 4.22 (n=1) | dbbfcabde3cb | [videos/cup_handover_g1_034.svg](videos/cup_handover_g1_034.svg) |
| cup_handover_g1 | 42000161 | true | — | 2.90 (n=1) | 99e87402db62 | [videos/cup_handover_g1_035.svg](videos/cup_handover_g1_035.svg) |
| cup_handover_g1 | 42000162 | true | — | 2.94 (n=1) | 43ecd30ca18b | [videos/cup_handover_g1_036.svg](videos/cup_handover_g1_036.svg) |
| cup_handover_g1 | 42000163 | true | — | 5.40 (n=1) | df2037326e36 | [videos/cup_handover_g1_037.svg](videos/cup_handover_g1_037.svg) |
| cup_handover_g1 | 42000165 | true | — | 2.88 (n=1) | 41a39a1ef034 | [videos/cup_handover_g1_039.svg](videos/cup_handover_g1_039.svg) |
| cup_handover_g1 | 42000166 | true | — | 5.46 (n=1) | a4c08850f83d | [videos/cup_handover_g1_040.svg](videos/cup_handover_g1_040.svg) |
| cup_handover_g1 | 42000167 | true | — | 2.74 (n=1) | 215013ed7ea3 | [videos/cup_handover_g1_041.svg](videos/cup_handover_g1_041.svg) |
| cup_handover_g1 | 42000168 | true | — | 2.68 (n=1) | cebb05a4ee76 | [videos/cup_handover_g1_042.svg](videos/cup_handover_g1_042.svg) |
| cup_handover_g1 | 42000164 | false | timeout | 8.00 (n=1) | 457ffab313eb | [videos/cup_handover_g1_038.svg](videos/cup_handover_g1_038.svg) |
| cup_handover_g1 | 42000169 | true | — | 2.70 (n=1) | 92b025ce18d6 | [videos/cup_handover_g1_043.svg](videos/cup_handover_g1_043.svg) |
| cup_handover_g1 | 42000171 | true | — | 2.90 (n=1) | 0f84fae9db14 | [videos/cup_handover_g1_045.svg](videos/cup_handover_g1_045.svg) |
| cup_handover_g1 | 42000170 | true | — | 4.92 (n=1) | 4e36e7d31670 | [videos/cup_handover_g1_044.svg](videos/cup_handover_g1_044.svg) |
| cup_handover_g1 | 42000172 | true | — | 3.90 (n=1) | e8cfbf598334 | [videos/cup_handover_g1_046.svg](videos/cup_handover_g1_046.svg) |
| cup_handover_g1 | 42000174 | true | — | 4.64 (n=1) | 5ae3bea6403a | [videos/cup_handover_g1_048.svg](videos/cup_handover_g1_048.svg) |
| cup_handover_g1 | 42000173 | true | — | 5.38 (n=1) | ff91202ab67b | [videos/cup_handover_g1_047.svg](videos/cup_handover_g1_047.svg) |
| cup_handover_g1 | 42000175 | true | — | 4.28 (n=1) | fcc447815fb9 | [videos/cup_handover_g1_049.svg](videos/cup_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_cup_handover.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_cup2 --adapter-arg task_spec=nist_arena/cup_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=full -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_cup_handover-kinema-scripted_g1_can_handover_full-20261213-165623",
  "suite": {
    "name": "g1_cup_handover",
    "path": "suites/g1_cup_handover.yaml",
    "sha256": "e825a0df717cb33a0b5d5eb9d28853322972c7565ea65708453ea56a92949e6d",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/cup_handover_g1/task.yaml",
    "task_spec_sha256": "425f1699c8a7837b55f722567be1e9fa63f8f7f661f6114944fdc18747ba1c15",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_full",
    "controller_checksum": "b6954564178302830287337276c80ef2b4e267dcf735891b26ba1080a7ed7f67",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/cup_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode full",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_full",
  "controller_checksum": "b6954564178302830287337276c80ef2b4e267dcf735891b26ba1080a7ed7f67",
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
      "cup_handover_g1": [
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
    "commit": "6511d111e88457c85650929923cd4fdae1409b88",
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
  "started_at": "2026-12-14T00:56:23+00:00",
  "ended_at": "2026-12-14T00:56:40+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_cup_handover.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_cup2",
    "--adapter-arg",
    "task_spec=nist_arena/cup_handover_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=full",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 16.923,
    "trials_per_s": 2.955
  }
}
```
</details>
